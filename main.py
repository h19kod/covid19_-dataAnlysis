#!/usr/bin/env python3
"""
COVID-19 Data Analysis - Main Execution Script
نقطة البداية الرئيسية لتشغيل مشروع تحليل بيانات COVID-19

Usage:
    python main.py --help
    python main.py --run-all
    python main.py --step collection
    python main.py --step cleaning
    python main.py --step eda
    python main.py --step modeling
    python main.py --step dashboard
"""

import argparse
import sys
import os
import yaml
import logging
from pathlib import Path
from datetime import datetime
import subprocess

# Setup logging
def setup_logging(config_path='config.yaml'):
    """Initialize logging configuration"""
    log_format = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    logging.basicConfig(
        level=logging.INFO,
        format=log_format,
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler('logs/covid_analysis.log', mode='a')
        ]
    )
    return logging.getLogger(__name__)

# Load configuration
def load_config(config_path='config.yaml'):
    """Load project configuration from YAML file"""
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            config = yaml.safe_load(f)
        return config
    except Exception as e:
        print(f"Error loading config: {e}")
        return None

# Create necessary directories
def setup_directories(config):
    """Create project directory structure"""
    paths = config.get('paths', {})
    for path_name, path in paths.items():
        Path(path).mkdir(parents=True, exist_ok=True)
        logger.info(f"Directory ensured: {path}")

# Run Jupyter notebook
def run_notebook(notebook_path):
    """Execute a Jupyter notebook"""
    logger.info(f"Running notebook: {notebook_path}")
    try:
        cmd = [
            'jupyter', 'nbconvert',
            '--to', 'notebook',
            '--execute',
            '--inplace',
            notebook_path
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        logger.info(f"Successfully executed: {notebook_path}")
        return True
    except subprocess.CalledProcessError as e:
        logger.error(f"Error executing {notebook_path}: {e}")
        logger.error(e.stderr)
        return False
    except FileNotFoundError:
        logger.error("Jupyter not found. Please install jupyter: pip install jupyter")
        return False

# Pipeline steps
class COVIDAnalysisPipeline:
    """Main pipeline orchestrator for COVID-19 data analysis"""
    
    def __init__(self, config):
        self.config = config
        self.notebooks = {
            'collection': 'covid_data_collection.ipynb',
            'cleaning': 'covid_data_cleaning.ipynb',
            'eda': 'covid_eda.ipynb',
            'modeling': 'covid_modeling.ipynb',
            'dashboard': 'covid_dashboard.ipynb',
            'master': 'covid_master_pipeline.ipynb'
        }
    
    def run_step(self, step_name):
        """Run a specific pipeline step"""
        if step_name not in self.notebooks:
            logger.error(f"Unknown step: {step_name}")
            logger.info(f"Available steps: {', '.join(self.notebooks.keys())}")
            return False
        
        notebook = self.notebooks[step_name]
        if not os.path.exists(notebook):
            logger.error(f"Notebook not found: {notebook}")
            return False
        
        logger.info(f"="*60)
        logger.info(f"Starting step: {step_name.upper()}")
        logger.info(f"="*60)
        
        success = run_notebook(notebook)
        
        if success:
            logger.info(f"✓ Step '{step_name}' completed successfully")
        else:
            logger.error(f"✗ Step '{step_name}' failed")
        
        return success
    
    def run_all(self):
        """Run complete pipeline"""
        logger.info("Running complete COVID-19 analysis pipeline")
        
        steps = ['collection', 'cleaning', 'eda', 'modeling', 'dashboard']
        results = {}
        
        for step in steps:
            results[step] = self.run_step(step)
            if not results[step]:
                logger.warning(f"Step '{step}' failed, continuing...")
        
        # Summary
        logger.info("\n" + "="*60)
        logger.info("PIPELINE EXECUTION SUMMARY")
        logger.info("="*60)
        
        for step, success in results.items():
            status = "✓ PASS" if success else "✗ FAIL"
            logger.info(f"{status}: {step}")
        
        all_passed = all(results.values())
        if all_passed:
            logger.info("\n✓ All steps completed successfully!")
        else:
            logger.warning("\n⚠ Some steps failed. Check logs for details.")
        
        return all_passed
    
    def generate_report(self):
        """Generate final summary report"""
        report_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        report = f"""
{'='*70}
COVID-19 DATA ANALYSIS - FINAL REPORT
Generated: {report_time}
{'='*70}

PROJECT SUMMARY
{'='*70}
Name: {self.config.get('project', {}).get('name', 'N/A')}
Version: {self.config.get('project', {}).get('version', 'N/A')}
Description: {self.config.get('project', {}).get('description', 'N/A')}

DATA SOURCES
{'='*70}
Primary Sources:
"""
        
        for source in self.config.get('data_sources', {}).get('primary', []):
            report += f"  - {source.get('name', 'N/A')}: {source.get('url', 'N/A')}\n"
        
        report += f"""
OUTPUT LOCATIONS
{'='*70}
"""
        
        for path_name, path in self.config.get('paths', {}).items():
            report += f"  {path_name}: {path}/\n"
        
        report += f"""
NEXT STEPS
{'='*70}
1. Review generated visualizations in reports/figures/
2. Check processed data in processed_data/
3. Open Jupyter dashboard for interactive exploration
4. Share findings with stakeholders

For support, contact: {self.config.get('project', {}).get('author', 'N/A')}
{'='*70}
"""
        
        # Save report
        report_path = 'reports/final_summary.txt'
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(report)
        
        logger.info(f"Report saved to: {report_path}")
        print(report)

def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description='COVID-19 Data Analysis Pipeline',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py --run-all              # Run complete pipeline
  python main.py --step collection      # Run data collection only
  python main.py --step cleaning        # Run data cleaning only
  python main.py --step eda             # Run EDA only
  python main.py --step modeling        # Run modeling only
  python main.py --step dashboard       # Run dashboard only
  python main.py --generate-report      # Generate summary report
        """
    )
    
    parser.add_argument(
        '--run-all',
        action='store_true',
        help='Run complete pipeline (all steps)'
    )
    
    parser.add_argument(
        '--step',
        choices=['collection', 'cleaning', 'eda', 'modeling', 'dashboard', 'master'],
        help='Run specific pipeline step'
    )
    
    parser.add_argument(
        '--generate-report',
        action='store_true',
        help='Generate final summary report'
    )
    
    parser.add_argument(
        '--config',
        default='config.yaml',
        help='Path to configuration file (default: config.yaml)'
    )
    
    args = parser.parse_args()
    
    # Load configuration
    config = load_config(args.config)
    if config is None:
        print("Failed to load configuration. Exiting.")
        sys.exit(1)
    
    # Setup logging
    global logger
    logger = setup_logging()
    
    # Setup directories
    setup_directories(config)
    
    # Initialize pipeline
    pipeline = COVIDAnalysisPipeline(config)
    
    # Execute based on arguments
    if args.run_all:
        success = pipeline.run_all()
        pipeline.generate_report()
        sys.exit(0 if success else 1)
    
    elif args.step:
        success = pipeline.run_step(args.step)
        sys.exit(0 if success else 1)
    
    elif args.generate_report:
        pipeline.generate_report()
        sys.exit(0)
    
    else:
        parser.print_help()
        sys.exit(0)

if __name__ == '__main__':
    main()
