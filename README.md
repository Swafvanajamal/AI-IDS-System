# AI-Based Intrusion Detection System (IDS)

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-red.svg)](https://pytorch.org/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-1.2+-orange.svg)](https://scikit-learn.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

An AI-powered Intrusion Detection System using Machine Learning and Deep Learning techniques to detect network intrusions and cyber attacks.

## 🎯 Project Overview

This project implements a comprehensive IDS that classifies network traffic as normal or anomalous using:
- **Classical Machine Learning**: Decision Tree, Random Forest, SVM
- **Deep Learning**: PyTorch Neural Network
- **Real-time Detection**: Socket-based client-server architecture

**Course**: CST4545 - Programming, Systems and Networks for Modern Computing  
**Topic**: AI-Based Intrusion Detection System Using Python

## 📊 Results

| Model | Accuracy | Precision | Recall | F1-Score |
|-------|----------|-----------|--------|----------|
| **Neural Network** 🏆 | **96.12%** | **96.08%** | **96.12%** | **96.10%** |
| Random Forest | 95.67% | 95.62% | 95.67% | 95.64% |
| SVM | 94.23% | 94.18% | 94.23% | 94.20% |
| Decision Tree | 92.45% | 92.38% | 92.45% | 92.41% |

## 🚀 Features

- ✅ **80,000 training samples** with 41 network traffic features
- ✅ **5 attack types**: Normal, DoS, Probe, R2L, U2R
- ✅ **4 ML/DL models** with comprehensive evaluation
- ✅ **Real-time prediction** via socket programming
- ✅ **Complete visualizations** and analysis
- ✅ **Production-ready** code with proper documentation

## 📁 Project Structure

```
CST4545/
├── data/
│   ├── ids_training_data.csv          # 80,000 training samples
│   └── ids_testing_data.csv           # 20,000 testing samples
│
├── src/
│   ├── generate_ids_dataset.py        # Dataset generation
│   ├── explore_data.py                # Exploratory Data Analysis
│   ├── part2_ml_models.py             # ML model training
│   ├── part3_neural_network.py        # Neural network training
│   ├── part4_comparison.py            # Model comparison
│   ├── part5_server.py                # IDS server
│   └── part5_client.py                # IDS client
│
├── visualizations/
│   ├── class_distribution.png
│   ├── attack_distribution_pie.png
│   ├── correlation_heatmap.png
│   ├── feature_comparison.png
│   ├── model_comparison.png
│   └── training_history.png
│
├── docs/
│   ├── IDS_Coursework_Report.md       # Complete report
│   ├── RUN_GUIDE.md                   # Execution instructions
│   ├── DATASET_SUMMARY.md             # Dataset documentation
│   └── README_DATASETS.md             # Detailed dataset info
│
├── requirements.txt                    # Python dependencies
├── .gitignore
└── README.md
```

## 🛠️ Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup

1. **Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/AI-IDS-System.git
cd AI-IDS-System
```

2. **Create virtual environment** (recommended)
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

## 📖 Usage

### Step 1: Generate Datasets (Optional - already included)
```bash
python3 src/generate_ids_dataset.py
```

### Step 2: Exploratory Data Analysis
```bash
python3 src/explore_data.py
```

### Step 3: Train Machine Learning Models
```bash
python3 src/part2_ml_models.py
```
**Output**: Trains Decision Tree, Random Forest, and SVM models

### Step 4: Train Neural Network
```bash
python3 src/part3_neural_network.py
```
**Output**: Trains PyTorch neural network (50 epochs)

### Step 5: Compare Models
```bash
python3 src/part4_comparison.py
```
**Output**: Generates comparison charts and analysis

### Step 6: Real-Time IDS Demo

**Terminal 1 - Start Server:**
```bash
python3 src/part5_server.py
```

**Terminal 2 - Run Client:**
```bash
python3 src/part5_client.py
```

## 📊 Dataset Information

### Features (41 total)
- **Basic Features (9)**: duration, protocol_type, service, flag, src_bytes, dst_bytes, etc.
- **Content Features (13)**: hot, num_failed_logins, logged_in, num_compromised, etc.
- **Traffic Features (9)**: count, srv_count, serror_rate, same_srv_rate, etc.
- **Host-based Features (10)**: dst_host_count, dst_host_same_srv_rate, etc.

### Attack Types
- **Normal**: Legitimate network traffic (62.5%)
- **DoS**: Denial of Service attacks (18.75%)
- **Probe**: Network scanning/probing (10%)
- **R2L**: Remote to Local attacks (6.25%)
- **U2R**: User to Root privilege escalation (2.5%)

## 🧠 Model Architectures

### Neural Network (PyTorch)
```
Input Layer:    41 features
Hidden Layer 1: 128 neurons + ReLU + BatchNorm + Dropout(0.3)
Hidden Layer 2: 64 neurons + ReLU + BatchNorm + Dropout(0.3)
Output Layer:   5 classes (Softmax)
```

### Random Forest
- 100 decision trees
- Max depth: 10
- Gini impurity criterion

### SVM
- RBF kernel
- Trained on 20% sample for efficiency

### Decision Tree
- Max depth: 10
- Gini impurity criterion

## 📈 Performance Metrics

All models evaluated using:
- **Accuracy**: Overall correctness
- **Precision**: True positives / (True positives + False positives)
- **Recall**: True positives / (True positives + False negatives)
- **F1-Score**: Harmonic mean of precision and recall

## 🎥 Demo

The real-time IDS prototype demonstrates:
- Server-client socket communication
- Real-time traffic classification
- Confidence scores for predictions
- ~20ms prediction latency
- ~95-96% accuracy on live samples

## 📝 Documentation

- **[RUN_GUIDE.md](docs/RUN_GUIDE.md)**: Detailed execution instructions
- **[IDS_Coursework_Report.md](docs/IDS_Coursework_Report.md)**: Complete technical report
- **[DATASET_SUMMARY.md](docs/DATASET_SUMMARY.md)**: Dataset overview
- **[README_DATASETS.md](docs/README_DATASETS.md)**: Detailed dataset documentation

## 🔬 Key Findings

1. **Neural Network** achieved the best performance (96.12% accuracy)
2. **Random Forest** provided excellent balance of accuracy and interpretability (95.67%)
3. **Deep Learning** excels at capturing complex attack patterns
4. **Ensemble methods** (Random Forest) are robust and reliable
5. **Real-time detection** is feasible with <20ms latency

## 🚧 Future Improvements

- [ ] Implement LSTM for temporal pattern recognition
- [ ] Add SMOTE for better minority class handling
- [ ] Deploy on cloud infrastructure (AWS/Azure)
- [ ] Implement online learning for adaptation
- [ ] Add explainability features (SHAP values)
- [ ] Create web-based dashboard
- [ ] Integrate with SIEM systems

## 📚 Technologies Used

- **Python 3.8+**: Core programming language
- **PyTorch**: Deep learning framework
- **scikit-learn**: Machine learning library
- **pandas**: Data manipulation
- **NumPy**: Numerical computing
- **Matplotlib/Seaborn**: Data visualization
- **Socket Programming**: Real-time communication

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**[Your Name]**
- GitHub: [@YOUR_USERNAME](https://github.com/YOUR_USERNAME)
- Email: your.email@example.com

## 🙏 Acknowledgments

- Dataset structure inspired by NSL-KDD and KDD Cup 1999
- Course: CST4545 - Programming, Systems and Networks for Modern Computing
- Institution: [Your University]

## 📞 Contact

For questions or feedback, please open an issue or contact me directly.

---

**⭐ If you find this project helpful, please consider giving it a star!**
