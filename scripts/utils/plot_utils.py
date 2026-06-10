from __future__ import annotations

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.decomposition import PCA
from typing import Iterable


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
    ax: plt.Axes | None = None,
) -> plt.Axes:
    """Create a PCA scatter plot for two named groups."""

    if pc_x < 1 or pc_y < 1:
        raise ValueError("pc_x and pc_y must be positive 1-based integers.")

    if not isinstance(pca_input_df, pd.DataFrame):
        raise TypeError("pca_input_df must be a pandas DataFrame.")

    if pca_input_df.empty:
        raise ValueError("pca_input_df must not be empty.")

    x_col = f"PC{pc_x}"
    y_col = f"PC{pc_y}"

    df = pca_input_df.copy()

    group_a = set(group_a_names)
    group_b = set(group_b_names)

    categories = []
    for cell_name in df.index:
        if cell_name in group_a:
            categories.append(group_a_label)
        elif cell_name in group_b:
            categories.append(group_b_label)
        else:
            categories.append("Other")

    df = df.assign(category=categories)

    if ax is None:
        _, ax = plt.subplots(figsize=figsize)

    colors = {
        group_a_label: "tab:blue",
        group_b_label: "tab:orange",
        "Other": "lightgray",
    }

    for category, color in colors.items():
        subset = df[df["category"] == category]
        if subset.empty:
            continue

        legend_label = category if category != "Other" else "_nolegend_"

        ax.scatter(
            subset[x_col],
            subset[y_col],
            label=legend_label,
            color=color,
            alpha=0.75,
            s=40,
            edgecolor="none",
        )

        if annotate_cells:
            for cell_name, row in subset.iterrows():
                ax.text(
                    row[x_col],
                    row[y_col],
                    str(cell_name),
                    fontsize=8,
                    ha="left",
                    va="bottom",
                )

    ax.set_xlabel(x_col)
    ax.set_ylabel(y_col)
    ax.set_title(title or f"PCA Scatterplot: {x_col} vs. {y_col}")
    ax.legend(title="Category")
    ax.grid(True, linestyle=":", alpha=0.5)

    return ax