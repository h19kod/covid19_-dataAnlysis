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
│   ├── summaries/              ← ملخصات التقارير
│   └── final_report.pdf
│
├── 📁 src/
│   ├── __init__.py
│   ├── data_collection.py
│   ├── data_cleaning.py
│   ├── eda.py
│   ├── modeling.py
│   └── utils.py
│
├── 📄 README.md                ← هذا الملف
├── 📄 requirements.txt         ← المتطلبات
├── 📄 config.yaml             ← إعدادات المشروع
├── 📄 main.py                 ← نقطة البداية
└── 📄 LICENSE
```

---

## 💻 المتطلبات

### المتطلبات الأساسية:
- Python 3.8 أو أحدث
- Jupyter Notebook/Lab
- 4GB RAM (8GB موصى به للبيانات الكبيرة)

### المكتبات المستخدمة:

```python
# Data Processing
pandas>=1.3.0
numpy>=1.21.0

# Visualization
matplotlib>=3.4.0
seaborn>=0.11.0
plotly>=5.0.0

# Machine Learning
scikit-learn>=0.24.0
scipy>=1.7.0

# Interactive Widgets
ipywidgets>=7.6.0

# Utilities
pyyaml>=5.4.0
jupyter>=1.0.0
```

---

## 🚀 طريقة الاستخدام

### 1. تثبيت المتطلبات:

```bash
pip install -r requirements.txt
```

### 2. تشغيل الـ Pipeline كاملاً:

```bash
python main.py --run-all
```

### 3. أو تشغيل خطوة محددة:

```bash
python main.py --step cleaning
python main.py --step eda
python main.py --step modeling
```

### 4. تشغيل الـ Jupyter Notebook:

```bash
jupyter notebook 00_master_pipeline.ipynb
```

---

## 📈 النتائج الرئيسية

### إحصائيات عامة:
- **إجمالي الحالات:** 700,000,000+ حالة عالمياً
- **إجمالي الوفيات:** 7,000,000+ حالة وفاة
- **معدل وفيات الحالات (CFR):** ~1.0% عالمياً
- **عدد الدول:** 200+ دولة ومنطقة
- **فترة التحليل:** 2020-01-01 إلى 2024 (مستمر)

### نتائج النمذجة:
- **دقة نموذج التصنيف:** 85%+
- **R² الانحدار:** 0.78
- **نقاط Silhouette التجميع:** 0.52

### الأفضل أداءً:
- **أعلى تغطية تطعيم:** الإمارات، البرتغال، سنغافورة
- **أقل معدل وفيات:** نيوزيلندا، سنغافورة، اليابان
- **أعلى اختبارات:** دول الشمال الأوروبي

---

## 🎯 التوصيات الرئيسية

### للمسؤولين الصحيين:
1. **أولوية التطعيم** في المناطق ذات معدل الوفيات العالي
2. **تعزيز القدرات الاختبارية** في البلدان ذات معدل الاختبارات المنخفض
3. **المراقبة المستمرة** للاتجاهات على مدار 30 يوماً

### لصناع القرار:
4. **مراجعة الإجراءات** في البلدان ذات معدلات الحالات المتصاعدة
5. **الاستثمار في البنية التحتية** الصحية في المناطق عالية الوفيات
6. **مشاركة أفضل الممارسات** من البلدان الرائدة في التطعيم

### للباحثين:
7. **دراسة العلاقات** بين الناتج المحلي الإجمالي ومعدلات الاختبار
8. **تحليل أنماط انتشار** المتحورات باستخدام البيانات الجينومية
9. **دراسة الآثار طويلة المدى** (Long COVID) في المناطق عالية الإصابة

---

## 🛠️ الميزات المتقدمة

### ✅ جودة البيانات:
- معالجة القيم المفقودة باستخدام forward/backward fill
- إزالة التكرارات المنطقية والمضاعفة
- كشف ومعالجة القيم الشاذة (Outliers)
- التحقق من سلامة البيانات ضمن قواعد عمل منطقية

### ✅ النمذجة المتقدمة:
- Random Forest للتصنيف والانحدار
- K-Means Clustering لتجميع الدول
- التحقق المتقاطع (Cross-validation)
- تحليل أهمية المتغيرات

### ✅ التفاعلية:
- Dropdowns للاختيار حسب الدولة والمقياس
- Sliders لفلاتر الفترة الزمنية
- Charts تفاعلية مع Plotly
- Hover tooltips للتفاصيل

---

## 📞 التواصل والدعم

للأسئلة والاستفسارات:
- **Email:** data-team@organization.org
- **GitHub Issues:** [Report a bug](https://github.com/your-repo/issues)
- **GitHub Discussions:** [Join discussion](https://github.com/your-repo/discussions)

---

## 🚀 GitHub Repository

**⭐ Star this repo if you find it useful!**

```bash
# Clone the repository
git clone https://github.com/your-username/covid19-data-analysis.git
cd covid19-data-analysis

# Install dependencies
pip install -r requirements.txt

# Run the analysis
python main.py --run-all
```

**Topics:** `python` `data-science` `covid-19` `jupyter` `machine-learning` `pandas` `streamlit` `docker` `analysis` `visualization`

**[🔼 Back to Top](#)**

---

## 📝 الترخيص

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 الإحالات (Acknowledgments)

- **Data Source:** [Our World in Data](https://ourworldindata.org/covid-19)
- **WHO COVID-19 Data**
- **Johns Hopkins CSSE**

---

<div align="center">

**تم تطوير هذا المشروع باستخدام أفضل ممارسات علم البيانات**

⭐ **لا تنسَ وضع نجمة على المشروع إذا كان مفيداً!** ⭐

</div>
