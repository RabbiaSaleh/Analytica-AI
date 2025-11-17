import pandas as pd
import numpy as np
from utils.logger import Logger
from utils.helpers import detect_date_columns, get_numeric_columns

class TimeSeriesAnalyzer:
    """Analyze time series data"""
    
    def __init__(self, df):
        self.df = df.copy()
        self.logger = Logger()
        self.date_column = None
        self.results = {}
    
    def analyze(self):
        """Perform time series analysis"""
        self.logger.info("Starting time series analysis...")
        
        date_cols = detect_date_columns(self.df)
        
        if not date_cols:
            self.logger.warning("No date columns detected")
            return {
                'has_time_series': False,
                'message': 'No date/time columns found in dataset'
            }
        
        self.date_column = date_cols[0]
        self.logger.info(f"Using date column: {self.date_column}")
        
        self.df[self.date_column] = pd.to_datetime(self.df[self.date_column], errors='coerce')
        self.df = self.df.dropna(subset=[self.date_column])
        self.df = self.df.sort_values(by=self.date_column)
        
        numeric_cols = get_numeric_columns(self.df)
        
        self.results = {
            'has_time_series': True,
            'date_column': self.date_column,
            'date_range': self._get_date_range(),
            'trends': self._analyze_trends(numeric_cols),
            'growth_rates': self._calculate_growth_rates(numeric_cols),
            'moving_averages': self._calculate_moving_averages(numeric_cols),
            'seasonality': self._detect_seasonality(numeric_cols)
        }
        
        self.logger.info("Time series analysis completed")
        return self.results
    
    def _get_date_range(self):
        """Get date range information"""
        return {
            'start': str(self.df[self.date_column].min()),
            'end': str(self.df[self.date_column].max()),
            'days': (self.df[self.date_column].max() - self.df[self.date_column].min()).days,
            'data_points': len(self.df)
        }
    
    def _analyze_trends(self, columns):
        """Analyze trends in numeric columns"""
        trends = {}
        
        for col in columns[:5]:
            values = self.df[col].values
            
            if len(values) < 2:
                continue
            
            x = np.arange(len(values))
            coeffs = np.polyfit(x, values, 1)
            slope = coeffs[0]
            
            trend_direction = "Increasing" if slope > 0 else "Decreasing" if slope < 0 else "Stable"
            
            trends[col] = {
                'slope': float(slope),
                'direction': trend_direction,
                'strength': abs(float(slope))
            }
        
        return trends
    
    def _calculate_growth_rates(self, columns):
        """Calculate growth rates"""
        growth_rates = {}
        
        for col in columns[:5]:
            values = self.df[col].values
            
            if len(values) < 2:
                continue
            
            first_value = values[0]
            last_value = values[-1]
            
            if first_value != 0:
                total_growth = ((last_value - first_value) / abs(first_value)) * 100
            else:
                total_growth = 0
            
            growth_rates[col] = {
                'total_growth_pct': float(total_growth),
                'first_value': float(first_value),
                'last_value': float(last_value)
            }
        
        return growth_rates
    
    def _calculate_moving_averages(self, columns, window=7):
        """Calculate moving averages"""
        moving_avg = {}
        
        for col in columns[:5]:
            if len(self.df) >= window:
                ma = self.df[col].rolling(window=window).mean()
                moving_avg[col] = {
                    'window': window,
                    'latest_ma': float(ma.iloc[-1]) if not pd.isna(ma.iloc[-1]) else 0
                }
        
        return moving_avg
    
    def _detect_seasonality(self, columns):
        """Basic seasonality detection"""
        seasonality = {}
        
        for col in columns[:5]:
            if len(self.df) < 12:
                continue
            
            self.df['month'] = self.df[self.date_column].dt.month
            monthly_avg = self.df.groupby('month')[col].mean()
            
            variance = monthly_avg.var()
            has_seasonality = variance > monthly_avg.mean() * 0.1
            
            seasonality[col] = {
                'detected': bool(has_seasonality),
                'monthly_variance': float(variance)
            }
        
        return seasonality
    
    def get_summary(self):
        """Get time series summary"""
        if not self.results.get('has_time_series'):
            return "No time series data detected"
        
        summary = []
        summary.append(f"Time Series Analysis:")
        summary.append(f"Date column: {self.date_column}")
        summary.append(f"Date range: {self.results['date_range']['start']} to {self.results['date_range']['end']}")
        summary.append(f"Duration: {self.results['date_range']['days']} days")
        
        summary.append("\nTrends detected:")
        for col, trend in self.results['trends'].items():
            summary.append(f"  {col}: {trend['direction']} (slope: {trend['slope']:.4f})")
        
        return "\n".join(summary)
