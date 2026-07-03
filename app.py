from flask import Flask, render_template, request, jsonify
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from io import BytesIO
import base64
import warnings
import statsmodels.api as sm
import itertools
warnings.filterwarnings("ignore")

app = Flask(__name__)

# Load data
df_city_day = pd.read_csv('city_day.csv')
df_station_day = pd.read_csv('station_day.csv')
df_stations = pd.read_csv('stations.csv')

# Data cleaning
for c in df_city_day.columns:
    if df_city_day[c].isna().sum() > 0:
        if df_city_day[c].dtype == 'float64':
            df_city_day[c] = df_city_day[c].fillna(df_city_day[c].mean())
        elif df_city_day[c].dtype == 'object':
            df_city_day[c] = df_city_day[c].fillna(df_city_day[c].value_counts().index[0])

for c in df_station_day.columns:
    if df_station_day[c].isna().sum() > 0:
        if df_station_day[c].dtype == 'float64':
            df_station_day[c] = df_station_day[c].fillna(df_station_day[c].mean())
        elif df_station_day[c].dtype == 'object':
            df_station_day[c] = df_station_day[c].fillna(df_station_day[c].value_counts().index[0])

# Prepare time series data for forecasting
if 'Date' in df_city_day.columns:
    df_city_day['Date'] = pd.to_datetime(df_city_day['Date'])
    df_city_day.set_index('Date', inplace=True)

# Configure matplotlib
sns.set_style('darkgrid')
plt.rcParams['figure.figsize'] = (12, 6)

def get_plot_image(fig):
    """Convert matplotlib figure to base64 image"""
    buffer = BytesIO()
    fig.savefig(buffer, format='png', bbox_inches='tight')
    buffer.seek(0)
    image_base64 = base64.b64encode(buffer.getvalue()).decode()
    plt.close(fig)
    return 'data:image/png;base64,' + image_base64

@app.route('/')
def index():
    cities = df_city_day['City'].unique().tolist()
    return render_template('index.html', cities=cities)

@app.route('/api/data-summary')
def data_summary():
    """Get summary statistics"""
    return jsonify({
        'city_records': len(df_city_day),
        'station_records': len(df_station_day),
        'cities': df_city_day['City'].nunique(),
        'stations': len(df_stations),
        'columns': list(df_city_day.columns)
    })

@app.route('/api/city-stats/<city>')
def city_stats(city):
    """Get statistics for a specific city"""
    city_data = df_city_day[df_city_day['City'] == city]
    
    stats = {
        'city': city,
        'records': len(city_data),
        'columns': {}
    }
    
    for col in ['PM2.5', 'PM10', 'NO2', 'SO2', 'CO', 'Benzene', 'AQI']:
        if col in city_data.columns:
            data = city_data[col].dropna()
            if len(data) > 0:
                stats['columns'][col] = {
                    'mean': float(data.mean()),
                    'min': float(data.min()),
                    'max': float(data.max()),
                    'std': float(data.std())
                }
    
    return jsonify(stats)

@app.route('/api/plot/city-distribution/<city>')
def plot_city_distribution(city):
    """Plot pollutant distribution for a city"""
    city_data = df_city_day[df_city_day['City'] == city]
    
    pollutants = ['PM2.5', 'PM10', 'NO2', 'SO2']
    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    fig.suptitle(f'Air Pollutants Distribution - {city}', fontsize=16, fontweight='bold')
    
    axes = axes.flatten()
    for idx, pollutant in enumerate(pollutants):
        if pollutant in city_data.columns:
            data = city_data[pollutant].dropna()
            axes[idx].hist(data, bins=30, color='steelblue', edgecolor='black', alpha=0.7)
            axes[idx].set_title(f'{pollutant} Distribution')
            axes[idx].set_xlabel('Concentration')
            axes[idx].set_ylabel('Frequency')
    
    plt.tight_layout()
    return get_plot_image(fig)

@app.route('/api/plot/correlation')
def plot_correlation():
    """Plot correlation heatmap"""
    numeric_cols = df_city_day.select_dtypes(include=[np.number]).columns
    corr_matrix = df_city_day[numeric_cols].corr()
    
    fig, ax = plt.subplots(figsize=(10, 8))
    sns.heatmap(corr_matrix, annot=True, fmt='.2f', cmap='coolwarm', ax=ax, 
                cbar_kws={'label': 'Correlation'})
    ax.set_title('Correlation Matrix - Pollutants', fontsize=14, fontweight='bold')
    plt.tight_layout()
    
    return get_plot_image(fig)

@app.route('/api/plot/aqi-by-city')
def plot_aqi_by_city():
    """Plot average AQI by city"""
    if 'AQI' in df_city_day.columns:
        city_aqi = df_city_day.groupby('City')['AQI'].mean().sort_values(ascending=False)
        
        fig, ax = plt.subplots(figsize=(12, 6))
        bars = ax.bar(city_aqi.index, city_aqi.values, color='coral', edgecolor='black')
        ax.set_title('Average AQI by City', fontsize=14, fontweight='bold')
        ax.set_xlabel('City')
        ax.set_ylabel('AQI')
        ax.tick_params(axis='x', rotation=45)
        
        # Color bars based on AQI levels
        for bar, value in zip(bars, city_aqi.values):
            if value > 300:
                bar.set_color('darkred')
            elif value > 200:
                bar.set_color('red')
            elif value > 100:
                bar.set_color('orange')
            elif value > 50:
                bar.set_color('yellow')
            else:
                bar.set_color('green')
        
        plt.tight_layout()
        return get_plot_image(fig)
    
    return jsonify({'error': 'AQI column not found'})

@app.route('/api/plot/time-series/<city>')
def plot_time_series(city):
    """Plot time series for a city"""
    city_data = df_city_day[df_city_day['City'] == city].copy()
    
    if 'Date' in city_data.columns:
        city_data['Date'] = pd.to_datetime(city_data['Date'])
        city_data = city_data.sort_values('Date')
    
    fig, axes = plt.subplots(2, 1, figsize=(12, 8))
    fig.suptitle(f'Time Series - {city}', fontsize=16, fontweight='bold')
    
    if 'PM2.5' in city_data.columns:
        axes[0].plot(city_data.index, city_data['PM2.5'], marker='o', linestyle='-', color='blue', linewidth=1.5)
        axes[0].set_title('PM2.5 Over Time')
        axes[0].set_ylabel('PM2.5 Level')
        axes[0].grid(True, alpha=0.3)
    
    if 'PM10' in city_data.columns:
        axes[1].plot(city_data.index, city_data['PM10'], marker='o', linestyle='-', color='green', linewidth=1.5)
        axes[1].set_title('PM10 Over Time')
        axes[1].set_ylabel('PM10 Level')
        axes[1].set_xlabel('Index')
        axes[1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    return get_plot_image(fig)

@app.route('/api/cities')
def get_cities():
    """Get list of all cities"""
    cities = sorted(df_city_day['City'].unique().tolist())
    return jsonify(cities)

@app.route('/api/data-table/<city>')
def data_table(city):
    """Get data table for a specific city"""
    city_data = df_city_day[df_city_day['City'] == city].head(50)
    return jsonify({
        'columns': list(city_data.columns),
        'data': city_data.values.tolist()
    })

@app.route('/api/plot/forecast/<pollutant>')
def plot_forecast(pollutant):
    """Plot SARIMAX forecast for NO or SO2"""
    try:
        # Prepare data
        data_resampled = df_city_day[pollutant].resample('2W').mean()
        
        # Fit SARIMAX model
        model = sm.tsa.statespace.SARIMAX(
            data_resampled, 
            order=(2, 1, 1), 
            seasonal_order=(1, 1, 0, 12),
            enforce_stationarity=False, 
            enforce_invertibility=False
        )
        res = model.fit()
        
        # Get predictions
        y_pred = res.get_prediction(start=pd.to_datetime('2017-01-01'), dynamic=False)
        y_pred_ci = y_pred.conf_int()
        
        # Create plot
        fig, ax = plt.subplots(figsize=(14, 7))
        
        # Plot observed data
        observed = data_resampled['2017':].to_frame()
        ax.plot(observed.index, observed.values, label='Observed', color='blue', marker='o', linewidth=2)
        
        # Plot forecast
        ax.plot(y_pred.predicted_mean.index, y_pred.predicted_mean.values, 
                label='Forecast', color='red', alpha=0.7, linewidth=2)
        
        # Add confidence interval
        ax.fill_between(
            y_pred_ci.index,
            y_pred_ci.iloc[:, 0],
            y_pred_ci.iloc[:, 1], 
            color='red', 
            alpha=0.2,
            label='95% CI'
        )
        
        ax.set_title(f'{pollutant} Time Series Forecast (SARIMAX)', fontsize=14, fontweight='bold')
        ax.set_xlabel('Date', fontsize=12)
        ax.set_ylabel(f'{pollutant} Concentration', fontsize=12)
        ax.legend(fontsize=10)
        ax.grid(True, alpha=0.3)
        
        plt.tight_layout()
        return get_plot_image(fig)
    except Exception as e:
        print(f"Error in forecast: {e}")
        return jsonify({'error': str(e)})

@app.route('/api/plot/seasonal-decompose/<pollutant>')
def plot_seasonal_decompose(pollutant):
    """Plot seasonal decomposition"""
    try:
        data_resampled = df_city_day[pollutant].resample('2W').mean()
        decomp = sm.tsa.seasonal_decompose(data_resampled, model='additive', period=26)
        
        fig = decomp.plot(figsize=(14, 10))
        fig.suptitle(f'Seasonal Decomposition - {pollutant}', fontsize=14, fontweight='bold', y=1.00)
        
        plt.tight_layout()
        return get_plot_image(fig)
    except Exception as e:
        print(f"Error in decomposition: {e}")
        return jsonify({'error': str(e)})

@app.route('/api/plot/diagnostics/<pollutant>')
def plot_diagnostics(pollutant):
    """Plot SARIMAX diagnostics"""
    try:
        # Prepare data
        data_resampled = df_city_day[pollutant].resample('2W').mean()
        
        # Fit SARIMAX model
        model = sm.tsa.statespace.SARIMAX(
            data_resampled, 
            order=(2, 1, 1), 
            seasonal_order=(1, 1, 0, 12),
            enforce_stationarity=False, 
            enforce_invertibility=False
        )
        res = model.fit()
        
        # Create diagnostics plot
        fig = res.plot_diagnostics(figsize=(16, 10))
        fig.suptitle(f'SARIMAX Diagnostics - {pollutant}', fontsize=14, fontweight='bold')
        
        plt.tight_layout()
        return get_plot_image(fig)
    except Exception as e:
        print(f"Error in diagnostics: {e}")
        return jsonify({'error': str(e)})

@app.route('/api/plot/pollutant-trend/<pollutant>')
def plot_pollutant_trend(pollutant):
    """Plot pollutant trend over time"""
    try:
        fig, ax = plt.subplots(figsize=(14, 6))
        
        if pollutant in df_city_day.columns:
            trend = df_city_day[pollutant].resample('2W').mean()
            ax.plot(trend.index, trend.values, marker='o', linestyle='-', 
                   color='steelblue', linewidth=2, markersize=4)
            ax.fill_between(trend.index, trend.values, alpha=0.3, color='steelblue')
            
            ax.set_title(f'{pollutant} Trend Over Time', fontsize=14, fontweight='bold')
            ax.set_xlabel('Date', fontsize=12)
            ax.set_ylabel(f'{pollutant} Concentration', fontsize=12)
            ax.grid(True, alpha=0.3)
            
            plt.tight_layout()
            return get_plot_image(fig)
        else:
            return jsonify({'error': f'{pollutant} not found in data'})
    except Exception as e:
        print(f"Error in trend plot: {e}")
        return jsonify({'error': str(e)})

@app.route('/api/plot/pollutant-stats/<pollutant>')
def plot_pollutant_stats(pollutant):
    """Plot pollutant statistics"""
    try:
        fig, axes = plt.subplots(1, 3, figsize=(15, 4))
        
        if pollutant in df_city_day.columns:
            data = df_city_day[pollutant].dropna()
            
            # Histogram
            axes[0].hist(data, bins=50, color='steelblue', edgecolor='black', alpha=0.7)
            axes[0].set_title('Distribution', fontsize=12, fontweight='bold')
            axes[0].set_xlabel('Concentration')
            axes[0].set_ylabel('Frequency')
            axes[0].grid(True, alpha=0.3)
            
            # Box plot
            axes[1].boxplot(data, vert=True)
            axes[1].set_title('Box Plot', fontsize=12, fontweight='bold')
            axes[1].set_ylabel('Concentration')
            axes[1].grid(True, alpha=0.3)
            
            # Statistics text
            stats_text = f"""
            Mean: {data.mean():.2f}
            Median: {data.median():.2f}
            Std Dev: {data.std():.2f}
            Min: {data.min():.2f}
            Max: {data.max():.2f}
            Q1: {data.quantile(0.25):.2f}
            Q3: {data.quantile(0.75):.2f}
            """
            axes[2].text(0.1, 0.5, stats_text, fontsize=11, family='monospace',
                        verticalalignment='center', bbox=dict(boxstyle='round', 
                        facecolor='wheat', alpha=0.5))
            axes[2].axis('off')
            axes[2].set_title('Summary Statistics', fontsize=12, fontweight='bold')
            
            fig.suptitle(f'{pollutant} Statistics', fontsize=14, fontweight='bold')
            plt.tight_layout()
            return get_plot_image(fig)
        else:
            return jsonify({'error': f'{pollutant} not found in data'})
    except Exception as e:
        print(f"Error in stats plot: {e}")
        return jsonify({'error': str(e)})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
