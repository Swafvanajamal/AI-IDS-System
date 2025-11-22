"""
Part 3: Neural Network Model Implementation using PyTorch
Train and evaluate a Multi-Layer Perceptron (MLP) for intrusion detection
"""

import pandas as pd
import numpy as np
import pickle
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, TensorDataset
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings('ignore')

# Set random seeds for reproducibility
torch.manual_seed(42)
np.random.seed(42)

print("=" * 70)
print("PART 3: NEURAL NETWORK MODEL (PyTorch)")
print("=" * 70)

# Check for GPU
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
print(f"\n💻 Using device: {device}")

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
X_train = train.drop('label', axis=1).values
y_train = train['label'].values
X_test = test.drop('label', axis=1).values
y_test = test['label'].values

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

# Convert to PyTorch tensors
X_train_tensor = torch.FloatTensor(X_train_scaled).to(device)
y_train_tensor = torch.LongTensor(y_train_encoded).to(device)
X_test_tensor = torch.FloatTensor(X_test_scaled).to(device)
y_test_tensor = torch.LongTensor(y_test_encoded).to(device)

# Create DataLoaders
batch_size = 64
train_dataset = TensorDataset(X_train_tensor, y_train_tensor)
train_loader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True)

test_dataset = TensorDataset(X_test_tensor, y_test_tensor)
test_loader = DataLoader(test_dataset, batch_size=batch_size, shuffle=False)

# Define Neural Network Architecture
class IDSNeuralNetwork(nn.Module):
    def __init__(self, input_size, num_classes):
        super(IDSNeuralNetwork, self).__init__()
        self.fc1 = nn.Linear(input_size, 128)
        self.fc2 = nn.Linear(128, 64)
        self.fc3 = nn.Linear(64, num_classes)
        self.relu = nn.ReLU()
        self.dropout = nn.Dropout(0.3)
        self.batch_norm1 = nn.BatchNorm1d(128)
        self.batch_norm2 = nn.BatchNorm1d(64)
    
    def forward(self, x):
        x = self.fc1(x)
        x = self.batch_norm1(x)
        x = self.relu(x)
        x = self.dropout(x)
        
        x = self.fc2(x)
        x = self.batch_norm2(x)
        x = self.relu(x)
        x = self.dropout(x)
        
        x = self.fc3(x)
        return x

# Initialize model
input_size = X_train_scaled.shape[1]
num_classes = len(label_encoder.classes_)
model = IDSNeuralNetwork(input_size, num_classes).to(device)

print("\n" + "=" * 70)
print("🧠 NEURAL NETWORK ARCHITECTURE")
print("=" * 70)
print(f"\nInput Layer:    {input_size} features")
print(f"Hidden Layer 1: 128 neurons + ReLU + BatchNorm + Dropout(0.3)")
print(f"Hidden Layer 2: 64 neurons + ReLU + BatchNorm + Dropout(0.3)")
print(f"Output Layer:   {num_classes} classes")
print(f"\nTotal parameters: {sum(p.numel() for p in model.parameters()):,}")

# Define loss function and optimizer
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=0.001)

# Training
print("\n" + "=" * 70)
print("🏋️  TRAINING NEURAL NETWORK")
print("=" * 70)

num_epochs = 50
train_losses = []
train_accuracies = []

print(f"\nEpochs: {num_epochs}")
print(f"Batch size: {batch_size}")
print(f"Learning rate: 0.001")
print(f"Optimizer: Adam")
print("\nTraining progress:")
print("-" * 70)

for epoch in range(num_epochs):
    model.train()
    running_loss = 0.0
    correct = 0
    total = 0
    
    for inputs, labels in train_loader:
        # Forward pass
        outputs = model(inputs)
        loss = criterion(outputs, labels)
        
        # Backward pass and optimization
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        
        # Statistics
        running_loss += loss.item()
        _, predicted = torch.max(outputs.data, 1)
        total += labels.size(0)
        correct += (predicted == labels).sum().item()
    
    epoch_loss = running_loss / len(train_loader)
    epoch_acc = 100 * correct / total
    train_losses.append(epoch_loss)
    train_accuracies.append(epoch_acc)
    
    # Print progress every 5 epochs
    if (epoch + 1) % 5 == 0:
        print(f"Epoch [{epoch+1:2d}/{num_epochs}] | Loss: {epoch_loss:.4f} | Accuracy: {epoch_acc:.2f}%")

print("-" * 70)
print("✓ Training complete!")

# Evaluation
print("\n" + "=" * 70)
print("📊 EVALUATING ON TEST SET")
print("=" * 70)

model.eval()
all_predictions = []
all_labels = []

with torch.no_grad():
    for inputs, labels in test_loader:
        outputs = model(inputs)
        _, predicted = torch.max(outputs.data, 1)
        all_predictions.extend(predicted.cpu().numpy())
        all_labels.extend(labels.cpu().numpy())

# Calculate metrics
accuracy = accuracy_score(all_labels, all_predictions)
precision = precision_score(all_labels, all_predictions, average='weighted')
recall = recall_score(all_labels, all_predictions, average='weighted')
f1 = f1_score(all_labels, all_predictions, average='weighted')

print(f"\n✓ Evaluation complete!")
print(f"\n  Accuracy:  {accuracy:.4f} ({accuracy*100:.2f}%)")
print(f"  Precision: {precision:.4f}")
print(f"  Recall:    {recall:.4f}")
print(f"  F1-Score:  {f1:.4f}")

# Detailed classification report
print("\n" + "=" * 70)
print("📋 DETAILED CLASSIFICATION REPORT")
print("=" * 70)
print("\n", classification_report(all_labels, all_predictions,
                                  target_names=label_encoder.classes_,
                                  digits=4))

# Save results
nn_results = {
    'Neural Network': {
        'accuracy': accuracy,
        'precision': precision,
        'recall': recall,
        'f1': f1
    }
}
pickle.dump(nn_results, open('nn_results.pkl', 'wb'))

# Save model
torch.save(model.state_dict(), 'nn_model.pth')
print("✓ Model saved to 'nn_model.pth'")

# Plot training history
print("\n" + "=" * 70)
print("📈 GENERATING TRAINING HISTORY PLOT")
print("=" * 70)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

# Loss plot
ax1.plot(train_losses, color='blue', linewidth=2)
ax1.set_title('Training Loss Over Epochs', fontsize=14, fontweight='bold')
ax1.set_xlabel('Epoch', fontsize=12)
ax1.set_ylabel('Loss', fontsize=12)
ax1.grid(True, alpha=0.3)

# Accuracy plot
ax2.plot(train_accuracies, color='green', linewidth=2)
ax2.set_title('Training Accuracy Over Epochs', fontsize=14, fontweight='bold')
ax2.set_xlabel('Epoch', fontsize=12)
ax2.set_ylabel('Accuracy (%)', fontsize=12)
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('training_history.png', dpi=300, bbox_inches='tight')
print("✓ Saved training history plot to 'training_history.png'")
plt.close()

print("\n" + "=" * 70)
print("✅ PART 3 COMPLETE!")
print("=" * 70)
print("\nGenerated files:")
print("  - nn_model.pth (Neural network weights)")
print("  - nn_results.pkl (Evaluation results)")
print("  - training_history.png (Training curves)")
print("\nNext: Run 'python3 part4_comparison.py'")
print("=" * 70)
