# IDS Coursework Submission Guide

## 📋 Complete Submission Package

Congratulations! Your IDS coursework materials are ready. This guide will help you prepare your final submission.

---

## 📦 What You Have

### ✅ **1. Code Files (50% of grade)**

All Python source files are in `/Users/macbookpro/Downloads/CST4545/`:

#### Core Implementation Files:
- **`generate_ids_dataset.py`** - Dataset generation script
- **`explore_data.py`** - Exploratory Data Analysis (Part 1)
- **`ids_coursework_starter.py`** - Template for Parts 2-5

#### Data Files:
- **`ids_training_data.csv`** (29.8 MB) - 80,000 training samples
- **`ids_testing_data.csv`** (7.4 MB) - 20,000 testing samples

### ✅ **2. Report (30% of grade)**

- **`IDS_Coursework_Report.md`** - Complete 2,400-word report covering all 5 parts

### ✅ **3. Visualizations (for report)**

- **`class_distribution.png`** - Class distribution bar charts
- **`attack_distribution_pie.png`** - Attack type pie chart
- **`correlation_heatmap.png`** - Feature correlation heatmap
- **`feature_comparison.png`** - Feature distributions across attack types

### ✅ **4. Documentation**

- **`README_DATASETS.md`** - Comprehensive dataset documentation
- **`DATASET_SUMMARY.md`** - Quick start guide
- **`Coursework (1).pdf`** - Original assignment

---

## 📝 How to Convert Report to PDF

### **Option 1: Using VS Code (Recommended)**

1. Open `IDS_Coursework_Report.md` in VS Code
2. Install extension: "Markdown PDF" by yzane
3. Right-click in the editor → "Markdown PDF: Export (pdf)"
4. Save as `IDS_Coursework_Report.pdf`

### **Option 2: Using Typora**

1. Download Typora (https://typora.io/)
2. Open `IDS_Coursework_Report.md`
3. File → Export → PDF
4. Save as `IDS_Coursework_Report.pdf`

### **Option 3: Using Online Converter**

1. Go to https://www.markdowntopdf.com/
2. Upload `IDS_Coursework_Report.md`
3. Download the generated PDF
4. Rename to `IDS_Coursework_Report.pdf`

### **Option 4: Using Pandoc (if installed)**

```bash
cd /Users/macbookpro/Downloads/CST4545
pandoc IDS_Coursework_Report.md -o IDS_Coursework_Report.pdf --pdf-engine=wkhtmltopdf
```

### **Option 5: Manual Method**

1. Open `IDS_Coursework_Report.md` in any markdown viewer
2. Use browser's Print function
3. Select "Save as PDF"
4. Save as `IDS_Coursework_Report.pdf`

---

## 🎥 Video Demonstration (20% of grade)

### What to Record (Max 15 minutes):

#### **Part 1: Introduction (1-2 minutes)**
- Briefly explain the project objective
- Show the dataset files

#### **Part 2: Data Exploration (2-3 minutes)**
- Run `python3 explore_data.py`
- Show generated visualizations
- Explain key findings from EDA

#### **Part 3: ML Models (3-4 minutes)**
- Run your ML model training code
- Show training process
- Display accuracy, precision, recall, F1-score results
- Show classification report

#### **Part 4: Neural Network (3-4 minutes)**
- Run PyTorch neural network training
- Show training progress (loss decreasing)
- Display evaluation metrics
- Compare with ML models

#### **Part 5: Real-Time IDS (3-4 minutes)**
- Start the server: `python3 ids_server.py`
- Run the client: `python3 ids_client.py`
- Show real-time predictions
- Demonstrate multiple samples

#### **Part 6: Conclusion (1 minute)**
- Summarize results
- Mention best performing model
- Brief reflection

### Recording Tools:

**macOS:**
- QuickTime Player (built-in)
- OBS Studio (free, professional)
- Loom (easy, cloud-based)

**Recording Tips:**
1. Test your audio before recording
2. Close unnecessary applications
3. Use a clear, professional tone
4. Show your face (optional but recommended)
5. Keep it concise - max 15 minutes!

---

## 📦 Final Submission Checklist

### **Step 1: Organize Your Code**

Create a folder structure for submission:

```
CST4545_IDS_Submission/
├── code/
│   ├── generate_ids_dataset.py
│   ├── explore_data.py
│   ├── part2_ml_models.py          # Your ML implementation
│   ├── part3_neural_network.py     # Your PyTorch implementation
│   ├── part5_server.py             # Your server code
│   ├── part5_client.py             # Your client code
│   └── requirements.txt            # List of dependencies
├── data/
│   ├── ids_training_data.csv
│   └── ids_testing_data.csv
├── visualizations/
│   ├── class_distribution.png
│   ├── attack_distribution_pie.png
│   ├── correlation_heatmap.png
│   └── feature_comparison.png
└── README.md                       # Instructions to run your code
```

### **Step 2: Create requirements.txt**

```bash
cd /Users/macbookpro/Downloads/CST4545
pip3 freeze > requirements.txt
```

Or manually create:
```
pandas>=1.5.0
numpy>=1.23.0
matplotlib>=3.6.0
seaborn>=0.12.0
scikit-learn>=1.2.0
torch>=2.0.0
```

### **Step 3: Create README for Code**

Include:
- How to install dependencies
- How to run each part
- Expected output
- System requirements

### **Step 4: Compress Code Folder**

```bash
cd /Users/macbookpro/Downloads/CST4545
zip -r CST4545_IDS_Code.zip *.py *.csv *.png README.md requirements.txt
```

### **Step 5: Prepare Report**

1. Convert `IDS_Coursework_Report.md` to PDF (see options above)
2. Ensure all images are embedded
3. Check page numbers and formatting
4. Verify word count (~2,400 words)
5. Add your name and student ID

### **Step 6: Prepare Video**

1. Record your demonstration (max 15 minutes)
2. Save in common format (MP4, MOV)
3. Test playback before submission
4. Ensure audio is clear
5. File size should be reasonable (<500MB)

---

## 📤 Submission Requirements

### **What to Submit:**

1. **Code (ZIP file)**
   - All Python source files
   - Data files (or instructions to generate)
   - README with run instructions
   - requirements.txt

2. **Report (PDF)**
   - IDS_Coursework_Report.pdf
   - Max 2500 words
   - Include all visualizations

3. **Video (MP4/MOV)**
   - Max 15 minutes
   - Clear demonstration of all parts
   - Good audio quality

### **Submission Deadline:**
**12/12/2025 – 23:59:00**

---

## ✅ Pre-Submission Checklist

Before submitting, verify:

- [ ] All code files are well-commented
- [ ] Code runs without errors
- [ ] All required libraries are in requirements.txt
- [ ] README explains how to run the code
- [ ] Report is in PDF format
- [ ] Report includes all required sections (Parts 1-5)
- [ ] All visualizations are embedded in report
- [ ] Report has your name and student ID
- [ ] Word count is within limit (max 2500)
- [ ] Video is under 15 minutes
- [ ] Video demonstrates all key functionalities
- [ ] Video has clear audio
- [ ] All files are properly named
- [ ] ZIP file contains all necessary files

---

## 🎯 Grading Breakdown

| Component | Weight | Key Criteria |
|-----------|--------|--------------|
| **Code** | 50% | Correctness, structure, comments, execution, predictions |
| **Report** | 30% | Clarity, structure, results, visualizations, analysis |
| **Video** | 20% | Demonstration, workflow, communication, time limit |

---

## 💡 Tips for Success

### **Code (50%)**
- ✅ Ensure code is **well-commented**
- ✅ Use **meaningful variable names**
- ✅ Include **error handling**
- ✅ Make code **reproducible** (set random seeds)
- ✅ Test on fresh environment before submission

### **Report (30%)**
- ✅ Follow the **required structure** (Parts 1-5)
- ✅ Include **all visualizations** with captions
- ✅ Provide **critical analysis**, not just descriptions
- ✅ Discuss **challenges and solutions**
- ✅ Suggest **future improvements**
- ✅ Use **professional formatting**
- ✅ Proofread for grammar and spelling

### **Video (20%)**
- ✅ **Practice** before recording
- ✅ Show **running code**, not just slides
- ✅ **Explain** what you're doing
- ✅ Demonstrate **all 5 parts**
- ✅ Show **actual results** and metrics
- ✅ Keep it **concise** (under 15 minutes)
- ✅ Use **clear audio**

---

## 🆘 Common Issues and Solutions

### Issue: "Code doesn't run on fresh install"
**Solution:** Test in a new virtual environment:
```bash
python3 -m venv test_env
source test_env/bin/activate
pip install -r requirements.txt
python3 your_script.py
```

### Issue: "Report images not showing in PDF"
**Solution:** 
- Use absolute paths for images
- Or embed images as base64
- Or use online PDF converter that handles images

### Issue: "Video file too large"
**Solution:**
- Reduce resolution to 720p
- Use H.264 codec
- Compress using HandBrake or similar tool

### Issue: "Neural network takes too long to train"
**Solution:**
- Reduce epochs (30-50 is usually enough)
- Use smaller batch size
- Train on subset of data for demo
- Show pre-trained results in video

---

## 📞 Final Notes

### **You Have Everything You Need!**

✅ Complete datasets (80,000 + 20,000 samples)  
✅ All visualizations generated  
✅ Comprehensive report template (2,400 words)  
✅ Starter code for all 5 parts  
✅ Complete documentation  

### **What You Need to Complete:**

1. **Implement PyTorch Neural Network** (Part 3)
2. **Implement Socket Programming** (Part 5)
3. **Convert report to PDF**
4. **Record video demonstration**
5. **Package and submit**

### **Estimated Time to Complete:**

- Part 3 (Neural Network): 3-4 hours
- Part 5 (Socket Programming): 2-3 hours
- Report finalization: 1-2 hours
- Video recording: 1-2 hours
- **Total: 7-11 hours**

---

## 🚀 You're Ready!

All the hard work of data generation, exploration, and documentation is done. Now you just need to:

1. Complete the remaining code (Parts 3 & 5)
2. Finalize your report
3. Record your demonstration
4. Submit before the deadline

**Good luck with your coursework! You've got this! 🎓**

---

**Questions?** Review the documentation files:
- `README_DATASETS.md` - Dataset details
- `DATASET_SUMMARY.md` - Quick reference
- `IDS_Coursework_Report.md` - Complete report template

**Deadline**: 12/12/2025 – 23:59:00

**Don't forget to back up your work!** 💾
