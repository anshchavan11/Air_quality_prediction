# 🚀 Quick Start Guide - Air Quality Dashboard

## Installation & Setup (2 minutes)

```bash
# 1. Navigate to project directory
cd "s:\weather predcition"

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the Flask app
python app.py
```

## Access the Dashboard

Open your browser and go to:
```
http://localhost:5000
```

## What You'll See

### On Load
- **4 Summary Cards**: Total records, cities count, stations, data columns
- **City Selector**: Dropdown to choose a city for analysis
- **Two Action Buttons**:
  - "Analyze City" - View specific city data
  - "Load All Visualizations" - See everything

## Quick Actions

### Option 1: Analyze a Specific City
1. Select a city from dropdown
2. Click "Analyze City" button
3. View:
   - City statistics (pollutant averages)
   - Pollutant distribution charts
   - Time series for that city
   - Data sample table

### Option 2: View All Visualizations (Recommended)
1. Click "Load All Visualizations" button
2. See all charts including:
   - 📊 AQI comparison by city
   - 🔗 Correlation heatmap
   - 📈 SARIMAX forecasts (NO & SO2)
   - 📉 Seasonal decomposition
   - 🔍 Diagnostic plots
   - 📋 Individual pollutant trends
   - 📊 Pollutant statistics

## Chart Descriptions

### 1. **AQI by City**
Bar chart comparing air quality across cities. Colors indicate severity:
- 🟢 Green = Good
- 🟡 Yellow = Moderate
- 🟠 Orange = Unhealthy
- 🔴 Red = Very Unhealthy
- 🔴 Dark Red = Hazardous

### 2. **Correlation Matrix**
Heatmap showing which pollutants are related. Darker colors = stronger relationship

### 3. **SARIMAX Forecast**
Advanced time series prediction with confidence intervals:
- Blue line = Historical data
- Red line = Forecast
- Red shaded area = 95% confidence interval

### 4. **Seasonal Decomposition**
Shows 4 components:
- **Observed**: Original data
- **Trend**: Overall direction
- **Seasonal**: Repeating patterns
- **Residual**: Remaining variation

### 5. **Diagnostics**
Model validation plots:
- **Residuals**: Should look random
- **Histogram**: Should be bell-shaped
- **ACF**: Autocorrelation check
- **Q-Q Plot**: Normality check

### 6. **Pollutant Trends**
Time series showing how pollutant levels change (biweekly average)

### 7. **Statistics**
Distribution analysis for each pollutant:
- Histogram (frequency)
- Box plot (quartiles)
- Summary stats (mean, median, etc.)

## Data Available

The dashboard analyzes:
- **Pollutants**: PM2.5, PM10, NO, NO2, SO2, CO, Benzene
- **AQI**: Air Quality Index
- **Multiple Cities**: Across different regions
- **Time Period**: Daily measurements aggregated to biweekly

## Features Included from Notebook

✅ Top 10 cities visualization
✅ Time series decomposition (NO & SO2)
✅ SARIMAX forecasting with confidence intervals
✅ Model diagnostics and validation
✅ Correlation analysis
✅ Pollutant distribution analysis
✅ Statistical summaries
✅ Trend analysis

## Troubleshooting

### App won't start?
```bash
# Make sure you're in the right directory
cd "s:\weather predcition"

# Try installing packages again
pip install -r requirements.txt

# Then start the app
python app.py
```

### Port 5000 already in use?
Edit app.py last line:
```python
app.run(debug=True, port=5001)  # Use 5001 instead
```

### Missing CSV files?
Ensure these files are in the project directory:
- city_day.csv
- station_day.csv
- stations.csv

### Charts not loading?
1. Check browser console (F12) for errors
2. Wait 5-10 seconds (forecasting takes time)
3. Refresh the page

## API Endpoints (For Advanced Users)

All charts are generated via API calls:

```
/api/data-summary              - Get dataset stats
/api/cities                    - Get city list
/api/city-stats/<city>         - Get city statistics
/api/data-table/<city>         - Get data sample
/api/plot/aqi-by-city          - AQI chart
/api/plot/correlation          - Correlation heatmap
/api/plot/city-distribution/<city>    - Distribution chart
/api/plot/time-series/<city>   - Time series
/api/plot/pollutant-trend/<pollutant> - Trend chart
/api/plot/pollutant-stats/<pollutant> - Statistics chart
/api/plot/forecast/<pollutant>        - SARIMAX forecast
/api/plot/seasonal-decompose/<pollutant> - Decomposition
/api/plot/diagnostics/<pollutant>     - Diagnostics
```

## Performance Tips

- First load takes longer (data processing)
- Forecasting models take 5-10 seconds
- Keep browser window open while loading
- Close other applications if slow
- Modern browser recommended (Chrome, Firefox, Edge)

## Next Steps

After exploring the dashboard:
1. Compare cities with similar/different AQI
2. Look for seasonal patterns in decomposition
3. Use forecasts for prediction planning
4. Analyze pollutant relationships via correlation
5. Check statistics to understand data distribution

## Support

If you encounter issues:
1. Check the browser console (F12 → Console)
2. Verify all CSV files exist
3. Ensure Python 3.7+ is installed
4. Reinstall dependencies: `pip install -r requirements.txt --upgrade`

Enjoy exploring your air quality data! 📊
