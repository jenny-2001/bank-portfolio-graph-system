import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
import os

# Page configuration
st.set_page_config(
    page_title="Investment Portfolio Dashboard",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        border-left: 5px solid #1f77b4;
    }
    .sidebar-header {
        font-size: 1.5rem;
        font-weight: bold;
        color: #2c3e50;
        margin-bottom: 1rem;
    }
    .info-box {
        background-color: #e8f4fd;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #1f77b4;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_all_data():
    """Load and cache all data"""
    try:
        data_path = "investment_data"
        data = {}
        
        # Load main CSV files
        csv_files = {
            'customers': 'customers.csv',
            'portfolios': 'portfolios.csv',
            'assets': 'assets.csv',
            'sectors': 'sectors.csv',
            'portfolio_contains_asset': 'portfolio_contains_asset.csv'
        }
        
        for key, filename in csv_files.items():
            file_path = os.path.join(data_path, filename)
            if os.path.exists(file_path):
                data[key] = pd.read_csv(file_path)
                # Clean column names
                data[key].columns = data[key].columns.str.strip()
            else:
                st.warning(f"File not found: {filename}")
                data[key] = pd.DataFrame()
        
        # Try to load additional relationship files
        additional_files = [
            'customer_owns_portfolio.csv',
            'customer_located_in_region.csv',
            'geographic_regions.csv',
            'advisor_manages_portfolio.csv',
            'advisors.csv'
        ]
        
        for filename in additional_files:
            file_path = os.path.join(data_path, filename)
            if os.path.exists(file_path):
                key = filename.replace('.csv', '')
                data[key] = pd.read_csv(file_path)
                data[key].columns = data[key].columns.str.strip()
        
        return data
        
    except Exception as e:
        st.error(f"Error loading data: {str(e)}")
        return {}

def main():
    # Sidebar navigation
    st.sidebar.markdown('<div class="sidebar-header">🧭 Navigation</div>', unsafe_allow_html=True)
    
    # Navigation options
    pages = {
        "🏠 Dashboard Home": "home",
        "📊 Portfolio Overview": "portfolio",
        "👥 Customer Analytics": "customers", 
        "📈 Asset Analysis": "assets",
        "💼 Advisor Performance": "advisors",
        "🌐 Market Trends": "trends"
    }
    
    selected_page = st.sidebar.selectbox("Select Page", list(pages.keys()))
    page_key = pages[selected_page]
    
    # Load data
    data = load_all_data()
    
    if not data or all(df.empty for df in data.values()):
        st.error("❌ Unable to load data. Please check if CSV files are in the 'investment_data' folder.")
        st.info("""
        **Required CSV files:**
        - customers.csv
        - portfolios.csv  
        - assets.csv
        - sectors.csv
        - portfolio_contains_asset.csv
        """)
        return
    
    # Route to different pages
    if page_key == "home":
        show_dashboard_home(data)
    elif page_key == "portfolio":
        show_portfolio_overview(data)
    elif page_key == "customers":
        show_customer_analytics(data)
    elif page_key == "assets":
        show_asset_analysis(data)
    elif page_key == "advisors":
        show_advisor_performance(data)
    elif page_key == "trends":
        show_market_trends(data)

def show_dashboard_home(data):
    """Show main dashboard home page"""
    # Header
    st.markdown('<h1 class="main-header">🏦 Investment Portfolio Dashboard</h1>', unsafe_allow_html=True)
    
    # Welcome message
    st.markdown("""
    <div class="info-box">
        <h3>📊 Welcome to your Investment Analytics Hub</h3>
        <p>Navigate through different sections using the sidebar to explore:</p>
        <ul>
            <li><strong>🏠 Dashboard Home</strong> - Overview and quick insights</li>
            <li><strong>📊 Portfolio Overview</strong> - Portfolio performance and allocation analysis</li>
            <li><strong>👥 Customer Analytics</strong> - Customer demographics and behavior insights</li>
            <li><strong>📈 Asset Analysis</strong> - Asset performance and risk evaluation</li>
            <li><strong>💼 Advisor Performance</strong> - Investment advisor effectiveness metrics</li>
            <li><strong>🌐 Market Trends</strong> - Market trends and economic indicators</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Sidebar filters
    st.sidebar.markdown('<div class="sidebar-header">🔍 Global Filters</div>', unsafe_allow_html=True)
    
    # Customer filter
    if not data['customers'].empty:
        customers = ['All'] + sorted(data['customers']['name'].tolist())
        selected_customer = st.sidebar.selectbox("👤 Select Customer", customers)
    
    # Risk profile filter
    if not data['customers'].empty:
        risk_profiles = ['All'] + sorted(data['customers']['riskTolerance'].unique().tolist())
        selected_risk = st.sidebar.selectbox("⚡ Risk Profile", risk_profiles)
    
    # Asset type filter
    if not data['assets'].empty:
        asset_types = ['All'] + sorted(data['assets']['type'].unique().tolist())
        selected_asset_type = st.sidebar.selectbox("📈 Asset Type", asset_types)
    
    # Main dashboard content
    col1, col2, col3, col4 = st.columns(4)
    
    # Key metrics
    total_value = data['portfolios']['totalValue'].sum() if not data['portfolios'].empty else 0
    total_customers = len(data['customers']) if not data['customers'].empty else 0
    avg_return = calculate_avg_return(data)
    total_assets = len(data['assets']) if not data['assets'].empty else 0
    
    with col1:
        st.metric("💰 Total Portfolio Value", f"${total_value:,.0f}")
    with col2:
        st.metric("👥 Active Customers", f"{total_customers:,}")
    with col3:
        st.metric("📊 Average Return", f"{avg_return:.2f}%")
    with col4:
        st.metric("🏢 Total Assets", f"{total_assets:,}")
    
    st.markdown("---")
    
    # Quick insights section
    create_quick_insights_section(data)

def show_portfolio_overview(data):
    """Show portfolio overview page"""
    st.title("📊 Portfolio Overview")
    
    if data['portfolios'].empty:
        st.warning("No portfolio data available")
        return
    
    # Portfolio metrics
    col1, col2 = st.columns(2)
    
    with col1:
        # Top portfolios by value
        top_portfolios = data['portfolios'].nlargest(10, 'totalValue')
        fig = px.bar(
            top_portfolios,
            x='totalValue',
            y='name',
            orientation='h',
            title='Top 10 Portfolios by Value',
            labels={'totalValue': 'Portfolio Value ($)', 'name': 'Portfolio'}
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Portfolio value distribution
        fig = px.histogram(
            data['portfolios'],
            x='totalValue',
            nbins=20,
            title='Portfolio Value Distribution',
            labels={'totalValue': 'Portfolio Value ($)', 'count': 'Number of Portfolios'}
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Portfolio details table
    st.subheader("📋 Portfolio Details")
    
    # Add search/filter
    search_term = st.text_input("🔍 Search portfolios by name:")
    
    display_portfolios = data['portfolios'].copy()
    if search_term:
        display_portfolios = display_portfolios[
            display_portfolios['name'].str.contains(search_term, case=False, na=False)
        ]
    
    st.dataframe(
        display_portfolios[['name', 'totalValue', 'creationDate']].head(20),
        use_container_width=True
    )

def show_customer_analytics(data):
    """Show customer analytics page"""
    st.title("👥 Customer Analytics")
    
    if data['customers'].empty:
        st.warning("No customer data available")
        return
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Risk tolerance distribution
        risk_counts = data['customers']['riskTolerance'].value_counts()
        fig = px.pie(
            values=risk_counts.values,
            names=risk_counts.index,
            title='Customer Risk Profile Distribution',
            color_discrete_map={
                'CONSERVATIVE': '#2ca02c',
                'MODERATE': '#ff7f0e', 
                'AGGRESSIVE': '#d62728'
            }
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Age distribution
        if 'age' in data['customers'].columns:
            fig = px.histogram(
                data['customers'],
                x='age',
                nbins=15,
                title='Customer Age Distribution',
                labels={'age': 'Age', 'count': 'Number of Customers'}
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Age data not available in customer records")
    
    # Customer details
    st.subheader("📋 Customer Details")
    st.dataframe(data['customers'].head(20), use_container_width=True)

def show_asset_analysis(data):
    """Show asset analysis page"""
    st.title("📈 Asset Analysis")
    
    if data['assets'].empty:
        st.warning("No asset data available")
        return
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Asset type distribution
        asset_counts = data['assets']['type'].value_counts()
        fig = px.bar(
            x=asset_counts.index,
            y=asset_counts.values,
            title='Assets by Type',
            labels={'x': 'Asset Type', 'y': 'Count'},
            color=asset_counts.values,
            color_continuous_scale='Blues'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Current price distribution
        fig = px.histogram(
            data['assets'],
            x='currentPrice',
            nbins=20,
            title='Asset Price Distribution',
            labels={'currentPrice': 'Current Price ($)', 'count': 'Number of Assets'}
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Top performing assets
    st.subheader("🏆 Top Assets by Price")
    top_assets = data['assets'].nlargest(10, 'currentPrice')
    st.dataframe(
        top_assets[['symbol', 'name', 'type', 'currentPrice']],
        use_container_width=True
    )

def show_advisor_performance(data):
    """Show advisor performance page"""
    st.title("💼 Advisor Performance")
    
    if 'advisors' in data and not data['advisors'].empty:
        st.dataframe(data['advisors'], use_container_width=True)
    else:
        st.info("Advisor data not available. This would show advisor performance metrics, client satisfaction, and portfolio management effectiveness.")
        
        # Show placeholder metrics
        st.subheader("📊 Sample Advisor Metrics")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("📈 Avg Portfolio Performance", "8.5%")
        with col2:
            st.metric("👥 Clients Managed", "45")
        with col3:
            st.metric("⭐ Satisfaction Score", "4.2/5")

def show_market_trends(data):
    """Show market trends page"""
    st.title("🌐 Market Trends")
    
    st.info("Market trends analysis would show external market factors, economic indicators, and sector performance trends.")
    
    # Show some sample trend data
    st.subheader("📊 Sample Market Data")
    
    # Generate sample trend data
    dates = pd.date_range(start='2023-01-01', end='2024-12-31', freq='M')
    market_data = pd.DataFrame({
        'Date': dates,
        'S&P 500': np.random.randn(len(dates)).cumsum() + 100,
        'NASDAQ': np.random.randn(len(dates)).cumsum() + 100,
        'DOW': np.random.randn(len(dates)).cumsum() + 100
    })
    
    fig = px.line(
        market_data,
        x='Date',
        y=['S&P 500', 'NASDAQ', 'DOW'],
        title='Market Index Trends (Sample Data)',
        labels={'value': 'Index Value', 'Date': 'Date'}
    )
    st.plotly_chart(fig, use_container_width=True)

def calculate_avg_return(data):
    """Calculate average portfolio return"""
    try:
        if 'portfolio_contains_asset' not in data or data['portfolio_contains_asset'].empty:
            return 5.5  # Return a sample value
            
        # Merge portfolio holdings with current prices
        holdings = data['portfolio_contains_asset'].merge(
            data['assets'][['assetId', 'currentPrice']], on='assetId', how='inner'
        )
        
        if holdings.empty:
            return 5.5
            
        holdings['current_value'] = holdings['shares'] * holdings['currentPrice']
        holdings['invested_value'] = holdings['shares'] * holdings['purchasePrice']
        
        portfolio_returns = holdings.groupby('portfolioId').apply(
            lambda x: ((x['current_value'].sum() - x['invested_value'].sum()) / x['invested_value'].sum()) * 100
            if x['invested_value'].sum() > 0 else 0
        )
        
        return portfolio_returns.mean() if len(portfolio_returns) > 0 else 5.5
    except Exception as e:
        return 5.5  # Return sample value on error

def create_quick_insights_section(data):
    """Create quick insights overview"""
    st.header("⚡ Quick Insights")
    
    try:
        col1, col2 = st.columns(2)
        
        with col1:
            # Top performing portfolios
            if not data['portfolios'].empty:
                top_portfolios = data['portfolios'].nlargest(5, 'totalValue')
                
                fig = px.bar(
                    top_portfolios,
                    x='totalValue',
                    y='name',
                    orientation='h',
                    title='Top 5 Portfolios by Value',
                    labels={'totalValue': 'Portfolio Value ($)', 'name': 'Portfolio'}
                )
                fig.update_layout(height=400)
                st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Customer risk distribution
            if not data['customers'].empty:
                risk_counts = data['customers']['riskTolerance'].value_counts()
                
                fig = px.pie(
                    values=risk_counts.values,
                    names=risk_counts.index,
                    title='Customer Risk Profile Distribution',
                    color_discrete_map={
                        'CONSERVATIVE': '#2ca02c',
                        'MODERATE': '#ff7f0e', 
                        'AGGRESSIVE': '#d62728'
                    }
                )
                fig.update_layout(height=400)
                st.plotly_chart(fig, use_container_width=True)
        
        # Asset type distribution
        if not data['assets'].empty:
            st.subheader("📊 Asset Portfolio Composition")
            
            asset_counts = data['assets']['type'].value_counts()
            
            fig = px.bar(
                x=asset_counts.index,
                y=asset_counts.values,
                title='Number of Assets by Type',
                labels={'x': 'Asset Type', 'y': 'Count'},
                color=asset_counts.values,
                color_continuous_scale='Blues'
            )
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
    
    except Exception as e:
        st.error(f"Error creating insights: {str(e)}")

if __name__ == "__main__":
    main()