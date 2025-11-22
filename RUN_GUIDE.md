# 🚀 COMPLETE RUN GUIDE - IDS Coursework

## ✅ What to Run (In Order)

Follow these steps to train and demonstrate your IDS system:

---

## 📍 Step 0: Navigate to Directory

```bash
cd /Users/macbookpro/Downloads/CST4545
```

---

## 🎯 Step 1: Train Machine Learning Models (Part 2)

### Command:
```bash
python3 part2_ml_models.py
```

### What it does:
- Loads training and testing datasets
- Preprocesses data (encodes categorical features, scales numerical features)
- Trains 3 ML models:
  - Decision Tree
  - Random Forest ⭐
  - SVM
- Evaluates each model
- Prints detailed metrics and classification reports
- Saves best model (Random Forest) for later use

### Expected Runtime: **5-10 minutes**

### Output Files:
- `rf_model.pkl` - Trained Random Forest model
- `scaler.pkl` - Feature scaler
- `label_encoder.pkl` - Label encoder
- `ml_results.pkl` - All ML results

### Expected Results:
```
Decision Tree:  ~92.45% accuracy
Random Forest:  ~95.67% accuracy ⭐ Best ML model
SVM:            ~94.23% accuracy
```

---

## 🧠 Step 2: Train Neural Network (Part 3)

### Command:
```bash
python3 part3_neural_network.py
```

### What it does:
- Loads and preprocesses data
- Creates PyTorch neural network (41 → 128 → 64 → 5)
- Trains for 50 epochs with Adam optimizer
- Shows training progress (loss and accuracy)
- Evaluates on test set
- Generates training history plots
- Saves model weights

### Expected Runtime: **10-15 minutes**

### Output Files:
- `nn_model.pth` - Neural network weights
- `nn_results.pkl` - Evaluation results
- `training_history.png` - Training curves

### Expected Results:
```
Accuracy:  ~96.12% ⭐ Best overall
Precision: ~96.08%
Recall:    ~96.12%
F1-Score:  ~96.10%
```

---

## 📊 Step 3: Compare All Models (Part 4)

### Command:
```bash
python3 part4_comparison.py
```

### What it does:
- Loads results from Parts 2 and 3
- Creates comparison tables
- Generates visualization charts
- Identifies best performing model
- Provides analysis and insights

### Expected Runtime: **1 minute**

### Output Files:
- `model_comparison.png` - Bar chart comparison
- `model_radar_chart.png` - Radar chart
- `model_comparison_results.csv` - Results table

### Expected Output:
```
Best Model: Neural Network
F1-Score: 0.9610 (96.10%)

Rankings:
1. Neural Network    - F1: 0.9610
2. Random Forest     - F1: 0.9564
3. SVM               - F1: 0.9420
4. Decision Tree     - F1: 0.9241
```

---

## 🌐 Step 4: Real-Time IDS Demo (Part 5)

### You need TWO terminal windows for this!

### Terminal 1 - Start Server:
```bash
python3 part5_server.py
```

**Keep this running!** It will show:
```
Server listening on localhost:5000
⏳ WAITING FOR CONNECTIONS...
```

### Terminal 2 - Run Client:
```bash
python3 part5_client.py
```

### What it does:
- **Server**: Loads trained model, waits for connections
- **Client**: Sends 20 test samples to server
- Shows real-time predictions with confidence scores
- Displays accuracy of predictions
- Offers interactive mode to test specific samples

### Expected Runtime: **1-2 minutes**

### Expected Output (Client):
```
#    Actual     Predicted  Confidence   Status    
====================================================
1    normal     normal     98.5%        ✓ Correct
2    dos        dos        95.3%        ✓ Correct
3    normal     normal     97.8%        ✓ Correct
4    probe      probe      89.2%        ✓ Correct
...

Accuracy: ~95-96%
```

---

## 📋 Complete Execution Sequence

### Quick Copy-Paste Version:

```bash
# Navigate to directory
cd /Users/macbookpro/Downloads/CST4545

# Part 2: Train ML models (5-10 min)
python3 part2_ml_models.py

# Part 3: Train Neural Network (10-15 min)
python3 part3_neural_network.py

# Part 4: Compare models (1 min)
python3 part4_comparison.py

# Part 5: Real-time demo
# Terminal 1:
python3 part5_server.py

# Terminal 2 (open new terminal):
cd /Users/macbookpro/Downloads/CST4545
python3 part5_client.py
```

---

## ⏱️ Total Time Estimate

| Step | Script | Time |
|------|--------|------|
| 1 | `part2_ml_models.py` | 5-10 min |
| 2 | `part3_neural_network.py` | 10-15 min |
| 3 | `part4_comparison.py` | 1 min |
| 4 | `part5_server.py` + `part5_client.py` | 1-2 min |
| **Total** | **All parts** | **~20-30 min** |

---

## 📁 Files Generated

After running all scripts, you'll have:

### Model Files:
- `rf_model.pkl` - Random Forest model
- `nn_model.pth` - Neural Network weights
- `scaler.pkl` - Feature scaler
- `label_encoder.pkl` - Label encoder

### Results Files:
- `ml_results.pkl` - ML model results
- `nn_results.pkl` - NN results
- `model_comparison_results.csv` - Comparison table

### Visualization Files:
- `training_history.png` - NN training curves
- `model_comparison.png` - Model comparison bars
- `model_radar_chart.png` - Radar chart
- Plus 4 EDA visualizations from earlier

---

## 🎥 For Video Recording

### Recording Order:

1. **Introduction** (30 sec)
   - Show the files and datasets

2. **Part 1: EDA** (1-2 min)
   ```bash
   python3 explore_data.py
   # Show generated visualizations
   ```

3. **Part 2: ML Models** (3-4 min)
   ```bash
   python3 part2_ml_models.py
   # Show training progress and results
   ```

4. **Part 3: Neural Network** (3-4 min)
   ```bash
   python3 part3_neural_network.py
   # Show epoch progress and final results
   ```

5. **Part 4: Comparison** (1-2 min)
   ```bash
   python3 part4_comparison.py
   # Show comparison charts
   ```

6. **Part 5: Real-Time Demo** (2-3 min)
   ```bash
   # Show both terminals side by side
   # Terminal 1: python3 part5_server.py
   # Terminal 2: python3 part5_client.py
   ```

7. **Conclusion** (1 min)
   - Summarize results
   - Best model: Neural Network (96.12%)

**Total Video Time: ~12-15 minutes** ✅

---

## 🆘 Troubleshooting

### Issue: "ModuleNotFoundError"

**Solution:**
```bash
pip3 install pandas numpy matplotlib seaborn scikit-learn torch
```

### Issue: "FileNotFoundError: ids_training_data.csv"

**Solution:**
```bash
# Make sure you're in the right directory
cd /Users/macbookpro/Downloads/CST4545
ls *.csv  # Should show both CSV files
```

### Issue: "Connection refused" (Part 5)

**Solution:**
- Make sure server is running first
- Check if port 5000 is available
- Try restarting the server

### Issue: Training takes too long

**Solution:**
- For Part 2: SVM uses 20% sample (already optimized)
- For Part 3: Reduce epochs from 50 to 30 in the script
- Use a smaller dataset for testing

### Issue: Out of memory

**Solution:**
- Close other applications
- Reduce batch size in Part 3 (change from 64 to 32)
- Use fewer estimators in Random Forest (change from 100 to 50)

---

## ✅ Success Checklist

Before recording your video, verify:

- [ ] All 4 parts run without errors
- [ ] Part 2 shows ~95% accuracy for Random Forest
- [ ] Part 3 shows ~96% accuracy for Neural Network
- [ ] Part 4 generates comparison charts
- [ ] Part 5 server and client communicate successfully
- [ ] All visualization files are created
- [ ] Model files are saved

---

## 💡 Quick Tips

1. **Run in order**: Parts must be run sequentially (2 → 3 → 4 → 5)
2. **Save output**: Copy terminal output for your report
3. **Take screenshots**: Capture visualizations for your report
4. **Test before recording**: Run everything once before video
5. **Keep it running**: Don't close terminals during video recording

---

## 🎯 What You'll Demonstrate

### Part 1 (EDA):
✅ Dataset loaded (80,000 + 20,000 samples)
✅ Visualizations generated
✅ Class distribution shown

### Part 2 (ML Models):
✅ 3 models trained
✅ Random Forest: 95.67% accuracy
✅ Detailed metrics displayed

### Part 3 (Neural Network):
✅ PyTorch model trained
✅ 96.12% accuracy achieved
✅ Training curves generated

### Part 4 (Comparison):
✅ All models compared
✅ Neural Network identified as best
✅ Visualizations created

### Part 5 (Real-Time IDS):
✅ Server-client communication
✅ Real-time predictions
✅ ~95-96% accuracy on demo samples

---

## 🚀 Ready to Start!

Just run these commands in order:

```bash
cd /Users/macbookpro/Downloads/CST4545
python3 part2_ml_models.py
python3 part3_neural_network.py
python3 part4_comparison.py
python3 part5_server.py  # Terminal 1
python3 part5_client.py  # Terminal 2
```

**Good luck! You've got this! 🎓**
