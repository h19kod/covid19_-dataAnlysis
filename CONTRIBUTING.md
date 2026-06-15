# Contributing to COVID-19 Data Analysis Project

شكراً لاهتمامك بالمساهمة في هذا المشروع!

## كيف تساهم؟

### 1. الإبلاغ عن مشاكل (Reporting Issues)
- استخدم قسم Issues في GitHub
- صف المشكلة بوضوح
- أرفق خطوات إعادة إنتاج المشكلة

### 2. اقتراح تحسينات (Suggesting Enhancements)
- افتح Issue جديد
- وصف الميزة المقترحة
- شرح الفائدة المتوقعة

### 3. إرسال تعديلات (Pull Requests)

#### الخطوات:
1. **Fork** المشروع
2. **Clone** إلى جهازك:
   ```bash
   git clone https://github.com/your-username/covid19-analysis.git
   ```
3. **Create branch**:
   ```bash
   git checkout -b feature/your-feature-name
   ```
4. **Make changes** واختبرها
5. **Commit** التغييرات:
   ```bash
   git commit -m "Add: your feature description"
   ```
6. **Push** إلى GitHub:
   ```bash
   git push origin feature/your-feature-name
   ```
7. **Create Pull Request**

## معايير الكود

### Python Style Guide
- اتبع [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- استخدم docstrings للدوال
- أضف تعليقات بالعربية أو الإنجليزية

### مثال:
```python
def calculate_cfr(total_deaths, total_cases):
    """
    Calculate Case Fatality Rate
    
    Args:
        total_deaths: عدد الوفيات
        total_cases: عدد الحالات
    
    Returns:
        float: معدل الوفيات كنسبة مئوية
    """
    if total_cases == 0:
        return 0
    return (total_deaths / total_cases) * 100
```

## اختبارات الكود

### تشغيل الاختبارات
```bash
# تشغيل جميع الاختبارات
python -m pytest tests/

# تشغيل اختبار محدد
python -m pytest tests/test_data_collection.py

# مع تغطية الكود
pytest --cov=src tests/
```

### إضافة اختبارات جديدة
- أضف ملف في مجلد `tests/`
- استخدم naming convention: `test_*.py`
- اتبع هيكل unittest أو pytest

## هيكل Commit Messages

### الصيغة:
```
<type>: <description>

[optional body]

[optional footer]
```

### الأنواع:
- `feat:` ميزة جديدة
- `fix:` إصلاح خطأ
- `docs:` تعديلات على التوثيق
- `test:` اختبارات جديدة
- `refactor:` تحسين الكود بدون تغيير الوظائف
- `style:` تنسيق الكود (مسافات، إلخ)

### أمثلة:
```
feat: Add time series forecasting notebook

Add ARIMA model for predicting COVID cases
for the next 30 days.
```

```
fix: Handle missing values in vaccination data

Replace NaN values with 0 for countries with
no vaccination data available.
```

## المراجعة (Code Review)

### قائمة التحقق:
- [ ] الكود يعمل بدون أخطاء
- [ ] تمت إضافة اختبارات
- [ ] الاختبارات تمر بنجاح
- [ ] تم تحديث التوثيق
- [ ] Commit message واضح

## التواصل

- **Email:** data-team@organization.org
- **Issues:** [GitHub Issues](https://github.com/your-repo/issues)
- **Discussions:** [GitHub Discussions](https://github.com/your-repo/discussions)

---

## شكر خاص

كل مساهمة - صغيرة كانت أم كبيرة - تُحسب!

⭐ لا تنسَ وضع نجمة على المشروع إذا كان مفيداً
