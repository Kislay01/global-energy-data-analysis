# 🚀 Quick Start Guide

This guide will help you get the project running in under 5 minutes!

## Prerequisites Checklist
- [ ] Python 3.8+ installed
- [ ] pip installed
- [ ] Dataset downloaded

---

## Step-by-Step Instructions

### 1️⃣ Download the Dataset

**Option A: Manual Download**
1. Visit: https://github.com/owid/energy-data
2. Click on `owid-energy-data.csv`
3. Click "Download" or "Raw" then save the file
4. Move the file to the `data/` folder in this project

**Option B: Direct Download (PowerShell)**
```powershell
# Make sure you're in the project directory
Invoke-WebRequest -Uri "https://raw.githubusercontent.com/owid/energy-data/master/owid-energy-data.csv" -OutFile "data/owid-energy-data.csv"
```

---

### 2️⃣ Set Up Python Environment

```powershell
# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

---

### 3️⃣ Run the Project

**Option A: Run Everything in Jupyter Notebook (Recommended)**
```powershell
# Start Jupyter Notebook
jupyter notebook analysis.ipynb

# Then: Run → Run All Cells
```

**Option B: Run Scripts Individually**
```powershell
# Step 1: Clean the data
python scripts/data_cleaning.py

# Step 2: Load data into database
python scripts/load_to_sql.py

# Step 3: Run analysis notebook
jupyter notebook analysis.ipynb
```

---

## Expected Results

After running successfully, you should see:

### ✅ Files Created
- `data/owid-energy-data-cleaned.csv` - Cleaned data
- `database/energy.db` - SQLite database
- `visuals/01_top_renewable_countries.png` - Visualization 1
- `visuals/02_global_energy_trend.png` - Visualization 2
- `visuals/03_co2_vs_renewable_correlation.png` - Visualization 3

### ✅ Console Output
- "✓ Data loaded successfully!"
- "✓ Data cleaned successfully!"
- "✓ Data successfully inserted into database!"
- "✓ All visualizations saved successfully!"

---

## Troubleshooting

### Problem: "pandas not found" or similar import errors
**Solution:** Make sure you activated the virtual environment and installed requirements
```powershell
.\venv\Scripts\activate
pip install -r requirements.txt
```

### Problem: "File not found: data/owid-energy-data.csv"
**Solution:** Download the dataset and place it in the `data/` folder

### Problem: Jupyter Notebook won't start
**Solution:** Install Jupyter explicitly
```powershell
pip install jupyter notebook
```

### Problem: Visualizations not showing in Jupyter
**Solution:** Restart the Jupyter kernel
- Kernel → Restart & Run All

---

## Next Steps

Once everything is running:
1. ✅ Explore the Jupyter notebook cells
2. ✅ Modify SQL queries to answer your own questions
3. ✅ Customize visualizations
4. ✅ Add your own analysis
5. ✅ Push to GitHub and share on LinkedIn!

---

## Need Help?

- Check the main [README.md](README.md) for detailed documentation
- Review the code comments in each script
- Open an issue on GitHub

---

**Happy Analyzing! 🎉**
