# IDS Dataset Summary for CST4545 Coursework

## 📋 Overview

This package contains **complete datasets** for your AI-Based Intrusion Detection System (IDS) coursework. All files have been generated and are ready to use for your project.

## 📦 Package Contents

### 1. **Dataset Files** (Main Data)
- ✅ `ids_training_data.csv` - **80,000 samples** for training ML/NN models
- ✅ `ids_testing_data.csv` - **20,000 samples** for testing and evaluation

### 2. **Documentation**
- ✅ `README_DATASETS.md` - Comprehensive dataset documentation
  - Complete feature descriptions (all 41 features)
  - Attack type explanations
  - Usage instructions and code examples
  - Preprocessing tips

### 3. **Python Scripts**
- ✅ `generate_ids_dataset.py` - Dataset generator (already executed)
- ✅ `explore_data.py` - Exploratory Data Analysis script (already executed)

### 4. **Visualizations** (Generated)
- ✅ `class_distribution.png` - Bar charts showing class distribution
- ✅ `attack_distribution_pie.png` - Pie chart of attack types
- ✅ `correlation_heatmap.png` - Feature correlation heatmap
- ✅ `feature_comparison.png` - Feature distributions across attack types

## 📊 Dataset Specifications

### Training Dataset
- **Total Samples**: 80,000
- **Features**: 41 network traffic features
- **Classes**: 5 (normal, dos, probe, r2l, u2r)
- **File Size**: ~29.8 MB

### Testing Dataset
- **Total Samples**: 20,000
- **Features**: 41 network traffic features
- **Classes**: 5 (normal, dos, probe, r2l, u2r)
- **File Size**: ~7.4 MB

### Class Distribution (Both Datasets)

| Attack Type | Training | Testing | Percentage | Description |
|-------------|----------|---------|------------|-------------|
| **Normal** | 50,000 | 12,500 | 62.50% | Legitimate traffic |
| **DoS** | 15,000 | 3,750 | 18.75% | Denial of Service attacks |
| **Probe** | 8,000 | 2,000 | 10.00% | Network scanning/probing |
| **R2L** | 5,000 | 1,250 | 6.25% | Remote to Local attacks |
| **U2R** | 2,000 | 500 | 2.50% | User to Root privilege escalation |

## 🎯 Quick Start Guide

### Step 1: Load the Data

```python
import pandas as pd

# Load datasets
train_data = pd.read_csv('ids_training_data.csv')
test_data = pd.read_csv('ids_testing_data.csv')

# Check the data
print(f"Training shape: {train_data.shape}")
print(f"Testing shape: {test_data.shape}")
print(f"\nClass distribution:\n{train_data['label'].value_counts()}")
```

### Step 2: Explore the Data

Run the provided exploration script:
```bash
python3 explore_data.py
```

This will generate all visualizations and statistics needed for **Part 1 (EDA)** of your coursework.

### Step 3: Preprocess for ML Models

```python
from sklearn.preprocessing import LabelEncoder, StandardScaler

# Encode categorical features
categorical_cols = ['protocol_type', 'service', 'flag']
for col in categorical_cols:
    le = LabelEncoder()
    train_data[col] = le.fit_transform(train_data[col])
    test_data[col] = le.transform(test_data[col])

# Separate features and labels
X_train = train_data.drop('label', axis=1)
y_train = train_data['label']
X_test = test_data.drop('label', axis=1)
y_test = test_data['label']

# Scale features
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
```

## 🔍 Features Overview

### 41 Network Traffic Features

The datasets contain features in 4 categories:

1. **Basic Features (9)**: duration, protocol_type, service, flag, src_bytes, dst_bytes, land, wrong_fragment, urgent

2. **Content Features (13)**: hot, num_failed_logins, logged_in, num_compromised, root_shell, su_attempted, num_root, num_file_creations, num_shells, num_access_files, num_outbound_cmds, is_host_login, is_guest_login

3. **Traffic Features (9)**: count, srv_count, serror_rate, srv_serror_rate, rerror_rate, srv_rerror_rate, same_srv_rate, diff_srv_rate, srv_diff_host_rate

4. **Host-based Features (10)**: dst_host_count, dst_host_srv_count, dst_host_same_srv_rate, dst_host_diff_srv_rate, dst_host_same_src_port_rate, dst_host_srv_diff_host_rate, dst_host_serror_rate, dst_host_srv_serror_rate, dst_host_rerror_rate, dst_host_srv_rerror_rate

See `README_DATASETS.md` for detailed descriptions of each feature.

## 📝 Coursework Mapping

### Part 1: Exploratory Data Analysis (EDA) ✅
**All required analyses are ready!**

You need to present:
- ✅ Dataset shapes - Available in both CSV files
- ✅ Summary statistics - Run `explore_data.py` or use `train_data.describe()`
- ✅ Percentage distribution - Shown in generated visualizations
- ✅ Bar chart (normal vs attack) - `class_distribution.png`
- ✅ Correlation heatmap - `correlation_heatmap.png`
- ✅ Attack type distribution - `attack_distribution_pie.png`

### Part 2: ML Model Implementation
Use the preprocessed data to train:
- Decision Tree
- Random Forest
- Support Vector Machine (SVM)
- k-Means (or other ML algorithms)

### Part 3: Neural Network Model
Use PyTorch to implement a neural network with the same data.

### Part 4: Model Comparison
Compare all models using:
- Accuracy
- Precision
- Recall
- F1-Score

### Part 5: Real-Time IDS Prototype
Create server-client socket program using trained models.

## 💡 Tips for Success

### For Binary Classification (Normal vs Attack)
```python
# Create binary labels
train_data['binary_label'] = train_data['label'].apply(
    lambda x: 0 if x == 'normal' else 1
)
```

### For Multi-class Classification (5 classes)
```python
# Encode labels
from sklearn.preprocessing import LabelEncoder
le = LabelEncoder()
y_train_encoded = le.fit_transform(y_train)
y_test_encoded = le.transform(y_test)
```

### Handling Imbalanced Classes
Consider using:
- Class weights in your models
- SMOTE (Synthetic Minority Over-sampling Technique)
- Stratified sampling

### Model Evaluation
```python
from sklearn.metrics import classification_report, confusion_matrix

# Get predictions
y_pred = model.predict(X_test_scaled)

# Detailed evaluation
print(classification_report(y_test, y_pred))
print(confusion_matrix(y_test, y_pred))
```

## 📚 Additional Resources

### Categorical Feature Values

**Protocol Types**: tcp, udp, icmp

**Services**: http, smtp, ftp, ssh, telnet, dns, https, private, ecr_i

**Flags**: SF, S0, REJ, RSTR, SH

### Attack Type Characteristics

**DoS Attacks**:
- High connection counts
- High SYN error rates
- Short duration

**Probe Attacks**:
- Multiple service attempts
- High diversity in connections
- High error rates

**R2L Attacks**:
- Failed login attempts
- Unauthorized access patterns
- Guest login usage

**U2R Attacks**:
- Root shell attempts
- File creation operations
- Privilege escalation indicators

## ✅ Verification Checklist

Before starting your coursework, verify:
- [ ] Both CSV files load successfully
- [ ] Training data has 80,000 rows and 42 columns
- [ ] Testing data has 20,000 rows and 42 columns
- [ ] All 5 attack types are present in both datasets
- [ ] Visualizations are generated correctly
- [ ] No missing values in the datasets

## 🆘 Troubleshooting

### Issue: "File not found"
**Solution**: Make sure you're in the correct directory:
```bash
cd /Users/macbookpro/Downloads/CST4545
```

### Issue: "Module not found"
**Solution**: Install required packages:
```bash
pip3 install pandas numpy matplotlib seaborn scikit-learn
```

### Issue: Memory error when loading data
**Solution**: Load data in chunks or use:
```python
train_data = pd.read_csv('ids_training_data.csv', low_memory=False)
```

## 📞 Support

For detailed information:
- Read `README_DATASETS.md` for comprehensive documentation
- Check `Coursework (1).pdf` for assignment requirements
- Review generated visualizations for insights

---

## 🎓 Final Notes

✅ **All datasets are ready to use**  
✅ **All visualizations are pre-generated**  
✅ **Complete documentation provided**  
✅ **Example code included**

You now have everything you need to complete your IDS coursework successfully!

**Good luck with your project! 🚀**

---

**Generated for**: CST4545 - Programming, Systems and Networks for Modern Computing  
**Topic**: AI-Based Intrusion Detection System (IDS) Using Python  
**Deadline**: 12/12/2025 – 23:59:00
