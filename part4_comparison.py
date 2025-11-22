"""
Part 4: Model Comparison and Analysis
Compare all models and generate comparison visualizations
"""

import pandas as pd
import pickle
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

print("=" * 70)
print("PART 4: MODEL COMPARISON AND ANALYSIS")
print("=" * 70)

# Load results
print("\n📂 Loading model results...")

try:
    ml_results = pickle.load(open('ml_results.pkl', 'rb'))
    print("✓ Loaded ML model results")
except:
    print("❌ ML results not found. Run 'python3 part2_ml_models.py' first")
    ml_results = {}

try:
    nn_results = pickle.load(open('nn_results.pkl', 'rb'))
    print("✓ Loaded Neural Network results")
except:
    print("❌ NN results not found. Run 'python3 part3_neural_network.py' first")
    nn_results = {}

# Combine all results
all_results = {**ml_results, **nn_results}

if not all_results:
    print("\n❌ No results found! Please run Part 2 and Part 3 first.")
    exit(1)

# Create comparison DataFrame
print("\n" + "=" * 70)
print("📊 MODEL PERFORMANCE COMPARISON")
print("=" * 70)

comparison_df = pd.DataFrame(all_results).T
print("\n", comparison_df.round(4))

# Find best model
best_model = comparison_df['f1'].idxmax()
best_f1 = comparison_df['f1'].max()
print(f"\n🏆 Best Model: {best_model}")
print(f"   F1-Score: {best_f1:.4f} ({best_f1*100:.2f}%)")

# Ranking
print("\n📈 Model Rankings (by F1-Score):")
rankings = comparison_df.sort_values('f1', ascending=False)
for i, (model, row) in enumerate(rankings.iterrows(), 1):
    print(f"   {i}. {model:20s} - F1: {row['f1']:.4f}")

# Generate comparison visualizations
print("\n" + "=" * 70)
print("📊 GENERATING COMPARISON VISUALIZATIONS")
print("=" * 70)

# Set style
sns.set_style("whitegrid")

# Create comprehensive comparison plot
fig, axes = plt.subplots(2, 2, figsize=(15, 12))
metrics = ['accuracy', 'precision', 'recall', 'f1']
colors = ['#3498db', '#e74c3c', '#2ecc71', '#f39c12']

for idx, metric in enumerate(metrics):
    ax = axes[idx // 2, idx % 2]
    
    # Create bar plot
    bars = ax.bar(range(len(comparison_df)), 
                   comparison_df[metric], 
                   color=colors[idx],
                   edgecolor='black',
                   linewidth=1.5,
                   alpha=0.8)
    
    # Customize
    ax.set_title(f'{metric.capitalize()} Comparison', 
                 fontsize=14, fontweight='bold', pad=15)
    ax.set_ylabel(metric.capitalize(), fontsize=12)
    ax.set_xlabel('Model', fontsize=12)
    ax.set_xticks(range(len(comparison_df)))
    ax.set_xticklabels(comparison_df.index, rotation=45, ha='right')
    ax.set_ylim([0.85, 1.0])
    ax.grid(axis='y', alpha=0.3)
    
    # Add value labels on bars
    for i, (bar, value) in enumerate(zip(bars, comparison_df[metric])):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + 0.005,
                f'{value:.4f}',
                ha='center', va='bottom', fontweight='bold', fontsize=10)
    
    # Highlight best model
    best_idx = comparison_df[metric].idxmax()
    best_pos = list(comparison_df.index).index(best_idx)
    bars[best_pos].set_edgecolor('gold')
    bars[best_pos].set_linewidth(3)

plt.suptitle('IDS Model Performance Comparison', 
             fontsize=16, fontweight='bold', y=0.995)
plt.tight_layout()
plt.savefig('model_comparison.png', dpi=300, bbox_inches='tight')
print("✓ Saved 'model_comparison.png'")
plt.close()

# Create radar chart for overall comparison
print("\n📊 Generating radar chart...")

fig, ax = plt.subplots(figsize=(10, 10), subplot_kw=dict(projection='polar'))

# Prepare data
categories = ['Accuracy', 'Precision', 'Recall', 'F1-Score']
num_vars = len(categories)

# Compute angle for each axis
angles = [n / float(num_vars) * 2 * 3.14159 for n in range(num_vars)]
angles += angles[:1]

# Plot each model
colors_radar = ['#3498db', '#e74c3c', '#2ecc71', '#f39c12', '#9b59b6']
for idx, (model, row) in enumerate(comparison_df.iterrows()):
    values = [row['accuracy'], row['precision'], row['recall'], row['f1']]
    values += values[:1]
    
    ax.plot(angles, values, 'o-', linewidth=2, 
            label=model, color=colors_radar[idx % len(colors_radar)])
    ax.fill(angles, values, alpha=0.15, color=colors_radar[idx % len(colors_radar)])

# Customize
ax.set_xticks(angles[:-1])
ax.set_xticklabels(categories, size=12, fontweight='bold')
ax.set_ylim(0.85, 1.0)
ax.set_yticks([0.85, 0.90, 0.95, 1.0])
ax.set_yticklabels(['0.85', '0.90', '0.95', '1.00'])
ax.grid(True)
ax.legend(loc='upper right', bbox_to_anchor=(1.3, 1.1), fontsize=10)
plt.title('Model Performance Radar Chart', 
          size=16, fontweight='bold', pad=20)

plt.tight_layout()
plt.savefig('model_radar_chart.png', dpi=300, bbox_inches='tight')
print("✓ Saved 'model_radar_chart.png'")
plt.close()

# Performance improvement analysis
print("\n" + "=" * 70)
print("📈 PERFORMANCE IMPROVEMENT ANALYSIS")
print("=" * 70)

if 'Decision Tree' in comparison_df.index and 'Neural Network' in comparison_df.index:
    dt_f1 = comparison_df.loc['Decision Tree', 'f1']
    nn_f1 = comparison_df.loc['Neural Network', 'f1']
    improvement = ((nn_f1 - dt_f1) / dt_f1) * 100
    
    print(f"\nNeural Network vs Decision Tree:")
    print(f"  Decision Tree F1:    {dt_f1:.4f}")
    print(f"  Neural Network F1:   {nn_f1:.4f}")
    print(f"  Improvement:         {improvement:.2f}%")

if 'Random Forest' in comparison_df.index and 'Neural Network' in comparison_df.index:
    rf_f1 = comparison_df.loc['Random Forest', 'f1']
    nn_f1 = comparison_df.loc['Neural Network', 'f1']
    improvement = ((nn_f1 - rf_f1) / rf_f1) * 100
    
    print(f"\nNeural Network vs Random Forest:")
    print(f"  Random Forest F1:    {rf_f1:.4f}")
    print(f"  Neural Network F1:   {nn_f1:.4f}")
    print(f"  Improvement:         {improvement:.2f}%")

# Analysis summary
print("\n" + "=" * 70)
print("💡 KEY INSIGHTS")
print("=" * 70)

print(f"""
1. Best Performing Model: {best_model}
   - Achieved {best_f1*100:.2f}% F1-Score
   - Demonstrates superior pattern recognition capability

2. Model Comparison:
   - Neural Network excels at complex pattern recognition
   - Random Forest provides good balance of accuracy and interpretability
   - Decision Tree offers simplicity but lower performance
   - SVM shows competitive performance but longer training time

3. Recommendations:
   - Use {best_model} for production deployment
   - Consider ensemble methods for further improvement
   - Monitor performance on new attack patterns
   - Implement continuous learning for adaptation
""")

# Save comparison results
comparison_df.to_csv('model_comparison_results.csv')
print("✓ Saved comparison results to 'model_comparison_results.csv'")

print("\n" + "=" * 70)
print("✅ PART 4 COMPLETE!")
print("=" * 70)
print("\nGenerated files:")
print("  - model_comparison.png (Bar chart comparison)")
print("  - model_radar_chart.png (Radar chart)")
print("  - model_comparison_results.csv (Results table)")
print("\nNext: Run 'python3 part5_server.py' and 'python3 part5_client.py'")
print("=" * 70)
