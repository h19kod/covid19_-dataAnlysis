#!/usr/bin/env python3
"""
COVID-19 Master Pipeline - Python Script Version
This script runs the complete COVID-19 analysis pipeline

Usage:
    python 00_master_pipeline.py
"""

import sys
import subprocess
from pathlib import Path


def run_notebook(notebook_name):
    """Execute a Jupyter notebook"""
    print(f"\n{'='*70}")
    print(f"Running: {notebook_name}")
    print('='*70)
    
    try:
        cmd = [
            'jupyter', 'nbconvert',
            '--to', 'notebook',
            '--execute',
            '--inplace',
            notebook_name
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        print(f"✓ {notebook_name} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Error running {notebook_name}: {e}")
        return False
    except FileNotFoundError:
        print("Jupyter not found. Install with: pip install jupyter")
        return False


def main():
    """Run complete pipeline"""
    print("""
    ╔══════════════════════════════════════════════════════════════════════╗
    ║           COVID-19 MASTER ANALYSIS PIPELINE                          ║
    ║           أنابيب التحليل الرئيسية لـ COVID-19                        ║
    ╚══════════════════════════════════════════════════════════════════════╝
    """)
    
    # List of notebooks to run
    notebooks = [
        'covid_data_collection.ipynb',
        'covid_data_cleaning.ipynb',
        'covid_eda.ipynb',
        'covid_modeling.ipynb',
        'covid_dashboard.ipynb'
    ]
    
    results = {}
    
    for notebook in notebooks:
        if Path(notebook).exists():
            results[notebook] = run_notebook(notebook)
        else:
            print(f"⚠ {notebook} not found, skipping...")
            results[notebook] = False
    
    # Summary
    print("\n" + "="*70)
    print("PIPELINE EXECUTION SUMMARY")
    print("="*70)
    
    passed = sum(results.values())
    total = len([r for r in results.values() if r is not None])
    
    for notebook, success in results.items():
        status = "✓ PASS" if success else "✗ FAIL"
        print(f"{status}: {notebook}")
    
    print(f"\nTotal: {passed}/{total} notebooks completed successfully")
    
    if passed == total:
        print("\n🎉 All pipelines completed successfully!")
    else:
        print("\n⚠ Some pipelines failed. Check logs for details.")
    
    return passed == total


if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)
