"""
Utility functions for COVID-19 Data Analysis Project
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import yaml
import logging
from pathlib import Path
from datetime import datetime


def load_config(config_path='config.yaml'):
    """Load configuration from YAML file"""
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)
    except Exception as e:
        print(f"Error loading config: {e}")
        return None


def setup_logging(log_file='logs/covid_analysis.log', level=logging.INFO):
    """Setup logging configuration"""
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file, encoding='utf-8'),
            logging.StreamHandler()
        ]
    )
    return logging.getLogger(__name__)


def save_figure(fig, filename, dpi=150, bbox_inches='tight'):
    """Save matplotlib figure"""
    output_dir = Path('reports/figures')
    output_dir.mkdir(parents=True, exist_ok=True)
    
    filepath = output_dir / filename
    fig.savefig(filepath, dpi=dpi, bbox_inches=bbox_inches)
    print(f"Figure saved: {filepath}")
    return filepath


def generate_report_summary(df, output_file='reports/summary.txt'):
    """Generate text summary of analysis"""
    Path(output_file).parent.mkdir(parents=True, exist_ok=True)
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("="*70 + "\n")
        f.write("COVID-19 ANALYSIS SUMMARY REPORT\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("="*70 + "\n\n")
        
        f.write("DATASET OVERVIEW:\n")
        f.write(f"- Rows: {len(df):,}\n")
        f.write(f"- Columns: {len(df.columns)}\n")
        f.write(f"- Countries: {df['location'].nunique()}\n")
        f.write(f"- Date Range: {df['date'].min()} to {df['date'].max()}\n\n")
        
        if 'total_cases' in df.columns:
            world_data = df[df['location'] == 'World']
            if len(world_data) > 0:
                latest = world_data.iloc[-1]
                f.write("GLOBAL STATISTICS:\n")
                f.write(f"- Total Cases: {latest.get('total_cases', 0):,.0f}\n")
                f.write(f"- Total Deaths: {latest.get('total_deaths', 0):,.0f}\n")
    
    print(f"Report saved: {output_file}")


def calculate_kpis(df):
    """Calculate key performance indicators"""
    kpis = {}
    
    # Global totals
    world_data = df[df['location'] == 'World']
    if len(world_data) > 0:
        latest = world_data.iloc[-1]
        kpis['total_cases'] = latest.get('total_cases', 0)
        kpis['total_deaths'] = latest.get('total_deaths', 0)
        if kpis['total_cases'] > 0:
            kpis['cfr'] = (kpis['total_deaths'] / kpis['total_cases']) * 100
    
    # Top countries
    latest_data = df.sort_values('date').groupby('location').last()
    top_countries = latest_data.nlargest(5, 'total_cases')['total_cases'].to_dict()
    kpis['top_5_countries'] = top_countries
    
    return kpis


def format_number(num, decimals=0):
    """Format large numbers with commas"""
    if decimals == 0:
        return f"{int(num):,}"
    return f"{num:,.{decimals}f}"
