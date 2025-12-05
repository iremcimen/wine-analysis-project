"""
Wine Quality Analysis Script
============================
This script performs comprehensive exploratory data analysis on the Wine Quality dataset.
It includes data loading, cleaning, statistical analysis, and visualization generation.
"""

import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Set plotting style
plt.style.use("ggplot")
sns.set_palette("husl")

# Configuration
DATA_PATH = "data/13-WineQT.csv"
PLOTS_DIR = "plots/"

print("="*70)
print("WINE QUALITY ANALYSIS - EXPLORATORY DATA ANALYSIS")
print("="*70)

# ============================================================================
# 1. DATA LOADING AND INITIAL EXPLORATION
# ============================================================================
print("\n[1] LOADING DATASET...")
df = pd.read_csv(DATA_PATH)
print(f"✓ Dataset loaded successfully: {df.shape[0]} rows, {df.shape[1]} columns")

print("\n[2] DATASET OVERVIEW")
print("-" * 70)
print(f"Shape: {df.shape}")
print(f"\nColumn names:\n{df.columns.tolist()}")
print(f"\nData types:\n{df.dtypes}")

# ============================================================================
# 2. DATA QUALITY ASSESSMENT
# ============================================================================
print("\n[3] DATA QUALITY CHECK")
print("-" * 70)

# Missing values
missing_values = df.isna().sum()
print(f"Missing values per column:\n{missing_values}")
if missing_values.sum() == 0:
    print("✓ No missing values detected")

# Duplicates
num_duplicates = df.duplicated().sum()
print(f"\nDuplicate rows: {num_duplicates}")
if num_duplicates > 0:
    print(f"⚠ Warning: {num_duplicates} duplicate rows found")
    df = df.drop_duplicates()
    print(f"✓ Duplicates removed. New shape: {df.shape}")

# Drop ID column if exists
if 'Id' in df.columns:
    df.drop(columns="Id", inplace=True)
    print("✓ 'Id' column removed")

# Quality distribution
print(f"\nQuality values: {sorted(df['quality'].unique())}")
print(f"Quality range: {df['quality'].min()} to {df['quality'].max()}")

# ============================================================================
# 3. STATISTICAL SUMMARY
# ============================================================================
print("\n[4] STATISTICAL SUMMARY")
print("-" * 70)
print(df.describe().round(2))

print("\n[5] KEY STATISTICS")
print("-" * 70)
print(f"Mean alcohol content: {df['alcohol'].mean():.2f}%")
print(f"Mean pH: {df['pH'].mean():.2f}")
print(f"Mean volatile acidity: {df['volatile acidity'].mean():.3f}")
print(f"Median quality: {df['quality'].median():.0f}")

# High quality wines
high_quality = df[df['quality'] > 7]
print(f"\nHigh quality wines (>7): {len(high_quality)} ({len(high_quality)/len(df)*100:.1f}%)")

high_quality_high_alcohol = df.query("quality > 7 and alcohol > 12")
print(f"High quality wines with alcohol >12%: {len(high_quality_high_alcohol)}")

# ============================================================================
# 4. CORRELATION ANALYSIS
# ============================================================================
print("\n[6] CORRELATION ANALYSIS")
print("-" * 70)

correlation_with_quality = df.corr()['quality'].sort_values(ascending=False)
print("Correlation with quality:")
print(correlation_with_quality)

print("\n✓ Strongest positive correlations with quality:")
print(f"  - Alcohol: {correlation_with_quality['alcohol']:.3f}")
print(f"  - Sulphates: {correlation_with_quality['sulphates']:.3f}")
print(f"  - Citric acid: {correlation_with_quality['citric acid']:.3f}")

print("\n✓ Strongest negative correlations with quality:")
print(f"  - Volatile acidity: {correlation_with_quality['volatile acidity']:.3f}")
print(f"  - Density: {correlation_with_quality['density']:.3f}")

# ============================================================================
# 5. GROUPED ANALYSIS
# ============================================================================
print("\n[7] GROUPED ANALYSIS BY QUALITY")
print("-" * 70)

df_grouped = df.groupby("quality").mean()
print("Mean values by quality:")
print(df_grouped.round(2))

# ============================================================================
# 6. VISUALIZATIONS
# ============================================================================
print("\n[8] GENERATING VISUALIZATIONS...")
print("-" * 70)

# 6.1 Quality Distribution
print("  → Quality distribution...")
quality_counts = df["quality"].value_counts().sort_index()
plt.figure(figsize=(10, 6))
plt.bar(quality_counts.index, quality_counts.values, color='steelblue', edgecolor='black')
plt.xlabel("Quality")
plt.ylabel("Count")
plt.title("Wine Quality Distribution")
plt.grid(axis='y', alpha=0.3)
plt.savefig(f'{PLOTS_DIR}quality_frequency_sorted.png', dpi=300, bbox_inches='tight')
plt.close()

# 6.2 Alcohol vs Quality Boxplot
print("  → Alcohol by quality boxplot...")
plt.figure(figsize=(10, 6))
sns.boxplot(x='quality', y='alcohol', hue='quality', data=df, legend=False)
plt.title("Alcohol Content by Wine Quality")
plt.xlabel("Quality")
plt.ylabel("Alcohol (%)")
plt.savefig(f'{PLOTS_DIR}alcohol_by_quality_boxplot.png', dpi=300, bbox_inches='tight')
plt.close()

# 6.3 Density vs Quality Boxplot
print("  → Density by quality boxplot...")
plt.figure(figsize=(10, 6))
sns.boxplot(x="quality", y="density", data=df, hue='quality', legend=False)
plt.title("Density by Wine Quality")
plt.xlabel("Quality")
plt.ylabel("Density")
plt.savefig(f'{PLOTS_DIR}density_by_quality_boxplot.png', dpi=300, bbox_inches='tight')
plt.close()

# 6.4 Volatile Acidity Histogram
print("  → Volatile acidity histogram...")
plt.figure(figsize=(12, 6))
plt.hist(df["volatile acidity"], bins=50, color='coral', edgecolor='black', alpha=0.7)
plt.xlabel("Volatile Acidity")
plt.ylabel("Frequency")
plt.title("Distribution of Volatile Acidity")
plt.grid(axis='y', alpha=0.3)
plt.savefig(f'{PLOTS_DIR}volatile_acidity_histogram.png', dpi=300, bbox_inches='tight')
plt.close()

# 6.5 Alcohol Histogram
print("  → Alcohol histogram...")
fig, axes = plt.subplots(figsize=(10, 6))
axes.hist(df['alcohol'], bins=40, color='blue', edgecolor='black', alpha=0.7)
axes.set_xlabel('Alcohol (%)')
axes.set_ylabel('Frequency')
axes.set_title('Distribution of Alcohol Content')
axes.grid(True, alpha=0.3)
plt.savefig(f'{PLOTS_DIR}alcohol_histogram.png', dpi=300, bbox_inches='tight')
plt.close()

# 6.6 pH Histogram
print("  → pH histogram...")
plt.figure(figsize=(10, 6))
sns.histplot(x='pH', data=df, bins=40, color='green', kde=True)
plt.ylabel('Frequency')
plt.title('Distribution of pH Values in Wines')
plt.savefig(f'{PLOTS_DIR}ph_histogram.png', dpi=300, bbox_inches='tight')
plt.close()

# 6.7 Residual Sugar Histogram
print("  → Residual sugar histogram...")
plt.figure(figsize=(10, 6))
plt.hist(df["residual sugar"], bins=50, color='gold', edgecolor='black', alpha=0.7)
plt.xlabel("Residual Sugar (g/L)")
plt.ylabel("Frequency")
plt.title("Distribution of Residual Sugar")
plt.grid(True, alpha=0.3)
plt.savefig(f'{PLOTS_DIR}residual_sugar_histogram.png', dpi=300, bbox_inches='tight')
plt.close()

# 6.8 pH vs Alcohol Scatter Plot
print("  → pH vs Alcohol scatter plot...")
plt.figure(figsize=(10, 6))
sns.scatterplot(x='pH', y='alcohol', hue='quality', data=df, palette='viridis', s=50, alpha=0.6)
plt.title("pH vs Alcohol Content (colored by Quality)")
plt.xlabel("pH")
plt.ylabel("Alcohol (%)")
plt.legend(title='Quality', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.savefig(f'{PLOTS_DIR}ph_vs_alcohol_scatter.png', dpi=300, bbox_inches='tight')
plt.close()

# 6.9 Sulphates vs pH Scatter Plot
print("  → Sulphates vs pH scatter plot...")
plt.figure(figsize=(10, 6))
plt.scatter(df["sulphates"], df["pH"], alpha=0.5, c=df["quality"], cmap='coolwarm')
plt.xlabel("Sulphates (g/L)")
plt.ylabel("pH")
plt.title("Sulphates vs pH")
plt.colorbar(label='Quality')
plt.grid(True, alpha=0.3)
plt.savefig(f'{PLOTS_DIR}sulphates_vs_ph.png', dpi=300, bbox_inches='tight')
plt.close()

# 6.10 Chlorides vs Residual Sugar
print("  → Chlorides vs Residual sugar scatter plot...")
plt.figure(figsize=(10, 6))
sns.scatterplot(x='chlorides', y='residual sugar', hue='quality', data=df, palette='Set2', alpha=0.6)
plt.xlabel('Chlorides (g/L)')
plt.ylabel('Residual Sugar (g/L)')
plt.title('Chlorides vs Residual Sugar')
plt.legend(title='Quality', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.savefig(f'{PLOTS_DIR}chlorides_vs_residual_sugar.png', dpi=300, bbox_inches='tight')
plt.close()

# 6.11 Fixed Acidity vs Density
print("  → Fixed acidity vs Density scatter plot...")
plt.figure(figsize=(10, 6))
sns.scatterplot(x='fixed acidity', y='density', hue='quality', data=df, palette='rocket', alpha=0.6)
plt.title("Fixed Acidity vs Density")
plt.xlabel("Fixed Acidity (g/L)")
plt.ylabel("Density (g/cm³)")
plt.legend(title='Quality', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.savefig(f'{PLOTS_DIR}fixed_acidity_vs_density.png', dpi=300, bbox_inches='tight')
plt.close()

# 6.12 Chemical Elements Impact on Quality
print("  → Chemical elements impact line plot...")
plt.figure(figsize=(16, 7))
sns.lineplot(data=df, x="quality", y="volatile acidity", label="Volatile Acidity", marker='o')
sns.lineplot(data=df, x="quality", y="citric acid", label="Citric Acid", marker='o')
sns.lineplot(data=df, x="quality", y="chlorides", label="Chlorides", marker='o')
sns.lineplot(data=df, x="quality", y="pH", label="pH", marker='o')
sns.lineplot(data=df, x="quality", y="sulphates", label="Sulphates", marker='o')
sns.lineplot(data=df, x="quality", y="fixed acidity", label="Fixed Acidity", marker='o')
plt.ylabel("Quantity")
plt.xlabel("Quality")
plt.title("Impact of Chemical Elements on Wine Quality")
plt.legend(title='Features', loc='best', fontsize=9, ncol=2)
plt.grid(True, alpha=0.3)
plt.savefig(f'{PLOTS_DIR}chemical_elements_impact.png', dpi=300, bbox_inches='tight')
plt.close()

# 6.13 Alcohol Effect on Quality
print("  → Alcohol effect on quality line plot...")
plt.figure(figsize=(12, 6))
sns.lineplot(data=df, x="quality", y="alcohol", label='Alcohol', marker='o', linewidth=2.5)
plt.ylabel("Alcohol (%)")
plt.xlabel("Quality")
plt.title("Effect of Alcohol on Wine Quality")
plt.legend(loc='best', fontsize=10)
plt.grid(True, alpha=0.3)
plt.savefig(f'{PLOTS_DIR}alcohol_effect_on_quality.png', dpi=300, bbox_inches='tight')
plt.close()

# 6.14 Sulfur Dioxide Analysis
print("  → Free vs Total sulfur dioxide line plot...")
plt.figure(figsize=(12, 6))
sns.lineplot(x='free sulfur dioxide', y='total sulfur dioxide', hue='quality', data=df, marker='o')
plt.xlabel('Free Sulfur Dioxide (mg/L)')
plt.ylabel('Total Sulfur Dioxide (mg/L)')
plt.title('Free Sulfur Dioxide vs Total Sulfur Dioxide')
plt.legend(title='Quality', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.savefig(f'{PLOTS_DIR}sulfur_dioxide_line.png', dpi=300, bbox_inches='tight')
plt.close()

# 6.15 Quality by Alcohol Bar Plot
print("  → Quality by alcohol barplot...")
plt.figure(figsize=(10, 6))
sns.barplot(x='quality', y='alcohol', data=df, palette='Blues_d')
plt.title('Average Alcohol Content by Quality Rating')
plt.xlabel('Quality')
plt.ylabel('Alcohol (%)')
plt.savefig(f'{PLOTS_DIR}quality_by_alcohol_barplot.png', dpi=300, bbox_inches='tight')
plt.close()

# 6.16 Grouped Features Bar Chart
print("  → Grouped features bar chart...")
df_grouped.plot(kind="bar", figsize=(16, 8), width=0.8)
plt.title("Average Feature Values by Wine Quality")
plt.xlabel("Quality")
plt.ylabel("Average Value")
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
plt.xticks(rotation=0)
plt.grid(axis='y', alpha=0.3)
plt.savefig(f'{PLOTS_DIR}grouped_features_by_quality.png', dpi=300, bbox_inches='tight')
plt.close()

# 6.17 Correlation Heatmap
print("  → Correlation heatmap...")
plt.figure(figsize=(14, 11))
correlation_matrix = df.corr()
sns.heatmap(correlation_matrix, annot=True, fmt='.2f', cmap='coolwarm', 
            linewidths=0.5, square=True, cbar_kws={"shrink": 0.8})
plt.title("Correlation Matrix - Wine Quality Features", fontsize=16, pad=20)
plt.tight_layout()
plt.savefig(f'{PLOTS_DIR}correlation_heatmap.png', dpi=300, bbox_inches='tight')
plt.close()

# 6.18 All Features KDE Grid
print("  → All features KDE grid...")
columns = df.columns
fig, ax = plt.subplots(4, 4, figsize=(16, 15))
ax = ax.flatten()

for i, column in enumerate(columns):
    if i < len(ax):
        sns.kdeplot(x=column, ax=ax[i], hue=df.quality, data=df, fill=True, alpha=0.5)
        ax[i].set_title(f'{column} distribution')
        ax[i].set_xlabel(f'{column}')
        ax[i].legend(title='Quality', fontsize=7)

# Hide unused subplots
for i in range(len(columns), len(ax)):
    ax[i].axis('off')

plt.tight_layout()
plt.savefig(f'{PLOTS_DIR}all_features_kde_grid.png', dpi=300, bbox_inches='tight')
plt.close()

print("✓ All visualizations saved successfully!")

# ============================================================================
# 7. KEY INSIGHTS SUMMARY
# ============================================================================
print("\n" + "="*70)
print("KEY INSIGHTS AND FINDINGS")
print("="*70)

print("\n✓ DATASET CHARACTERISTICS:")
print(f"  - Total samples: {len(df)}")
print(f"  - Features: {len(df.columns)}")
print(f"  - Quality range: {df['quality'].min()} to {df['quality'].max()}")
print(f"  - Most common quality: {df['quality'].mode()[0]}")

print("\n✓ STRONGEST PREDICTORS OF QUALITY (Positive):")
print(f"  1. Alcohol (r={correlation_with_quality['alcohol']:.3f})")
print(f"  2. Sulphates (r={correlation_with_quality['sulphates']:.3f})")
print(f"  3. Citric Acid (r={correlation_with_quality['citric acid']:.3f})")

print("\n✓ STRONGEST DETRACTORS OF QUALITY (Negative):")
print(f"  1. Volatile Acidity (r={correlation_with_quality['volatile acidity']:.3f})")
print(f"  2. Density (r={correlation_with_quality['density']:.3f})")

print("\n✓ QUALITY DISTRIBUTION:")
for quality_val in sorted(df['quality'].unique()):
    count = len(df[df['quality'] == quality_val])
    pct = count / len(df) * 100
    print(f"  Quality {quality_val}: {count} wines ({pct:.1f}%)")

print("\n✓ HIGH QUALITY WINE CHARACTERISTICS (Quality > 7):")
if len(high_quality) > 0:
    print(f"  - Average alcohol: {high_quality['alcohol'].mean():.2f}%")
    print(f"  - Average volatile acidity: {high_quality['volatile acidity'].mean():.3f}")
    print(f"  - Average sulphates: {high_quality['sulphates'].mean():.3f}")
    print(f"  - Average pH: {high_quality['pH'].mean():.2f}")

print("\n" + "="*70)
print("ANALYSIS COMPLETE!")
print(f"All plots saved to: {PLOTS_DIR}")
print("="*70)