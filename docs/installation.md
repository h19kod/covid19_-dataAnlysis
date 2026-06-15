# Installation Guide | دليل التثبيت

## Prerequisites | المتطلبات الأساسية

- Python 3.8 or higher
- pip (Python package installer)
- Git (optional, for cloning)

## Option 1: Local Installation | التثبيت المحلي

### Step 1: Clone or Download | الخطوة 1: استنساخ أو تحميل

```bash
# Clone from GitHub
git clone https://github.com/your-username/covid19-analysis.git
cd covid19-analysis

# Or download and extract the ZIP file
```

### Step 2: Create Virtual Environment | الخطوة 2: إنشاء بيئة افتراضية

```bash
# Using venv
python -m venv venv

# Activate on Windows
venv\Scripts\activate

# Activate on macOS/Linux
source venv/bin/activate
```

### Step 3: Install Dependencies | الخطوة 3: تثبيت المتطلبات

```bash
pip install -r requirements.txt
```

### Step 4: Verify Installation | الخطوة 4: التحقق من التثبيت

```bash
python -c "import src; print('Installation successful')"
```

## Option 2: Docker Installation | التثبيت باستخدام Docker

### Using Docker Compose | استخدام Docker Compose

```bash
# Start Jupyter Lab
docker-compose up jupyter

# Or start all services
docker-compose up
```

Access Jupyter at: http://localhost:8888

### Using Docker Directly | استخدام Docker مباشرة

```bash
# Build image
docker build -t covid-analysis .

# Run container
docker run -p 8888:8888 covid-analysis
```

## Option 3: Quick Start Script | سكريبت البدء السريع

For Windows users | للمستخدمين على Windows:

```bash
quick_start.bat
```

## Verification | التحقق

Run tests to verify installation:

```bash
pytest tests/
```

## Troubleshooting | حل المشاكل

### Issue: Module not found

**Solution:**
```bash
pip install -r requirements.txt
```

### Issue: Permission denied

**Solution:**
Run as administrator or use:
```bash
python main.py --run-all
```

### Issue: Jupyter not found

**Solution:**
```bash
pip install jupyter
```

## Next Steps | الخطوات التالية

See [Usage Guide](usage.md) for how to run the analysis pipeline.
