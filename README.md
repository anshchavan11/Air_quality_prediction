# Air Quality Prediction Dashboard

A comprehensive web application for visualizing and forecasting air quality metrics with advanced time series analysis.

## Features

### 📊 Dashboard Overview
- **Summary Cards**: Quick statistics about the dataset (total records, cities, stations, data columns)
- **City Selection**: Analyze air quality data for specific cities
- **Real-time Visualizations**: Dynamic chart generation

### 📈 Visualizations

#### 1. **Basic Charts**
- **AQI by City**: Compare average Air Quality Index across all cities with color-coded severity levels
  - Green: Good (AQI < 50)
  - Yellow: Moderate (50-100)
  - Orange: Unhealthy (100-200)
  - Red: Very Unhealthy (200-300)
  - Dark Red: Hazardous (> 300)

- **Correlation Matrix**: View relationships between different pollutants and air quality metrics
- **Pollutant Distribution**: Analyze distribution patterns of PM2.5, PM10, NO2, and SO2 by city
- **Time Series Analysis**: Track PM2.5 and PM10 concentrations over time for selected cities

#### 2. **Pollutant Trends & Statistics**
Comprehensive analysis for PM2.5, PM10, NO, and SO2:

- **Trend Charts**: Biweekly trend analysis showing concentration changes over time
- **Statistics Visualization**:
  - Distribution histogram (frequency distribution)
  - Box plot (quartiles, median, and outliers)
  - Summary statistics (mean, median, std dev, min/max, Q1, Q3)

#### 3. **Time Series Forecasting (SARIMAX)**
Advanced statistical forecasting using SARIMAX models for precise future predictions:

**NO (Nitrogen Oxide) Analysis:**
- 📊 Forecast with 95% confidence intervals
- 📉 Seasonal decomposition (trend, seasonal, and residual components)
- 🔍 Diagnostic plots:
  - Standardized residuals
  - Histogram + KDE
  - Correlogram (ACF)
  - Q-Q plot

**SO2 (Sulfur Dioxide) Analysis:**
- 📊 Forecast with 95% confidence intervals
- 📉 Seasonal decomposition
- 🔍 Diagnostic plots

### 📋 Data Management
- View sample data (first 50 records) for selected city
- Sortable and scrollable data tables
- Real-time statistics for each city

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Setup Steps

1. **Navigate to the project directory:**
   ```bash
   cd "s:\weather predcition"
   ```

2. **Install required packages:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Ensure data files are present:**
   - `city_day.csv` - Daily air quality data by city
   - `station_day.csv` - Daily air quality data by station
   - `stations.csv` - Station information

## Running the Application

1. **Start the Flask server:**
   ```bash
   python app.py
   ```

2. **Open your browser and navigate to:**
   ```
   http://localhost:5000
   ```

3. **Stop the server:**
   - Press `Ctrl+C` in the terminal

## Using the Dashboard

### Quick Start
1. The dashboard loads with summary statistics
2. Select a city from the dropdown menu
3. Click "Analyze City" to view city-specific analysis:
   - City statistics for different pollutants
   - Pollutant distribution charts
   - Time series analysis
   - Data sample table

### View All Visualizations
Click "Load All Visualizations" to see:
- Global AQI comparison by city
- Correlation matrix heatmap
- SARIMAX forecasts for NO and SO2
- Seasonal decomposition analysis
- Model diagnostics
- Individual pollutant trends and statistics

## Data Preprocessing

The application automatically:
- Fills missing numerical values with column mean
- Fills missing categorical values with mode
- Converts Date column to datetime format and sets as index
- Resamples time series data to biweekly (2-week) periods for forecasting
- Handles data cleaning on startup

## Forecasting Models

### SARIMAX Configuration
The SARIMAX (Seasonal AutoRegressive Integrated Moving Average) models use:

**Order Parameters: (2, 1, 1)**
- AR (AutoRegressive): 2 - Uses 2 previous values
- I (Integrated): 1 - Differencing order
- MA (Moving Average): 1 - Uses 1 previous error

**Seasonal Order: (1, 1, 0, 12)**
- Seasonal AR: 1
- Seasonal Differencing: 1
- Seasonal MA: 0
- Season Length: 12 (biweekly periods)

### Model Diagnostics
The diagnostics plots help validate the model:
- **Standardized Residuals**: Should appear as white noise (random, mean=0)
- **Histogram + KDE**: Should be normally distributed
- **ACF**: Correlogram showing autocorrelation
- **Q-Q Plot**: Checking normality assumption

## API Endpoints

### Data Endpoints
```
GET /api/data-summary              - Dataset overview statistics
GET /api/cities                    - List of all cities
GET /api/city-stats/<city>         - Statistics for a specific city
GET /api/data-table/<city>         - Data table for a city (first 50 rows)
```

### Visualization Endpoints
```
GET /api/plot/aqi-by-city          - AQI comparison chart
GET /api/plot/correlation          - Correlation matrix heatmap
GET /api/plot/city-distribution/<city>   - Pollutant distribution
GET /api/plot/time-series/<city>   - Time series analysis
GET /api/plot/pollutant-trend/<pollutant> - Trend chart
GET /api/plot/pollutant-stats/<pollutant> - Statistics visualization
```

### Forecasting Endpoints
```
GET /api/plot/forecast/<pollutant>        - SARIMAX forecast (NO or SO2)
GET /api/plot/seasonal-decompose/<pollutant> - Seasonal decomposition
GET /api/plot/diagnostics/<pollutant>     - Model diagnostics
```

## Project Structure

```
weather prediction/
├── app.py                      # Flask application with all routes
├── requirements.txt            # Python dependencies
├── README.md                   # Documentation (this file)
├── city_day.csv               # Daily air quality data by city
├── station_day.csv            # Daily air quality data by station
├── stations.csv               # Station metadata
├── airquality_pred.ipynb      # Original Jupyter notebook analysis
├── static/                    # Static assets directory
│   └── (CSS, images, etc.)
└── templates/
    └── index.html             # Main web dashboard (HTML + CSS + JS)
```

## Technologies Used

### Backend
- **Flask 2.3.2** - Python web framework
- **Pandas 2.0.3** - Data manipulation
- **NumPy 1.24.3** - Numerical computing
- **Statsmodels 0.14.0** - Time series and statistical models

### Data Analysis & Visualization
- **Matplotlib 3.7.1** - Plotting library
- **Seaborn 0.12.2** - Statistical data visualization
- **Scikit-learn 1.2.2** - Machine learning utilities

### Frontend
- **HTML5** - Markup
- **CSS3** - Styling (responsive design)
- **JavaScript** - Dynamic functionality and AJAX

## Performance Notes

- Large forecasting models (SARIMAX) may take 5-10 seconds to compute
- Seasonal decomposition and diagnostics generate multiple subplots
- Charts are converted to base64 encoded images for display
- All data is processed in-memory; no database required
- The dashboard is responsive and optimized for various screen sizes

## Troubleshooting

### Port Already in Use
If port 5000 is already in use:
```python
# Modify the last line in app.py:
app.run(debug=True, port=5001)  # Use a different port
```

### Missing Data Files
Ensure all CSV files are in the same directory as `app.py`:
- city_day.csv
- station_day.csv
- stations.csv

### Slow Performance
- Check available system memory
- Close other applications consuming resources
- Consider reducing data size or resampling period

## Features from Original Notebook

This web application includes visualizations and analyses from the Jupyter notebook:
- ✅ Top 10 cities bar chart
- ✅ Time series decomposition (NO and SO2)
- ✅ SARIMAX forecasting models
- ✅ Model diagnostics
- ✅ Forecast accuracy metrics
- ✅ Pollutant statistics and distributions
- ✅ Correlation analysis
- ✅ Trend analysis

## Future Enhancements

Potential improvements for future versions:
- Database integration for larger datasets
- User authentication and saved preferences
- Download chart functionality
- Custom date range selection
- Additional forecasting models (Prophet, LSTM)
- Interactive Plotly charts
- Data export capabilities

## License

This project is for educational and research purposes.

## Support

For issues or questions, please refer to the documentation or check the browser console for error messages.
