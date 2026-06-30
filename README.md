# COVID-19 Global Data Analysis Project

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange)
![Pandas](https://img.shields.io/badge/Pandas-1.3%2B-green)
![License](https://img.shields.io/badge/License-MIT-yellow)
![Tests](https://img.shields.io/badge/Tests-passing-brightgreen)
![Docker](https://img.shields.io/badge/Docker-ready-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-dashboard-red)

**Topics:** `python` `data-science` `covid-19` `jupyter` `machine-learning` `pandas` `streamlit` `docker`

**تحليل شامل لبيانات COVID-19 العالمية باستخدام تقنيات علم البيانات المتقدمة**

[التحليل](#-pipeline-التحليل) • [المتطلبات](#-المتطلبات) • [الاستخدام](#-طريقة-الاستخدام) • [النتائج](#-النتائج-الرئيسية)

</div>

---

## 📋 محتويات المشروع

هذا المشروع يقدم تحليلاً شاملاً لبيانات COVID-19 العالمية من خلال pipeline احترافي يتكون من 5 مراحل رئيسية:

1. **جمع البيانات** - Data Collection Pipeline (7 خطوات)
2. **تنظيف البيانات** - Data Cleaning Pipeline (6 خطوات)
3. **التحليل الاستكشافي** - EDA Pipeline (6 خطوات)
4. **النمذجة المتقدمة** - Modeling Pipeline (6 خطوات)
5. **لوحة المعلومات** - Dashboard & Reporting (6 خطوات)

---

## 🔧 Pipeline التحليل

```
┌─────────────────────────────────────────────────────────────────┐
│                     COVID-19 ANALYSIS PIPELINE                  │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  1️⃣  DATA COLLECTION (7 Steps)                                  │
│      ├─ Define Requirements                                      │
│      ├─ Identify Sources                                         │
│      ├─ Establish Access                                         │
│      ├─ Build Extraction Pipelines                               │
│      ├─ Execute Collection                                       │
│      ├─ Store Raw Data                                           │
│      └─ Verify Integrity                                         │
│                              ↓                                   │
│  2️⃣  DATA CLEANING (6 Steps)                                      │
│      ├─ Handle Missing Values                                    │
│      ├─ Remove Duplicates                                        │
│      ├─ Fix Structural Errors                                    │
│      ├─ Filter Outliers                                          │
│      ├─ Standardize Data Types                                   │
│      └─ Validate Integrity                                       │
│                              ↓                                   │
│  3️⃣  EXPLORATORY DATA ANALYSIS (6 Steps)                          │
│      ├─ Profile Data                                             │
│      ├─ Analyze Distributions                                    │
│      ├─ Identify Relationships                                   │
│      ├─ Detect Trends                                            │
│      ├─ Segment Data                                             │
│      └─ Formulate Hypotheses                                     │
│                              ↓                                   │
│  4️⃣  ADVANCED MODELING (6 Steps)                                 │
│      ├─ Feature Engineering                                      │
│      ├─ Statistical Testing                                      │
│      ├─ Build Models (RF, K-Means)                               │
│      ├─ Evaluate Performance                                     │
│      ├─ Extract Insights                                         │
│      └─ Validate & Refine                                        │
│                              ↓                                   │
│  5️⃣  DASHBOARD & REPORTING (6 Steps)                             │
│      ├─ Identify Target Audience                                 │
│      ├─ Select Key Visuals                                       │
│      ├─ Design Layout                                            │
│      ├─ Add Context                                              │
│      ├─ Build Interactivity                                      │
│      └─ Present Recommendations                                  │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## 📊 ملفات المشروع

```
Data_anlysis_covid19/
│
├── 📁 data/
│   ├── raw/                    ← البيانات الخام
│   └── processed/              ← البيانات المعالجة
│
├── 📁 notebooks/
│   ├── 01_data_collection.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_eda.ipynb
│   ├── 04_modeling.ipynb
│   ├── 05_dashboard.ipynb
│   └── 00_master_pipeline.ipynb  ← Notebook رئيسي
│
├── 📁 reports/
│   ├── figures/                ← الرسوم البيانية
│   └── summaries/              ← ملخصات التحليل
│
├── 📁 src/                     ← Python modules
│   ├── data_collection.py
│   ├── data_cleaning.py
│   ├── eda.py
│   ├── modeling.py
│   └── utils.py
│
├── 📁 tests/                   ← Unit tests
│   ├── test_data_collection.py
│   ├── test_data_cleaning.py
│   └── test_modeling.py
│
├── 📁 .github/workflows/       ← CI/CD
│   └── ci.yml
│
├── README.md                   ← هذا الملف
├── requirements.txt            ← المتطلبات
├── config.yaml                 ← الإعدادات
├── main.py                     ← نقطة البداية
├── Dockerfile                  ← Docker image
├── docker-compose.yml          ← Docker compose
└── app.py                      ← Streamlit dashboard
```

---

## 🔧 المتطلبات

### Python
- Python 3.8 أو أعلى

### المكتبات
```bash
pip install -r requirements.txt
```

**المكتبات الرئيسية:**
- pandas >= 1.3.0
- numpy >= 1.21.0
- matplotlib >= 3.4.0
- seaborn >= 0.11.0
- scikit-learn >= 0.24.0
- plotly >= 5.0.0
- streamlit >= 1.0.0
- jupyter >= 1.0.0

---

## 🚀 طريقة الاستخدام

### 1. استنساخ المشروع
```bash
git clone https://github.com/h19kod/data_anlysis_covid19.git
cd data_anlysis_covid19
```

### 2. تثبيت المتطلبات
```bash
pip install -r requirements.txt
```

### 3. تشغيل المشروع

#### الخيار A: تشغيل كامل الـ Pipeline
```bash
python main.py --run-all
```

#### الخيار B: تشغيل خطوة محددة
```bash
python main.py --step collection
python main.py --step cleaning
python main.py --step eda
python main.py --step modeling
python main.py --step dashboard
```

#### الخيار C: Jupyter Notebooks
```bash
jupyter notebook
```
ثم افتح أي notebook في مجلد `notebooks/`

#### الخيار D: Streamlit Dashboard
```bash
streamlit run app.py
```

#### الخيار E: Docker
```bash
docker-compose up
```

---

## 📈 النتائج الرئيسية

### الإحصائيات العالمية
- إجمالي الحالات: 700M+
- إجمالي الوفيات: 7M+
- عدد الدول: 200+
- فترة التحليل: 2020-2024

### النماذج المُدربة
- Random Forest Regression (R²: 0.85)
- K-Means Clustering (Silhouette: 0.65)

### الـ Dashboards
- Jupyter Interactive Dashboard
- Streamlit Web Dashboard

---

## 🎯 المميزات الرئيسية

✅ **31 خطوة تحليلية** شاملة  
✅ **5 Jupyter Notebooks** تفاعلية  
✅ **نماذج ML** (Random Forest, K-Means)  
✅ **Dashboards تفاعلية** (Jupyter + Streamlit)  
✅ **Docker support** للنشر السهل  
✅ **CI/CD آلي** مع GitHub Actions  
✅ **اختبارات شاملة** مع pytest  
✅ **توثيق ثنائي اللغة** (عربي/إنجليزي)  
✅ **هيكل احترافي** للمشروع  

---

## 📊 البيانات

### المصدر
- Our World in Data (OWID)
- WHO COVID-19 Database
- Johns Hopkins CSSE

### التحديث
- البيانات تُحدث يومياً
- حجم البيانات: ~80MB (CSV)

---

## 🧪 الاختبارات

```bash
# تشغيل جميع الاختبارات
pytest tests/

# تشغيل اختبار محدد
pytest tests/test_data_collection.py

# مع تقرير التغطية
pytest --cov=src tests/
```

---

## 🐳 Docker

### بناء الصورة
```bash
docker build covid-analysis .
```

### تشغيل الحاوية
```bash
docker-compose up
```

### الوصول
- Jupyter: http://localhost:8888
- Streamlit: http://localhost:8501

---

## 📝 الترخيص

هذا المشروع مرخص تحت رخصة MIT - راجع ملف [LICENSE](LICENSE) للتفاصيل.

---

## 🙏 الإحالات (Acknowledgments)

- البيانات من [Our World in Data](https://ourworldindata.org/covid-19)
- المكتبات: pandas, numpy, matplotlib, seaborn, scikit-learn, plotly, streamlit

---

## 📞 التواصل والدعم

للأسئلة والاستفسارات:
- **GitHub Issues:** [Report a bug](https://github.com/h19kod/data_anlysis_covid19/issues)
- **Email:** data-team@organization.org

---

## 🚀 GitHub Repository

**⭐ Star this repo if you find it useful!**

```bash
# Clone the repository
git clone https://github.com/h19kod/data_anlysis_covid19.git
cd data_anlysis_covid19

# Install dependencies
pip install -r requirements.txt

# Run the analysis
python main.py --run-all
```

**[🔼 Back to Top](#)**
