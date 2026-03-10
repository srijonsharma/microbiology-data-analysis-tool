import matplotlib.pyplot as plt
import seaborn as sns

def plot_growth_curve(df, time_col, count_col):
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.lineplot(data=df, x=time_col, y=count_col, marker="o", ax=ax, color='#1f77b4')
    ax.set_title("Bacterial Growth Over Time")
    ax.set_xlabel(time_col)
    ax.set_ylabel(count_col)
    ax.grid(True, linestyle='--', alpha=0.7)
    return fig

def plot_colony_counts(df, plate_col, count_col):
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.barplot(data=df, x=plate_col, y=count_col, ax=ax, palette="viridis")
    ax.set_title("Colony Counts by Plate")
    ax.set_xlabel(plate_col)
    ax.set_ylabel(count_col)
    return fig

def plot_distribution(df, count_col):
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.histplot(data=df, x=count_col, kde=True, ax=ax, color='purple')
    ax.set_title(f"Distribution of {count_col}")
    ax.set_xlabel(count_col)
    ax.set_ylabel("Frequency")
    return fig

def plot_antibiotic_comparison(df, time_col, control_col, anti_col):
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.lineplot(data=df, x=time_col, y=control_col, marker="o", ax=ax, label="Control", color='red')
    sns.lineplot(data=df, x=time_col, y=anti_col, marker="s", ax=ax, label="Antibiotic", color='green')
    ax.set_title("Bacterial Growth: Control vs Antibiotic")
    ax.set_xlabel(time_col)
    ax.set_ylabel("Bacteria Count")
    ax.legend()
    ax.grid(True, linestyle='--', alpha=0.7)
    return fig
