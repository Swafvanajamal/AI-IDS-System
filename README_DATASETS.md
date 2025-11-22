# IDS Dataset Documentation

## Overview
This directory contains datasets for the **AI-Based Intrusion Detection System (IDS)** coursework. The datasets simulate network traffic data with both normal and malicious (attack) patterns.

## Dataset Files

### 1. `ids_training_data.csv`
- **Total Samples**: 80,000
- **Purpose**: Training machine learning and neural network models
- **Features**: 41 network traffic features + 1 label column

### 2. `ids_testing_data.csv`
- **Total Samples**: 20,000
- **Purpose**: Evaluating model performance
- **Features**: 41 network traffic features + 1 label column

## Dataset Structure

### Features (41 total)
The datasets contain 41 features based on the NSL-KDD dataset structure:

#### Basic Features (9)
1. **duration**: Length of the connection in seconds
2. **protocol_type**: Type of protocol (tcp, udp, icmp)
3. **service**: Network service (http, ftp, smtp, ssh, telnet, etc.)
4. **flag**: Status of the connection (SF, S0, REJ, RSTR, SH)
5. **src_bytes**: Number of data bytes from source to destination
6. **dst_bytes**: Number of data bytes from destination to source
7. **land**: 1 if connection is from/to the same host/port; 0 otherwise
8. **wrong_fragment**: Number of "wrong" fragments
9. **urgent**: Number of urgent packets

#### Content Features (13)
10. **hot**: Number of "hot" indicators
11. **num_failed_logins**: Number of failed login attempts
12. **logged_in**: 1 if successfully logged in; 0 otherwise
13. **num_compromised**: Number of "compromised" conditions
14. **root_shell**: 1 if root shell is obtained; 0 otherwise
15. **su_attempted**: 1 if "su root" command attempted; 0 otherwise
16. **num_root**: Number of "root" accesses
17. **num_file_creations**: Number of file creation operations
18. **num_shells**: Number of shell prompts
19. **num_access_files**: Number of operations on access control files
20. **num_outbound_cmds**: Number of outbound commands in an ftp session
21. **is_host_login**: 1 if the login belongs to the "host" list; 0 otherwise
22. **is_guest_login**: 1 if the login is a "guest" login; 0 otherwise

#### Traffic Features (9)
23. **count**: Number of connections to the same host as the current connection in the past 2 seconds
24. **srv_count**: Number of connections to the same service as the current connection in the past 2 seconds
25. **serror_rate**: % of connections that have "SYN" errors
26. **srv_serror_rate**: % of connections that have "SYN" errors (for same service)
27. **rerror_rate**: % of connections that have "REJ" errors
28. **srv_rerror_rate**: % of connections that have "REJ" errors (for same service)
29. **same_srv_rate**: % of connections to the same service
30. **diff_srv_rate**: % of connections to different services
31. **srv_diff_host_rate**: % of connections to different hosts (for same service)

#### Host-based Traffic Features (10)
32. **dst_host_count**: Count of connections having the same destination host
33. **dst_host_srv_count**: Count of connections having the same destination host and using the same service
34. **dst_host_same_srv_rate**: % of connections having the same destination host and using the same service
35. **dst_host_diff_srv_rate**: % of different services on the current host
36. **dst_host_same_src_port_rate**: % of connections to the current host having the same src port
37. **dst_host_srv_diff_host_rate**: % of connections to the same service coming from different hosts
38. **dst_host_serror_rate**: % of connections to the current host that have an S0 error
39. **dst_host_srv_serror_rate**: % of connections to the current host and specified service that have an S0 error
40. **dst_host_rerror_rate**: % of connections to the current host that have an RST error
41. **dst_host_srv_rerror_rate**: % of connections to the current host and specified service that have an RST error

#### Label
42. **label**: Class label indicating the type of traffic

## Attack Types

The datasets contain 5 different classes:

### 1. Normal Traffic (62.5%)
- **Training**: 50,000 samples
- **Testing**: 12,500 samples
- **Description**: Legitimate network traffic with normal patterns

### 2. DoS (Denial of Service) Attacks (18.75%)
- **Training**: 15,000 samples
- **Testing**: 3,750 samples
- **Description**: Attacks that make computing or memory resources too busy to handle legitimate requests
- **Characteristics**:
  - High connection counts
  - High SYN error rates
  - Low duration connections
  - Minimal data transfer

### 3. Probe Attacks (10%)
- **Training**: 8,000 samples
- **Testing**: 2,000 samples
- **Description**: Surveillance and probing attacks to gather information about the network
- **Characteristics**:
  - High diversity in services accessed
  - High error rates
  - Multiple connection attempts
  - Low same-service rates

### 4. R2L (Remote to Local) Attacks (6.25%)
- **Training**: 5,000 samples
- **Testing**: 1,250 samples
- **Description**: Unauthorized access from a remote machine
- **Characteristics**:
  - Multiple failed login attempts
  - Access to sensitive files
  - Attempts to gain root access
  - Suspicious login patterns

### 5. U2R (User to Root) Attacks (2.5%)
- **Training**: 2,000 samples
- **Testing**: 500 samples
- **Description**: Unauthorized access to local superuser (root) privileges
- **Characteristics**:
  - High number of compromised conditions
  - Root shell access attempts
  - File creation operations
  - Shell prompt access
  - Elevated privilege indicators

## Class Distribution

### Training Dataset
| Class  | Count  | Percentage |
|--------|--------|------------|
| Normal | 50,000 | 62.50%     |
| DoS    | 15,000 | 18.75%     |
| Probe  | 8,000  | 10.00%     |
| R2L    | 5,000  | 6.25%      |
| U2R    | 2,000  | 2.50%      |
| **Total** | **80,000** | **100%** |

### Testing Dataset
| Class  | Count  | Percentage |
|--------|--------|------------|
| Normal | 12,500 | 62.50%     |
| DoS    | 3,750  | 18.75%     |
| Probe  | 2,000  | 10.00%     |
| R2L    | 1,250  | 6.25%      |
| U2R    | 500    | 2.50%      |
| **Total** | **20,000** | **100%** |

## Data Generation

The datasets were generated using the `generate_ids_dataset.py` script, which creates realistic network traffic patterns based on:
- Statistical distributions matching real-world network behavior
- Attack signatures from cybersecurity research
- NSL-KDD dataset structure and characteristics

## Usage Instructions

### Loading the Data in Python

```python
import pandas as pd

# Load training data
train_data = pd.read_csv('ids_training_data.csv')

# Load testing data
test_data = pd.read_csv('ids_testing_data.csv')

# View basic information
print(train_data.info())
print(train_data.head())

# Check class distribution
print(train_data['label'].value_counts())
```

### Data Preprocessing Tips

1. **Categorical Encoding**: Encode categorical features (protocol_type, service, flag)
   ```python
   from sklearn.preprocessing import LabelEncoder
   
   categorical_cols = ['protocol_type', 'service', 'flag']
   for col in categorical_cols:
       le = LabelEncoder()
       train_data[col] = le.fit_transform(train_data[col])
       test_data[col] = le.transform(test_data[col])
   ```

2. **Feature Scaling**: Normalize numerical features
   ```python
   from sklearn.preprocessing import StandardScaler
   
   # Separate features and labels
   X_train = train_data.drop('label', axis=1)
   y_train = train_data['label']
   
   # Scale features
   scaler = StandardScaler()
   X_train_scaled = scaler.fit_transform(X_train)
   ```

3. **Label Encoding**: Convert attack labels to numerical format
   ```python
   # Binary classification (Normal vs Attack)
   train_data['binary_label'] = train_data['label'].apply(
       lambda x: 0 if x == 'normal' else 1
   )
   
   # Multi-class classification
   label_encoder = LabelEncoder()
   train_data['encoded_label'] = label_encoder.fit_transform(train_data['label'])
   ```

## Evaluation Metrics

For evaluating your IDS models, use the following metrics:

1. **Accuracy**: Overall correctness of predictions
2. **Precision**: Proportion of true positives among predicted positives
3. **Recall**: Proportion of true positives among actual positives
4. **F1-Score**: Harmonic mean of precision and recall

```python
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report

# For binary classification
y_pred = model.predict(X_test)
print(f"Accuracy: {accuracy_score(y_test, y_pred)}")
print(f"Precision: {precision_score(y_test, y_pred, average='weighted')}")
print(f"Recall: {recall_score(y_test, y_pred, average='weighted')}")
print(f"F1-Score: {f1_score(y_test, y_pred, average='weighted')}")

# Detailed report
print(classification_report(y_test, y_pred))
```

## Notes

- The datasets are **balanced** to ensure fair representation of all attack types
- **Imbalanced classes** (U2R has fewer samples) reflect real-world scenarios where certain attacks are rarer
- The data is **pre-shuffled** to ensure random distribution
- All features are **complete** with no missing values
- Categorical features (protocol_type, service, flag) need encoding before model training

## References

This dataset structure is inspired by:
- NSL-KDD Dataset
- KDD Cup 1999 Dataset
- Modern intrusion detection research

## Support

For questions about the dataset or coursework, refer to:
- Coursework PDF: `Coursework (1).pdf`
- Dataset Generator: `generate_ids_dataset.py`

---
**Generated for**: CST4545 - Programming, Systems and Networks for Modern Computing  
**Coursework**: AI-Based Intrusion Detection System (IDS) Using Python  
**Deadline**: 12/12/2025 – 23:59:00
