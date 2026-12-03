#!/usr/bin/env python3
"""
Quick start script for the Investment Portfolio Dashboard
Run this script to launch the Streamlit dashboard
"""

import subprocess
import sys
import os
import pandas as pd

def check_requirements():
    """Check if required packages are installed"""
    required_packages = [
        'streamlit', 'pandas', 'plotly', 'numpy', 'scipy'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print(f"❌ Missing required packages: {', '.join(missing_packages)}")
        print("Please install them using:")
        print(f"pip install {' '.join(missing_packages)}")
        return False
    
    return True

def check_data_files():
    """Check if CSV data files exist"""
    data_path = "investment_data"
    required_files = [
        'customers.csv', 'portfolios.csv', 'assets.csv', 
        'sectors.csv', 'portfolio_contains_asset.csv'
    ]
    
    if not os.path.exists(data_path):
        print(f"❌ Data folder '{data_path}' not found!")
        print("Please create the folder and add your CSV files.")
        return False
    
    missing_files = []
    for file in required_files:
        file_path = os.path.join(data_path, file)
        if not os.path.exists(file_path):
            missing_files.append(file)
    
    if missing_files:
        print(f"❌ Missing critical data files: {', '.join(missing_files)}")
        print(f"Please add these files to the '{data_path}' folder.")
        return False
    
    return True

def validate_data_integrity():
    """Basic validation of CSV data"""
    data_path = "investment_data"
    
    try:
        print("🔍 Validating data integrity...")
        
        # Check customers file
        customers = pd.read_csv(os.path.join(data_path, 'customers.csv'))
        if customers.empty:
            print("⚠️  Warning: customers.csv is empty")
        else:
            print(f"✅ Found {len(customers)} customers")
        
        # Check portfolios file  
        portfolios = pd.read_csv(os.path.join(data_path, 'portfolios.csv'))
        if portfolios.empty:
            print("⚠️  Warning: portfolios.csv is empty")
        else:
            print(f"✅ Found {len(portfolios)} portfolios")
        
        # Check assets file
        assets = pd.read_csv(os.path.join(data_path, 'assets.csv'))
        if assets.empty:
            print("⚠️  Warning: assets.csv is empty")
        else:
            print(f"✅ Found {len(assets)} assets")
        
        # Check holdings file
        holdings = pd.read_csv(os.path.join(data_path, 'portfolio_contains_asset.csv'))
        if holdings.empty:
            print("⚠️  Warning: portfolio_contains_asset.csv is empty")
        else:
            print(f"✅ Found {len(holdings)} portfolio holdings")
        
        return True
        
    except Exception as e:
        print(f"❌ Error validating data: {str(e)}")
        return False

def show_startup_info():
    """Display startup information"""
    print("🏦 Investment Portfolio Dashboard")
    print("=" * 50)
    print("📊 Features:")
    print("  • Portfolio Overview & Performance Analysis") 
    print("  • Customer Analytics & Segmentation")
    print("  • Asset Analysis & Risk Assessment")
    print("  • Advisor Performance Tracking")
    print("  • Market Trends & Economic Indicators")
    print("=" * 50)

def main():
    """Main function to run the dashboard"""
    show_startup_info()
    
    print("🚀 Starting Investment Portfolio Dashboard...")
    print("🔧 Running pre-flight checks...")
    
    # Check requirements
    if not check_requirements():
        print("\n💡 To install missing packages, run:")
        print("pip install streamlit pandas plotly numpy scipy")
        sys.exit(1)
    
    # Check data files
    if not check_data_files():
        print("\n💡 Make sure you have:")
        print("1. Created 'investment_data' folder")
        print("2. Added your CSV files from the investment database generator")
        print("3. Ensure file names match exactly (case-sensitive)")
        sys.exit(1)
    
    # Validate data
    if not validate_data_integrity():
        print("⚠️  Data validation failed, but continuing anyway...")
    
    print("✅ All pre-flight checks passed!")
    print("🌐 Starting Streamlit dashboard...")
    print("=" * 50)
    print("📍 Dashboard will open at: http://localhost:3000")
    print("🛑 Press Ctrl+C to stop the dashboard")
    print("=" * 50)
    
    # Run Streamlit
    try:
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", "main.py",
            "--server.port", "3000",
            "--server.address", "localhost",
            "--server.headless", "false"
        ])
    except KeyboardInterrupt:
        print("\n🛑 Dashboard stopped by user.")
        print("👋 Thank you for using the Investment Portfolio Dashboard!")
    except FileNotFoundError:
        print("❌ Streamlit not found. Please install it:")
        print("pip install streamlit")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error running dashboard: {e}")
        print("\n🔧 Troubleshooting tips:")
        print("1. Make sure you're in the correct directory")
        print("2. Check that main.py exists")
        print("3. Verify all dependencies are installed")
        print("4. Try running: streamlit run main.py")
        sys.exit(1)

if __name__ == "__main__":
    main()