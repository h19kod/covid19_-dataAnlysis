# COVID-19 Analysis Project - دليل المشروع

## 🚀 Quick Start - البدء السريع

### 1. Install Requirements | تثبيت المتطلبات
```bash
pip install -r requirements.txt
```

### 2. Run Complete Pipeline | تشغيل الـ Pipeline كاملاً
```bash
python main.py --run-all
```

### 3. Or Run Specific Step | أو تشغيل خطوة محددة
```bash
python main.py --step collection
python main.py --step cleaning
python main.py --step eda
python main.py --step modeling
python main.py --step dashboard
```

### 4. Or Use Python Script | أو استخدام السكريبت البايثون
```bash
python 00_master_pipeline.py
```

### 5. Or Run Notebooks Manually | أو تشغيل الـ Notebooks يدوياً
```bash
jupyter notebook covid_data_collection.ipynb
```

---

## 📁 Project Structure | هيكل المشروع

```
Data_anlysis_covid19/
├── README.md                     ← Complete documentation
├── PROJECT_GUIDE.md             ← This guide
├── requirements.txt             ← Python dependencies
├── config.yaml                  ← Project configuration
├── main.py                      ← Main execution script
├── 00_master_pipeline.py        ← Master pipeline script
│
├── 📁 src/                      ← Python modules
│   ├── __init__.py
│   ├── data_collection.py
│   ├── data_cleaning.py
│   ├── eda.py
│   ├── modeling.py
│   └── utils.py
│
├── 📁 notebooks/                ← Analysis notebooks (5 files)
│   ├── covid_data_collection.ipynb    ← Step 1 (7 steps)
│   ├── covid_data_cleaning.ipynb      ← Step 2 (6 steps)
│   ├── covid_eda.ipynb                ← Step 3 (6 steps)
│   ├── covid_modeling.ipynb           ← Step 4 (6 steps)
│   └── covid_dashboard.ipynb          ← Step 5 (6 steps)
│
├── 📁 raw_data/                 ← Raw data storage
├── 📁 processed_data/            ← Cleaned data
├── 📁 reports/                 ← Output reports
│   └── figures/               ← Generated charts
└── 📁 logs/                    ← Execution logs
```

---

## 📊 Pipeline Steps | خطوات الـ Pipeline

### Step 1: Data Collection (7 steps)
- Define requirements
- Identify sources
- Establish access
- Build extraction pipelines
- Execute collection
- Store raw data
- Verify integrity

**Notebook:** `covid_data_collection.ipynb`

---

### Step 2: Data Cleaning (6 steps)
- Handle missing values
- Remove duplicates
- Fix structural errors
- Filter outliers
- Standardize data types
- Validate integrity

**Notebook:** `covid_data_cleaning.ipynb`

---

### Step 3: EDA - Exploratory Data Analysis (6 steps)
- Profile data
- Analyze distributions
- Identify relationships
- Detect trends
- Segment data
- Formulate hypotheses

**Notebook:** `covid_eda.ipynb`

---

### Step 4: Advanced Modeling (6 steps)
- Feature engineering
- Statistical testing
- Build models (RF, K-Means)
- Evaluate performance
- Extract insights
- Validate & refine

**Notebook:** `covid_modeling.ipynb`

---

### Step 5: Dashboard & Reporting (6 steps)
- Identify target audience
- Select key visuals
- Design layout
- Add context
- Build interactivity
- Present recommendations

**Notebook:** `covid_dashboard.ipynb`

---

## 🎯 Usage Examples | أمثلة الاستخدام

### Example 1: Quick Analysis
```python
from src.data_collection import load_local_data
from src.eda import profile_data, plot_global_trend

# Load data
df = load_local_data('owid-covid-data.csv')

# Profile
profile = profile_data(df)
print(profile)

# Plot
plot_global_trend(df)
```

### Example 2: Full Pipeline via Python
```python
from src.data_collection import load_local_data
from src.data_cleaning import clean_data
from src.eda import plot_global_trend, plot_top_countries
from src.modeling import train_regression_model

# Load
df = load_local_data('owid-covid-data.csv')

# Clean
df_clean = clean_data(df)

# EDA
plot_global_trend(df_clean)
plot_top_countries(df_clean, n=10)

# Model
results = train_regression_model(df_clean)
print(f"R²: {results['r2']:.3f}")
```

---

## 📈 Key Features | الميزات الرئيسية

✅ **31 Analysis Steps** across 5 pipelines
✅ **Professional Structure** with src modules
✅ **Interactive Dashboards** with widgets
✅ **Machine Learning Models** (Random Forest, K-Means)
✅ **Comprehensive Documentation** in Arabic & English
✅ **Automated Execution** via main.py
✅ **Data Quality Checks** at every stage
✅ **Visual Reports** with matplotlib & plotly

---

## 🔧 Troubleshooting | حل المشاكل

### Issue: Jupyter not found
**Solution:**
```bash
pip install jupyter
```

### Issue: Module not found
**Solution:**
```bash
pip install -r requirements.txt
```

### Issue: Permission denied
**Solution:** Run as administrator or use:
```bash
python main.py --run-all
```

---

## 📞 Support | الدعم

For questions or issues:
- Check README.md for detailed documentation
- Review notebook outputs in `reports/` folder
- Check logs in `logs/covid_analysis.log`

---

## ✅ Project Status | حالة المشروع

🎉 **Project is Complete!**

All 5 pipelines (31 steps) are ready:
- ✅ Data Collection Pipeline
- ✅ Data Cleaning Pipeline
- ✅ EDA Pipeline
- ✅ Modeling Pipeline
- ✅ Dashboard Pipeline

**Ready to use!** | **جاهز للاستخدام!**
