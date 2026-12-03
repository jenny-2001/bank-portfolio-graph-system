# Configuration settings for the Investment Dashboard

# Data paths
DATA_PATH = "investment_data"

# Color schemes for visualizations
COLOR_SCHEMES = {
    'primary': ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd', '#8c564b', '#e377c2', '#7f7f7f', '#bcbd22', '#17becf'],
    'risk_levels': {
        'low': '#2ca02c',      # Green
        'medium': '#ff7f0e',   # Orange  
        'high': '#d62728'      # Red
    },
    'performance': {
        'positive': '#2ca02c',
        'negative': '#d62728',
        'neutral': '#7f7f7f'
    }
}

# Risk thresholds
RISK_THRESHOLDS = {
    'volatility': {
        'low': 0.15,
        'medium': 0.25,
        'high': 0.40
    },
    'concentration': {
        'low': 0.25,
        'medium': 0.50,
        'high': 0.75
    }
}

# Performance benchmarks
BENCHMARKS = {
    'risk_free_rate': 0.02,      # 2% risk-free rate
    'market_return': 0.08,       # 8% market return
    'inflation_rate': 0.03       # 3% inflation rate
}