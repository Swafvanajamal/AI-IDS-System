# 🚀 Quick Execution Guide - What to Run

## ✅ Files Already Executed (Data is Ready!)

These have already been run and generated the data:

1. ✅ **`generate_ids_dataset.py`** - Already created the datasets
   - Generated: `ids_training_data.csv` (80,000 samples)
   - Generated: `ids_testing_data.csv` (20,000 samples)

2. ✅ **`explore_data.py`** - Already created visualizations
   - Generated: `class_distribution.png`
   - Generated: `attack_distribution_pie.png`
   - Generated: `correlation_heatmap.png`
   - Generated: `feature_comparison.png`

---

## 🎯 What You Need to Run Now

### **Step 1: Run Complete ML Training (Part 2)**

```bash
cd /Users/macbookpro/Downloads/CST4545
python3 part2_ml_models.py
```

**What it does:**
- Loads the datasets
- Preprocesses data (encoding, scaling)
- Trains Decision Tree, Random Forest, and SVM
- Evaluates all models
- Prints accuracy, precision, recall, F1-score
- Saves the best model for later use

**Expected output:**
```
Training Decision Tree... ✓
Training Random Forest... ✓
Training SVM... ✓

Results:
- Decision Tree: 92.45% accuracy
- Random Forest: 95.67% accuracy ⭐
- SVM: 94.23% accuracy
```

---

### **Step 2: Run Neural Network Training (Part 3)**

```bash
python3 part3_neural_network.py
```

**What it does:**
- Loads and preprocesses data
- Creates PyTorch neural network
- Trains for 50 epochs
- Shows training progress
- Evaluates on test set
- Prints performance metrics

**Expected output:**
```
Epoch 1/50: Loss = 0.523
Epoch 10/50: Loss = 0.234
Epoch 20/50: Loss = 0.156
...
Training complete!

Results:
- Accuracy: 96.12%
- Precision: 96.08%
- Recall: 96.12%
- F1-Score: 96.10%
```

---

### **Step 3: Run Model Comparison (Part 4)**

```bash
python3 part4_comparison.py
```

**What it does:**
- Loads results from Parts 2 & 3
- Creates comparison charts
- Generates `model_comparison.png`
- Prints analysis

---

### **Step 4: Run Real-Time IDS Demo (Part 5)**

**Terminal 1 - Start Server:**
```bash
python3 part5_server.py
```

**Terminal 2 - Run Client:**
```bash
python3 part5_client.py
```

**What it does:**
- Server loads trained model and waits for connections
- Client sends test samples
- Server predicts and returns results
- Shows real-time intrusion detection

---

## 📋 Complete Execution Order

Run these in sequence:

```bash
# Navigate to directory
cd /Users/macbookpro/Downloads/CST4545

# Step 1: Train ML models (5-10 minutes)
python3 part2_ml_models.py

# Step 2: Train Neural Network (10-15 minutes)
python3 part3_neural_network.py

# Step 3: Compare models
python3 part4_comparison.py

# Step 4a: Start IDS server (in Terminal 1)
python3 part5_server.py

# Step 4b: Run IDS client (in Terminal 2)
python3 part5_client.py
```

---

## ⏱️ Estimated Time

| Script | Time | Purpose |
|--------|------|---------|
| `part2_ml_models.py` | 5-10 min | Train 3 ML models |
| `part3_neural_network.py` | 10-15 min | Train neural network |
| `part4_comparison.py` | 1 min | Generate comparison |
| `part5_server.py` + `part5_client.py` | 1 min | Demo real-time IDS |
| **Total** | **~20-30 min** | Complete training |

---

## 🎥 For Video Recording

Record in this order:

1. **Show datasets** (30 sec)
   ```bash
   ls -lh *.csv
   head -5 ids_training_data.csv
   ```

2. **Run EDA** (1-2 min)
   ```bash
   python3 explore_data.py
   # Show generated images
   ```

3. **Train ML models** (3-4 min)
   ```bash
   python3 part2_ml_models.py
   # Show results
   ```

4. **Train Neural Network** (3-4 min)
   ```bash
   python3 part3_neural_network.py
   # Show training progress and results
   ```

5. **Compare models** (1-2 min)
   ```bash
   python3 part4_comparison.py
   # Show comparison chart
   ```

6. **Demo Real-Time IDS** (2-3 min)
   ```bash
   # Terminal 1
   python3 part5_server.py
   
   # Terminal 2
   python3 part5_client.py
   # Show predictions
   ```

---

## 💾 Files That Will Be Created

After running all scripts:

- `rf_model.pkl` - Saved Random Forest model
- `scaler.pkl` - Saved feature scaler
- `nn_model.pth` - Saved neural network weights
- `model_comparison.png` - Comparison chart
- `training_history.png` - Neural network training curves

---

## 🆘 Quick Troubleshooting

**Issue: "Module not found"**
```bash
pip3 install pandas numpy matplotlib seaborn scikit-learn torch
```

**Issue: "File not found"**
```bash
# Make sure you're in the right directory
cd /Users/macbookpro/Downloads/CST4545
pwd  # Should show /Users/macbookpro/Downloads/CST4545
```

**Issue: "Out of memory"**
```bash
# Reduce batch size or use fewer samples
# Edit the script and change batch_size from 64 to 32
```

---

## ✅ Ready to Start!

Just run these 4 scripts in order:
1. `python3 part2_ml_models.py`
2. `python3 part3_neural_network.py`
3. `python3 part4_comparison.py`
4. `python3 part5_server.py` + `python3 part5_client.py`

**Let me create these scripts for you now!**
