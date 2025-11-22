"""
Part 2: Machine Learning Model Implementation
Train and evaluate Decision Tree, Random Forest, and SVM models
"""

import pandas as pd
import numpy as np
import pickle
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report, confusion_matrix
import warnings
warnings.filterwarnings('ignore')

print("=" * 70)
print("PART 2: MACHINE LEARNING MODEL IMPLEMENTATION")
print("=" * 70)

# Load datasets
print("\n📂 Loading datasets...")
train_data = pd.read_csv('ids_training_data.csv')
test_data = pd.read_csv('ids_testing_data.csv')
print(f"✓ Training data: {train_data.shape}")
print(f"✓ Testing data: {test_data.shape}")

# Preprocessing
print("\n🔧 Preprocessing data...")
train = train_data.copy()
test = test_data.copy()

# Encode categorical features
categorical_cols = ['protocol_type', 'service', 'flag']
for col in categorical_cols:
    le = LabelEncoder()
    train[col] = le.fit_transform(train[col])
    test[col] = le.transform(test[col])

# Separate features and labels
X_train = train.drop('label', axis=1)
y_train = train['label']
X_test = test.drop('label', axis=1)
y_test = test['label']

# Encode labels
label_encoder = LabelEncoder()
y_train_encoded = label_encoder.fit_transform(y_train)
y_test_encoded = label_encoder.transform(y_test)

# Scale features
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print("✓ Preprocessing complete!")
print(f"  Features: {X_train_scaled.shape[1]}")
print(f"  Classes: {len(label_encoder.classes_)}")
print(f"  Class mapping: {dict(enumerate(label_encoder.classes_))}")

# Save scaler for later use
pickle.dump(scaler, open('scaler.pkl', 'wb'))
pickle.dump(label_encoder, open('label_encoder.pkl', 'wb'))

# Train models
results = {}

# Model 1: Decision Tree
print("\n" + "=" * 70)
print("1️⃣  TRAINING DECISION TREE")
print("=" * 70)
dt_model = DecisionTreeClassifier(random_state=42, max_depth=10)
dt_model.fit(X_train_scaled, y_train_encoded)
dt_pred = dt_model.predict(X_test_scaled)

results['Decision Tree'] = {
    'accuracy': accuracy_score(y_test_encoded, dt_pred),
    'precision': precision_score(y_test_encoded, dt_pred, average='weighted'),
    'recall': recall_score(y_test_encoded, dt_pred, average='weighted'),
    'f1': f1_score(y_test_encoded, dt_pred, average='weighted')
}

print(f"✓ Training complete!")
print(f"  Accuracy:  {results['Decision Tree']['accuracy']:.4f}")
print(f"  Precision: {results['Decision Tree']['precision']:.4f}")
print(f"  Recall:    {results['Decision Tree']['recall']:.4f}")
print(f"  F1-Score:  {results['Decision Tree']['f1']:.4f}")

# Model 2: Random Forest
print("\n" + "=" * 70)
print("2️⃣  TRAINING RANDOM FOREST")
print("=" * 70)
rf_model = RandomForestClassifier(n_estimators=100, random_state=42, max_depth=10, n_jobs=-1)
rf_model.fit(X_train_scaled, y_train_encoded)
rf_pred = rf_model.predict(X_test_scaled)

results['Random Forest'] = {
    'accuracy': accuracy_score(y_test_encoded, rf_pred),
    'precision': precision_score(y_test_encoded, rf_pred, average='weighted'),
    'recall': recall_score(y_test_encoded, rf_pred, average='weighted'),
    'f1': f1_score(y_test_encoded, rf_pred, average='weighted')
}

print(f"✓ Training complete!")
print(f"  Accuracy:  {results['Random Forest']['accuracy']:.4f}")
print(f"  Precision: {results['Random Forest']['precision']:.4f}")
print(f"  Recall:    {results['Random Forest']['recall']:.4f}")
print(f"  F1-Score:  {results['Random Forest']['f1']:.4f}")

# Save best model
pickle.dump(rf_model, open('rf_model.pkl', 'wb'))
print("✓ Saved Random Forest model to 'rf_model.pkl'")

# Model 3: SVM (on subset for speed)
print("\n" + "=" * 70)
print("3️⃣  TRAINING SVM (on 20% sample for speed)")
print("=" * 70)
# Use subset for faster training
sample_size = int(0.2 * len(X_train_scaled))
indices = np.random.choice(len(X_train_scaled), sample_size, replace=False)
X_train_sample = X_train_scaled[indices]
y_train_sample = y_train_encoded[indices]

svm_model = SVC(kernel='rbf', random_state=42)
svm_model.fit(X_train_sample, y_train_sample)
svm_pred = svm_model.predict(X_test_scaled)

results['SVM'] = {
    'accuracy': accuracy_score(y_test_encoded, svm_pred),
    'precision': precision_score(y_test_encoded, svm_pred, average='weighted'),
    'recall': recall_score(y_test_encoded, svm_pred, average='weighted'),
    'f1': f1_score(y_test_encoded, svm_pred, average='weighted')
}

print(f"✓ Training complete!")
print(f"  Accuracy:  {results['SVM']['accuracy']:.4f}")
print(f"  Precision: {results['SVM']['precision']:.4f}")
print(f"  Recall:    {results['SVM']['recall']:.4f}")
print(f"  F1-Score:  {results['SVM']['f1']:.4f}")

# Display results summary
print("\n" + "=" * 70)
print("📊 RESULTS SUMMARY")
print("=" * 70)

results_df = pd.DataFrame(results).T
print("\n", results_df.round(4))

# Find best model
best_model_name = results_df['f1'].idxmax()
best_f1 = results_df['f1'].max()
print(f"\n🏆 Best Model: {best_model_name} (F1-Score: {best_f1:.4f})")

# Detailed classification report for Random Forest
print("\n" + "=" * 70)
print("📋 DETAILED CLASSIFICATION REPORT (Random Forest)")
print("=" * 70)
print("\n", classification_report(y_test_encoded, rf_pred, 
                                  target_names=label_encoder.classes_,
                                  digits=4))

# Confusion Matrix
print("\n" + "=" * 70)
print("🔢 CONFUSION MATRIX (Random Forest)")
print("=" * 70)
cm = confusion_matrix(y_test_encoded, rf_pred)
cm_df = pd.DataFrame(cm, 
                     index=label_encoder.classes_, 
                     columns=label_encoder.classes_)
print("\n", cm_df)

# Save results
pickle.dump(results, open('ml_results.pkl', 'wb'))
print("\n✓ Results saved to 'ml_results.pkl'")

print("\n" + "=" * 70)
print("✅ PART 2 COMPLETE!")
print("=" * 70)
print("\nGenerated files:")
print("  - rf_model.pkl (Random Forest model)")
print("  - scaler.pkl (Feature scaler)")
print("  - label_encoder.pkl (Label encoder)")
print("  - ml_results.pkl (All results)")
print("\nNext: Run 'python3 part3_neural_network.py'")
print("=" * 70)
