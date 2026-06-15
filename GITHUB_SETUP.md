# GitHub Setup Guide | دليل الرفع على GitHub

## خطوات رفع المشروع على GitHub

### 1. التحقق من تثبيت Git
```bash
git --version
```

### 2. إعداد الهوية (للمرة الأولى فقط)
```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

### 3. تهيئة المستودع المحلي
```bash
cd "e:\New folder (3)\project\Data_anlysis_covid19"
git init
```

### 4. إضافة الملفات
```bash
git add .
```

### 5. عمل Commit أولي
```bash
git commit -m "🎉 Initial commit: Complete COVID-19 Data Analysis Project

- 31 analysis steps across 5 pipelines
- 5 Jupyter notebooks
- Python package with src modules
- Tests with pytest
- Docker support
- Streamlit dashboard
- CI/CD with GitHub Actions
- Bilingual documentation (AR/EN)"
```

---

## إنشاء مستودع على GitHub

### 6. اذهب إلى github.com وأنشئ repo جديد
- اسم المستودع: `covid19-data-analysis` (مثلاً)
- اجعله Public أو Private
- لا تضيف README (لأننا لدينا واحد)

### 7. ربط المستودع المحلي بالبعيد
```bash
git remote add origin https://github.com/YOUR_USERNAME/covid19-data-analysis.git
```

### 8. رفع المشروع
```bash
git branch -M main
git push -u origin main
```

---

## ✅ التحقق

بعد الرفع، افتح المتصفح واذهب إلى:
```
https://github.com/YOUR_USERNAME/covid19-data-analysis
```

يجب أن ترى جميع ملفات المشروع!

---

## 🚀 تحديثات مستقبلية

عند إجراء تغييرات:
```bash
git add .
git commit -m "Description of changes"
git push origin main
```

---

## 💡 نصائح

1. **GitHub Desktop** (أسهل للمبتدئين):
   - حمله من: https://desktop.github.com
   - واجهة رسومية بدلاً من الأوامر

2. **VS Code Git**:
   - افتح المشروع في VS Code
   - Source Control ← أيقونة الأيقونة على اليسار

3. **أضف License**:
   - في GitHub: Add file → Create new file → LICENSE
   - اختر MIT License

4. **أضف Topics**:
   - في GitHub: About ← Settings icon
   - أضف: `python`, `data-science`, `covid-19`, `jupyter`, `machine-learning`
