"""
visualization.py
================
Reusable plotting helpers for the WIA1007 group project. Every figure
produced here can be saved to `outputs/figures/` for use in the report.

Usage from a notebook:

    import sys, os
    sys.path.append(os.path.abspath('src'))   # adjust path if needed
    import visualization as viz

    fig, ax = viz.plot_histogram(df, 'age')
    viz.save_figure(fig, 'age_distribution', subdir='eda')
    ...

TODO: Replace placeholders with the plots your group actually needs.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import seaborn as sns

# A consistent look across all group figures
sns.set_theme(style="whitegrid", palette="colorblind")

FIGURES_DIR = Path(__file__).resolve().parent.parent / "outputs" / "figures"


def save_figure(fig, name: str, subdir: str | None = None, dpi: int = 300) -> Path:
    """Save a matplotlib figure to outputs/figures/[subdir]/<name>.png
    and return the file path. Keeps report figures organised."""
    out_dir = FIGURES_DIR / subdir if subdir else FIGURES_DIR
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"{name}.png"
    fig.savefig(path, dpi=dpi, bbox_inches="tight")
    return path


# ------------------------------------------------------------ distributions ---

def plot_histogram(df, column: str, bins: int = 30, ax=None):
    """Histogram of a numeric column with a KDE curve."""
    ax = ax or plt.gca()
    sns.histplot(data=df, x=column, kde=True, bins=bins, ax=ax)
    ax.set_title(f"Distribution of '{column}'")
    return ax


def plot_boxplot(df, column: str, by: str | None = None, ax=None):
    """Boxplot of a numeric column, optionally grouped by a category."""
    ax = ax or plt.gca()
    sns.boxplot(data=df, x=by, y=column, ax=ax)
    ax.set_title(f"Boxplot of '{column}'" + (f" by '{by}'" if by else ""))
    return ax


def plot_countplot(df, column: str, ax=None):
    """Bar chart of counts for a categorical column."""
    ax = ax or plt.gca()
    sns.countplot(data=df, x=column, ax=ax)
    ax.set_title(f"Counts of '{column}'")
    ax.tick_params(axis="x", rotation=45)
    return ax


# ---------------------------------------------------------- relationships ---

def plot_scatter(df, x: str, y: str, hue: str | None = None, ax=None):
    """Scatter plot between two numeric variables, optionally coloured."""
    ax = ax or plt.gca()
    sns.scatterplot(data=df, x=x, y=y, hue=hue, alpha=0.7, ax=ax)
    ax.set_title(f"'{x}' vs '{y}'")
    return ax


def plot_correlation_heatmap(df, annot: bool = True, ax=None):
    """Correlation heatmap of all numeric columns."""
    ax = ax or plt.gca()
    corr = df.select_dtypes("number").corr()
    sns.heatmap(corr, annot=annot, fmt=".2f", cmap="coolwarm",
                center=0, ax=ax)
    ax.set_title("Correlation Heatmap")
    return ax


# --------------------------------------------------------- model results ---

def plot_confusion_matrix(cm, labels: list, ax=None):
    """Plot a confusion matrix from sklearn.metrics.confusion_matrix output."""
    ax = ax or plt.gca()
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues",
                xticklabels=labels, yticklabels=labels, ax=ax)
    ax.set_xlabel("Predicted label")
    ax.set_ylabel("True label")
    ax.set_title("Confusion Matrix")
    return ax


def plot_model_comparison(scores: dict, metric_name: str = "Score", ax=None):
    """Bar chart comparing models, e.g. {'LogisticRegression': 0.85, ...}."""
    ax = ax or plt.gca()
    names = list(scores.keys())
    values = [float(v) for v in scores.values()]
    ax.bar(names, values, color=sns.color_palette("colorblind", len(names)))
    ax.set_ylabel(metric_name)
    ax.set_title(f"Model Comparison ({metric_name})")
    ax.tick_params(axis="x", rotation=30)
    for i, v in enumerate(values):
        ax.text(i, v, f"{v:.3f}", ha="center", va="bottom")
    return ax
