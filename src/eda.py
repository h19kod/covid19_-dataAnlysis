"""
Exploratory Data Analysis Module
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from pathlib import Path


def profile_data(df):
    """Generate data profile summary"""
    profile = {
        'shape': df.shape,
        'columns': list(df.columns),
        'dtypes': df.dtypes.to_dict(),
        'missing': df.isnull().sum().to_dict(),
        'numeric_summary': df.describe().to_dict() if len(df) > 0 else {}
    }
    return profile


def plot_global_trend(df, save_path='reports/figures/global_trend.png'):
    """Plot global COVID-19 trend"""
    world_data = df[df['location'] == 'World'].sort_values('date')
    
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(world_data['date'], world_data['total_cases'], label='Total Cases', linewidth=2)
    
    if 'total_deaths' in world_data.columns:
        ax.plot(world_data['date'], world_data['total_deaths'], 
                label='Total Deaths', linewidth=2, color='red')
    
    ax.set_title('Global COVID-19 Trend', fontsize=14, fontweight='bold')
    ax.set_xlabel('Date')
    ax.set_ylabel('Count')
    ax.legend()
    ax.grid(True, alpha=0.3)
    
    Path(save_path).parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.close()
    return save_path


def plot_top_countries(df, n=10, metric='total_cases',
                       save_path='reports/figures/top_countries.png'):
    """Plot top N countries by metric"""
    latest = df.sort_values('date').groupby('location').last()
    top_n = latest.nlargest(n, metric)
    
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.barh(top_n.index, top_n[metric])
    ax.set_title(f'Top {n} Countries by {metric.replace("_", " ").title()}',
                 fontsize=14, fontweight='bold')
    ax.invert_yaxis()
    
    Path(save_path).parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.close()
    return save_path
