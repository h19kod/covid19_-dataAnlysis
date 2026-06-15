@echo off
chcp 65001 >nul
title Push to GitHub
color 0A

echo.
echo ╔════════════════════════════════════════════════════════════════════╗
echo ║         Push COVID-19 Project to GitHub                            ║
echo ║         رفع مشروع COVID-19 على GitHub                               ║
echo ╚════════════════════════════════════════════════════════════════════╝
echo.

REM Check if git is installed
git --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Git is not installed!
    echo Please install Git from: https://git-scm.com/download/win
    pause
    exit /b 1
)

echo [1/6] Initializing Git repository...
git init
echo.

echo [2/6] Adding all files...
git add .
echo.

echo [3/6] Creating initial commit...
git commit -m "🎉 Initial commit: Complete COVID-19 Data Analysis Project

- 31 analysis steps across 5 pipelines
- 5 Jupyter notebooks with full analysis
- Python package with src modules
- Comprehensive test suite with pytest
- Docker support with docker-compose
- Streamlit interactive dashboard
- CI/CD pipeline with GitHub Actions
- Bilingual documentation (Arabic/English)
- Data validation and quality checks"
echo.

echo [4/6] Checking GitHub remote...
git remote -v >nul 2>&1
if errorlevel 1 (
    echo.
    echo ⚠ No remote repository configured!
    echo.
    echo Please follow these steps:
    echo 1. Go to https://github.com/new
    echo 2. Create a new repository (e.g., 'covid19-data-analysis')
    echo 3. Copy the repository URL
    echo 4. Run: git remote add origin YOUR_REPO_URL
    echo.
    set /p repo_url="Enter your GitHub repo URL: "
    git remote add origin %repo_url%
)
echo.

echo [5/6] Setting main branch...
git branch -M main
echo.

echo [6/6] Pushing to GitHub...
git push -u origin main
if errorlevel 1 (
    echo.
    echo [ERROR] Push failed!
    echo Possible reasons:
    echo - Repository doesn't exist on GitHub
    echo - Wrong URL
    echo - Authentication required
    echo.
    echo Try manually running: git push -u origin main
    pause
    exit /b 1
)

echo.
echo ════════════════════════════════════════════════════════════════════
echo ✅ SUCCESS! Project pushed to GitHub successfully!
echo ✅ تم رفع المشروع على GitHub بنجاح!
echo ════════════════════════════════════════════════════════════════════
echo.
echo Visit your repository at:
echo https://github.com/[YOUR_USERNAME]/[REPO_NAME]
echo.
pause
