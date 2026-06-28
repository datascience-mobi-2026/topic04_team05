from __future__ import annotations

import pandas as pd
from scipy.stats import ttest_ind
from scipy.spatial.distance import pdist
from scipy.cluster.hierarchy import linkage, fcluster
from sklearn.metrics import f1_score, adjusted_mutual_info_score, precision_score, recall_score
from typing import Iterable, Any
from tqdm.auto import tqdm


def _get_pc_bump(df_pcs: pd.DataFrame) -> int:
    first_column = int(df_pcs.columns[0])
    if first_column == 0:
        return 1
    if first_column == 1:
        return 0
    raise ValueError("Indexing of columns in df_pcs neither starts with 0 nor 1.")


def _get_group_masks(
    df_pcs: pd.DataFrame, group_1: set, group_2: set
) -> tuple[pd.Series, pd.Series]:
    group_1_mask = pd.Series(df_pcs.index.isin(group_1), index=df_pcs.index)
    group_2_mask = pd.Series(df_pcs.index.isin(group_2), index=df_pcs.index)

    if not group_1_mask.any():
        raise ValueError("group_1 contains no indices present in df_pcs.")
    if not group_2_mask.any():
        raise ValueError("group_2 contains no indices present in df_pcs.")

    return (group_1_mask, group_2_mask)


def get_pc_pvalue_summary(
    df_pcs: pd.DataFrame, group_1: set, group_2: set
) -> pd.DataFrame:
    """
    Return a summary DataFrame with one row per PC, sorted by ascending p-value.
    """
    bump = _get_pc_bump(df_pcs)
    group_1_mask, group_2_mask = _get_group_masks(df_pcs, group_1, group_2)

    records = []
    for pc in df_pcs.columns:
        group_1_values = df_pcs.loc[group_1_mask, pc]
        group_2_values = df_pcs.loc[group_2_mask, pc]
        p_value = ttest_ind(group_1_values, group_2_values, equal_var=False).pvalue
        records.append(
            {
                "original_column": pc,
                "pc_number": int(pc) + bump,
                "p_value": p_value,
            }
        )

    return (
        pd.DataFrame(records)
        .sort_values("p_value", ascending=True, kind="stable")
        .reset_index(drop=True)
    )


def get_pcs_sorted_by_difference(
    df_pcs: pd.DataFrame, group_1: set, group_2: set
) -> pd.DataFrame:
    """
    Return the PC DataFrame with columns renamed to the displayed PC number and
    ordered by ascending p-value.
    """
    summary_df = get_pc_pvalue_summary(df_pcs, group_1, group_2)
    ordered_columns = summary_df["original_column"].tolist()
    renamed_columns = summary_df["pc_number"].tolist()

    ordered_df = df_pcs.loc[:, ordered_columns].copy()
    ordered_df.columns = renamed_columns
    return ordered_df

def generate_hierarchical_cluster_labels(
    df: pd.DataFrame,
    metrics: Iterable[str] = ("euclidean", "cosine", "correlation"),
    linkage_methods: Iterable[str] = ("single", "complete", "average", "ward"),
    max_k: int = 5,
    only_one_k: bool = False,
) -> dict[tuple[str, str, int], pd.Series]:
    """Generate hierarchical clustering labels for metric/linkage/k combinations."""
    cluster_label_dict = {}

    total_steps = len(tuple(metrics)) * len(tuple(linkage_methods))

    with tqdm(total=total_steps, desc="Hierarchical clustering") as pbar:
        for metric in metrics:
            dist = pdist(df.to_numpy(), metric=metric)

            for method in linkage_methods:
                # definited to only make sense this way
                if method == "ward" and metric != "euclidean":
                    continue
                pbar.set_postfix(metric=metric, linkage=method)

                Z = linkage(dist, method=method)
                
                if only_one_k == False:
                    for k in range(2, max_k + 1):
                        cluster_labels = fcluster(
                            Z,
                            t=k,
                            criterion="maxclust",
                        )

                        cluster_label_dict[(metric, method, k)] = pd.Series(
                            cluster_labels,
                            index=df.index,
                            name=f"{metric}_{method}_k{k}",
                        )
                elif only_one_k == True:
                    cluster_labels = fcluster(
                            Z,
                            t=max_k,
                            criterion="maxclust",
                        )
                    
                    cluster_label_dict[(metric, method, max_k)] = pd.Series(
                            cluster_labels,
                            index=df.index,
                            name=f"{metric}_{method}_k{max_k}",
                        )
                else:
                    raise ValueError("Enter either only_one_k=True/False")

                pbar.update(1)

    return cluster_label_dict

def find_ideal_dendrogram(
    cells_df: pd.DataFrame,
    target_cells: Iterable[str],
    metrics: Iterable[str] = ("euclidean", "cosine", "correlation"),
    linkage_methods: Iterable[str] = ("single", "complete", "average", "ward"),
    max_k: int = 5,
) -> pd.DataFrame:
    """Search metric/linkage/k combinations for clusters recovering target_cells."""
    results = []

    is_target = pd.Series(
        cells_df.index.isin(set(target_cells)),
        index=cells_df.index,
    )

    cluster_label_dict = generate_hierarchical_cluster_labels(
        df=cells_df,
        metrics=metrics,
        linkage_methods=linkage_methods,
        max_k=max_k,
        only_one_k=False,
    )

    for (metric, method, k), cluster_labels in cluster_label_dict.items():
        for cluster in sorted(cluster_labels.unique()):
            pred = cluster_labels == cluster
            true = is_target

            results.append(
                {
                    "metric": metric,
                    "linkage": method,
                    "k": k,
                    "cluster": int(cluster),
                    "ami": float(adjusted_mutual_info_score(true, pred)),
                    "precision": float(precision_score(true, pred, zero_division=0)),
                    "recall": float(recall_score(true, pred, zero_division=0)),
                    "f1": float(f1_score(true, pred, zero_division=0)),
                    "n_cluster": int(pred.sum()),
                    "n_target": int(true.sum()),
                    "n_overlap": int((pred & true).sum()),
                }
            )

    return (
        pd.DataFrame(results)
        .reset_index(drop=True)
    )