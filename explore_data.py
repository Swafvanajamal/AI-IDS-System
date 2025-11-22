"""
Quick Data Exploration Script for IDS Datasets
This script provides basic exploratory data analysis (EDA) for the IDS datasets
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set style for better-looking plots
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

def load_datasets():
    """Load training and testing datasets"""
    print("Loading datasets...")
    train_data = pd.read_csv('ids_training_data.csv')
    test_data = pd.read_csv('ids_testing_data.csv')
    print("✓ Datasets loaded successfully!\n")
    return train_data, test_data

def display_basic_info(train_data, test_data):
    """Display basic information about the datasets"""
    print("=" * 70)
    print("BASIC DATASET INFORMATION")
    print("=" * 70)
    
    print("\n📊 Training Dataset Shape:", train_data.shape)
    print("   - Samples:", train_data.shape[0])
    print("   - Features:", train_data.shape[1] - 1, "(excluding label)")
    
    print("\n📊 Testing Dataset Shape:", test_data.shape)
    print("   - Samples:", test_data.shape[0])
    print("   - Features:", test_data.shape[1] - 1, "(excluding label)")
    
    print("\n" + "=" * 70)
    print("SUMMARY STATISTICS (Training Dataset)")
    print("=" * 70)
    print(train_data.describe())

def analyze_class_distribution(train_data, test_data):
    """Analyze and visualize class distribution"""
    print("\n" + "=" * 70)
    print("CLASS DISTRIBUTION ANALYSIS")
    print("=" * 70)
    
    # Training data distribution
    print("\n📈 Training Dataset:")
    train_dist = train_data['label'].value_counts()
    train_pct = train_data['label'].value_counts(normalize=True) * 100
    
    for label in train_dist.index:
        print(f"   {label:10s}: {train_dist[label]:6d} samples ({train_pct[label]:5.2f}%)")
    
    # Testing data distribution
    print("\n📈 Testing Dataset:")
    test_dist = test_data['label'].value_counts()
    test_pct = test_data['label'].value_counts(normalize=True) * 100
    
    for label in test_dist.index:
        print(f"   {label:10s}: {test_dist[label]:6d} samples ({test_pct[label]:5.2f}%)")
    
    # Create visualization
    fig, axes = plt.subplots(1, 2, figsize=(15, 5))
    
    # Training data bar chart
    train_dist.plot(kind='bar', ax=axes[0], color='skyblue', edgecolor='black')
    axes[0].set_title('Training Dataset - Class Distribution', fontsize=14, fontweight='bold')
    axes[0].set_xlabel('Attack Type', fontsize=12)
    axes[0].set_ylabel('Number of Samples', fontsize=12)
    axes[0].tick_params(axis='x', rotation=45)
    axes[0].grid(axis='y', alpha=0.3)
    
    # Add value labels on bars
    for i, v in enumerate(train_dist.values):
        axes[0].text(i, v + 500, str(v), ha='center', va='bottom', fontweight='bold')
    
    # Testing data bar chart
    test_dist.plot(kind='bar', ax=axes[1], color='lightcoral', edgecolor='black')
    axes[1].set_title('Testing Dataset - Class Distribution', fontsize=14, fontweight='bold')
    axes[1].set_xlabel('Attack Type', fontsize=12)
    axes[1].set_ylabel('Number of Samples', fontsize=12)
    axes[1].tick_params(axis='x', rotation=45)
    axes[1].grid(axis='y', alpha=0.3)
    
    # Add value labels on bars
    for i, v in enumerate(test_dist.values):
        axes[1].text(i, v + 100, str(v), ha='center', va='bottom', fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('class_distribution.png', dpi=300, bbox_inches='tight')
    print("\n✓ Saved visualization: class_distribution.png")
    plt.close()

def analyze_attack_types(train_data):
    """Analyze attack type distribution"""
    print("\n" + "=" * 70)
    print("ATTACK TYPE DISTRIBUTION (Training Dataset)")
    print("=" * 70)
    
    # Calculate percentages
    attack_dist = train_data['label'].value_counts()
    attack_pct = (attack_dist / len(train_data)) * 100
    
    # Create pie chart
    plt.figure(figsize=(10, 8))
    colors = ['#66b3ff', '#ff6b6b', '#ffd93d', '#6bcf7f', '#c77dff']
    explode = (0.05, 0.05, 0.05, 0.05, 0.05)
    
    plt.pie(attack_pct, labels=attack_pct.index, autopct='%1.1f%%',
            startangle=90, colors=colors, explode=explode,
            textprops={'fontsize': 12, 'fontweight': 'bold'})
    
    plt.title('Attack Type Distribution - Training Dataset', 
              fontsize=16, fontweight='bold', pad=20)
    plt.axis('equal')
    
    plt.savefig('attack_distribution_pie.png', dpi=300, bbox_inches='tight')
    print("\n✓ Saved visualization: attack_distribution_pie.png")
    plt.close()

def analyze_correlations(train_data):
    """Analyze feature correlations"""
    print("\n" + "=" * 70)
    print("CORRELATION ANALYSIS")
    print("=" * 70)
    
    # Select only numerical features
    numerical_cols = train_data.select_dtypes(include=[np.number]).columns.tolist()
    
    # Remove label if it's numerical
    if 'label' in numerical_cols:
        numerical_cols.remove('label')
    
    # Calculate correlation matrix (sample of features for readability)
    # Select top 20 features for visualization
    sample_features = numerical_cols[:20]
    corr_matrix = train_data[sample_features].corr()
    
    # Create heatmap
    plt.figure(figsize=(16, 14))
    sns.heatmap(corr_matrix, annot=True, fmt='.2f', cmap='coolwarm', 
                center=0, square=True, linewidths=1, cbar_kws={"shrink": 0.8})
    
    plt.title('Feature Correlation Heatmap (Top 20 Features)', 
              fontsize=16, fontweight='bold', pad=20)
    plt.tight_layout()
    
    plt.savefig('correlation_heatmap.png', dpi=300, bbox_inches='tight')
    print("\n✓ Saved visualization: correlation_heatmap.png")
    plt.close()
    
    # Find highly correlated features
    print("\n🔍 Highly Correlated Feature Pairs (|correlation| > 0.8):")
    high_corr = []
    for i in range(len(corr_matrix.columns)):
        for j in range(i+1, len(corr_matrix.columns)):
            if abs(corr_matrix.iloc[i, j]) > 0.8:
                high_corr.append({
                    'Feature 1': corr_matrix.columns[i],
                    'Feature 2': corr_matrix.columns[j],
                    'Correlation': corr_matrix.iloc[i, j]
                })
    
    if high_corr:
        for pair in high_corr:
            print(f"   {pair['Feature 1']:25s} <-> {pair['Feature 2']:25s}: {pair['Correlation']:6.3f}")
    else:
        print("   No highly correlated pairs found in the sample.")

def analyze_categorical_features(train_data):
    """Analyze categorical features"""
    print("\n" + "=" * 70)
    print("CATEGORICAL FEATURES ANALYSIS")
    print("=" * 70)
    
    categorical_cols = ['protocol_type', 'service', 'flag']
    
    for col in categorical_cols:
        print(f"\n📋 {col.upper()}:")
        value_counts = train_data[col].value_counts()
        for value, count in value_counts.items():
            pct = (count / len(train_data)) * 100
            print(f"   {value:15s}: {count:6d} ({pct:5.2f}%)")

def create_feature_comparison(train_data):
    """Create comparison plots for key features across attack types"""
    print("\n" + "=" * 70)
    print("FEATURE COMPARISON ACROSS ATTACK TYPES")
    print("=" * 70)
    
    # Select key features for comparison
    key_features = ['duration', 'src_bytes', 'dst_bytes', 'count', 
                   'serror_rate', 'same_srv_rate']
    
    fig, axes = plt.subplots(2, 3, figsize=(18, 10))
    axes = axes.ravel()
    
    for idx, feature in enumerate(key_features):
        train_data.boxplot(column=feature, by='label', ax=axes[idx])
        axes[idx].set_title(f'{feature}', fontsize=12, fontweight='bold')
        axes[idx].set_xlabel('Attack Type', fontsize=10)
        axes[idx].set_ylabel('Value', fontsize=10)
        axes[idx].tick_params(axis='x', rotation=45)
        plt.sca(axes[idx])
        plt.xticks(rotation=45)
    
    plt.suptitle('Feature Distribution Across Attack Types', 
                 fontsize=16, fontweight='bold', y=1.00)
    plt.tight_layout()
    
    plt.savefig('feature_comparison.png', dpi=300, bbox_inches='tight')
    print("\n✓ Saved visualization: feature_comparison.png")
    plt.close()

def main():
    """Main function to run all analyses"""
    print("\n" + "=" * 70)
    print("IDS DATASET EXPLORATORY DATA ANALYSIS")
    print("=" * 70)
    
    # Load datasets
    train_data, test_data = load_datasets()
    
    # Perform analyses
    display_basic_info(train_data, test_data)
    analyze_class_distribution(train_data, test_data)
    analyze_attack_types(train_data)
    analyze_categorical_features(train_data)
    analyze_correlations(train_data)
    create_feature_comparison(train_data)
    
    print("\n" + "=" * 70)
    print("ANALYSIS COMPLETE!")
    print("=" * 70)
    print("\n📁 Generated Files:")
    print("   - class_distribution.png")
    print("   - attack_distribution_pie.png")
    print("   - correlation_heatmap.png")
    print("   - feature_comparison.png")
    print("\n✓ All visualizations have been saved successfully!")
    print("=" * 70)

if __name__ == "__main__":
    main()
