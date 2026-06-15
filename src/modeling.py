"""
Machine Learning Models Module
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_squared_error, r2_score, silhouette_score
import logging

logger = logging.getLogger(__name__)


def prepare_features(df):
    """Prepare features for modeling"""
    # Get latest data per country
    country_data = df.sort_values('date').groupby('location').last()
    
    # Create features
    if 'total_cases' in country_data.columns and 'total_deaths' in country_data.columns:
        country_data['case_fatality_rate'] = (
            country_data['total_deaths'] / country_data['total_cases'] * 100
        ).fillna(0)
    
    # Select numeric features
    feature_cols = ['population', 'gdp_per_capita', 'life_expectancy',
                    'hospital_beds_per_thousand']
    available_features = [c for c in feature_cols if c in country_data.columns]
    
    return country_data, available_features


def train_regression_model(df, target='case_fatality_rate'):
    """Train Random Forest regression model"""
    country_data, features = prepare_features(df)
    
    if target not in country_data.columns or len(features) < 2:
        logger.warning("Insufficient data for regression model")
        return None
    
    # Prepare data
    model_data = country_data[features + [target]].dropna()
    X = model_data[features]
    y = model_data[target]
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Train model
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    # Evaluate
    y_pred = model.predict(X_test)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    r2 = r2_score(y_test, y_pred)
    
    results = {
        'model': model,
        'rmse': rmse,
        'r2': r2,
        'feature_importance': dict(zip(features, model.feature_importances_))
    }
    
    logger.info(f"Regression model trained. R²: {r2:.3f}, RMSE: {rmse:.3f}")
    return results


def cluster_countries(df, n_clusters=4):
    """Cluster countries using K-Means"""
    country_data, features = prepare_features(df)
    
    if len(features) < 2:
        logger.warning("Insufficient features for clustering")
        return None
    
    # Prepare and scale data
    X = country_data[features].dropna()
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    # Cluster
    kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
    clusters = kmeans.fit_predict(X_scaled)
    
    # Evaluate
    silhouette = silhouette_score(X_scaled, clusters)
    
    results = {
        'model': kmeans,
        'clusters': clusters,
        'silhouette': silhouette,
        'n_clusters': n_clusters
    }
    
    logger.info(f"Clustering complete. Silhouette score: {silhouette:.3f}")
    return results
