from __future__ import annotations

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.decomposition import PCA
from typing import Iterable
from collections.abc import Iterable, Mapping
from adjustText import adjust_text

def assign_groups_from_name_sets(
    index: pd.Index,
    group_name_sets: Mapping[str, Iterable[str]],
    default_label: str = "Other",
) -> pd.Series:
    """Assign each index entry to the first matching named group."""
    
    group_sets = {
        group_name: set(names)
        for group_name, names in group_name_sets.items()
    }

    categories = []

    for name in index:
        assigned_group = default_label

        for group_name, names in group_sets.items():
            if name in names:
                assigned_group = group_name
                break

        categories.append(assigned_group)

    return pd.Series(categories, index=index, name="category")

from adjustText import adjust_text

def plot_2d_scatter_by_category(
    coordinates_df: pd.DataFrame,
    x_col: str | int,
    y_col: str | int,
    categories: pd.Series,
    title: str | None = None,
    annotate_points: bool = False,
    figsize: tuple[int, int] = (8, 6),
    ax: plt.Axes | None = None, # type: ignore
    show_other_in_legend: bool = False,
    x_label: str | None = None,
    y_label: str | None = None,
    annotation_fontsize: int = 8,
) -> plt.Axes: # pyright: ignore[reportPrivateImportUsage]
    """Plot 2D coordinates colored by arbitrary categories."""

    if not isinstance(coordinates_df, pd.DataFrame):
        raise TypeError("coordinates_df must be a pandas DataFrame.")

    if coordinates_df.empty:
        raise ValueError("coordinates_df must not be empty.")

    df = coordinates_df.copy()
    df["category"] = categories

    if ax is None:
        _, ax = plt.subplots(figsize=figsize)

    unique_categories = list(pd.unique(df["category"]))

    texts = []

    for category in unique_categories:
        subset = df[df["category"] == category]

        legend_label = category
        if category == "Other" and not show_other_in_legend:
            legend_label = "_nolegend_"

        ax.scatter(
            subset[x_col],
            subset[y_col],
            label=legend_label,
            alpha=0.75,
            s=40,
            edgecolor="none",
        )

        if annotate_points:
            for cell_name, row in subset.iterrows():
                texts.append(
                    ax.text(
                        row[x_col],
                        row[y_col],
                        str(cell_name),
                        fontsize=annotation_fontsize,
                        ha="left",
                        va="bottom",
                    )
                )

    if annotate_points:
        adjust_text(
        texts,
        ax=ax,
        force_text=(0.03, 0.03),
        force_static=(0.03, 0.03),
        force_pull=(0.5, 0.5),
        pull_threshold=5,
        expand=(1.0, 1.0),
    )


    if x_label is None:
        x_label = str(x_col)
    if y_label is None:
        y_label = str(y_col)

    ax.set_xlabel(x_label)
    ax.set_ylabel(y_label)
    ax.set_title(title or f"{x_col} vs. {y_col}")
    ax.legend(title="Category")
    ax.grid(True, linestyle=":", alpha=0.5)

    return ax

def plot_pca_scatter_groups(
    pca_df: pd.DataFrame,
    group_name_sets: Mapping[str, Iterable[str]],
    title: str | None = None,
    pc_x: int = 1,
    pc_y: int = 2,
    annotate_cells: bool = False,
    figsize: tuple[int, int] = (8, 6),
    ax: plt.Axes | None = None, # type: ignore
    x_label: str | None = None,
    y_label: str | None = None,
    annotation_fontsize: int = 8
) -> plt.Axes: # type: ignore
    """Create a PCA scatter plot for arbitrary named groups."""

    categories = assign_groups_from_name_sets(
        index=pca_df.index,
        group_name_sets=group_name_sets,
        default_label="Other",
    )

    return plot_2d_scatter_by_category(
        coordinates_df=pca_df,
        x_col=pc_x,
        y_col=pc_y,
        categories=categories,
        title=title or f"PCA Scatterplot: {pc_x} vs. {pc_y}",
        annotate_points=annotate_cells,
        figsize=figsize,
        ax=ax,
        x_label=x_label,
        y_label=y_label,
        annotation_fontsize=annotation_fontsize
    )

def plot_pca_scatter_two_groups(
    pca_input_df: pd.DataFrame,
    group_a_names: Iterable[str],
    group_b_names: Iterable[str],
    title: str | None = None,
    group_a_label: str = "Group 1",
    group_b_label: str = "Group 2",
    pc_x: int = 1,
    pc_y: int = 2,
    annotate_cells: bool = False,
    figsize: tuple[int, int] = (8, 6),
    ax: plt.Axes | None = None, # type: ignore
    x_label: str | None = None,
    y_label: str | None = None,
    annotation_fontsize: int = 8
) -> plt.Axes: # type: ignore
    """Warpper for backwards compatibility"""
    group_name_sets = {
        group_a_label: group_a_names,
        group_b_label: group_b_names,
    }

    return plot_pca_scatter_groups(
        pca_df=pca_input_df,
        group_name_sets=group_name_sets,
        title=title,
        pc_x=pc_x,
        pc_y=pc_y,
        annotate_cells=annotate_cells,
        figsize=figsize,
        ax=ax,
        x_label=x_label,
        y_label=y_label,
        annotation_fontsize=annotation_fontsize
    )