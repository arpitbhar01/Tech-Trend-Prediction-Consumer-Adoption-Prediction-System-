"""
AI Tech Trends Dashboard

Interactive dashboard for visualizing technology adoption trends and forecasts.
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
from datetime import datetime, timedelta
import sys

# Add src directory to path
sys.path.append(str(Path(__file__).parent / 'src'))
from data_connector import DataConnector

# Set page config
st.set_page_config(
    page_title="AI Tech Trends Dashboard",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {font-size:24px; font-weight: bold; color: #1f77b4;}
    .metric-card {padding: 15px; border-radius: 10px; background-color: #f8f9fa; margin: 10px 0;}
    .model-card {padding: 15px; border-radius: 10px; border: 1px solid #dee2e6; margin: 10px 0;}
    </style>
""", unsafe_allow_html=True)

class TechTrendsDashboard:
    def __init__(self, data_dir='data/processed'):
        """Initialize the dashboard with data connector."""
        self.connector = DataConnector(data_dir)
        self.data = None
        self.forecast = None
        
    def load_data(self):
        """Load data using the data connector."""
        try:
            self.data = self.connector.load_processed_data()
            return True
        except Exception as e:
            st.error(f"Error loading data: {e}")
            return False
    
    def get_tech_trends(self, start_date=None, end_date=None, category=None):
        """Get filtered technology trends."""
        return self.connector.get_tech_trends(start_date, end_date, category)
    
    def get_forecast(self, days=30):
        """Get forecast data."""
        self.forecast = self.connector.get_forecast_data(days)
        return self.forecast
    
    def get_tech_categories(self):
        """Get list of technology categories."""
        return self.connector.get_tech_categories()
    
    def plot_trend(self, df, forecast_df=None):
        """Plot the main trend with optional forecast."""
        fig = go.Figure()
        
        # Plot historical data
        fig.add_trace(go.Scatter(
            x=df['date'],
            y=df['value'],
            mode='lines+markers',
            name='Historical',
            line=dict(color='#1f77b4')
        ))
        
        # Plot forecast if available
        if forecast_df is not None and not forecast_df.empty:
            fig.add_trace(go.Scatter(
                x=forecast_df['date'],
                y=forecast_df['value'],
                mode='lines+markers',
                name='Forecast',
                line=dict(color='#ff7f0e', dash='dash')
            ))
            
            # Add confidence interval (example)
            upper_bound = forecast_df['value'] + 1.5
            lower_bound = forecast_df['value'] - 1.5
            
            fig.add_trace(go.Scatter(
                x=pd.concat([forecast_df['date'], forecast_df['date'][::-1]]),
                y=pd.concat([upper_bound, lower_bound[::-1]]),
                fill='toself',
                fillcolor='rgba(255, 127, 14, 0.2)',
                line=dict(width=0),
                showlegend=False,
                hoverinfo="skip"
            ))
        
        fig.update_layout(
            title='Technology Adoption Trend',
            xaxis_title='Date',
            yaxis_title='Adoption Level',
            hovermode='x unified',
            height=500,
            template='plotly_white'
        )
        
        return fig
    
    def plot_categories(self, df):
        """Plot category distribution."""
        if 'category' not in df.columns:
            return None
            
        category_avg = df.groupby('category')['value'].mean().reset_index()
        category_avg.columns = ['Category', 'Average Adoption']
        
        fig = px.bar(
            category_avg,
            x='Category',
            y='Average Adoption',
            title='Average Adoption by Technology',
            color='Category',
            color_discrete_sequence=px.colors.qualitative.Pastel
        )
        
        fig.update_layout(
            xaxis_title="",
            yaxis_title="Average Adoption Level",
            showlegend=False
        )
        
        return fig
    
    def show_metrics(self, df, forecast_df=None):
        """Display key metrics."""
        if df is None or df.empty:
            return
            
        col1, col2, col3 = st.columns(3)
        
        with col1:
            avg_adoption = df['value'].mean()
            st.markdown("<div class='metric-card'>"
                       "<h3>Avg. Adoption</h3>"
                       f"<h2>{avg_adoption:.1f}%</h2>"
                       "</div>", unsafe_allow_html=True)
        
        with col2:
            if forecast_df is not None and not forecast_df.empty:
                current = df['value'].iloc[-1]
                forecasted = forecast_df['value'].iloc[-1]
                growth = ((forecasted - current) / current) * 100
                st.markdown("<div class='metric-card'>"
                           "<h3>Forecasted Growth</h3>"
                           f"<h2>{growth:.1f}%</h2>"
                           "</div>", unsafe_allow_html=True)
        
        with col3:
            volatility = df['value'].std() / df['value'].mean() * 100
            st.markdown("<div class='metric-card'>"
                       "<h3>Volatility</h3>"
                       f"<h2>{volatility:.1f}%</h2>"
                       "</div>", unsafe_allow_html=True)

def main():
    st.title("📊 AI Tech Trends Dashboard")
    st.markdown("---")
    
    # Initialize dashboard
    dashboard = TechTrendsDashboard()
    
    # Load data
    if not dashboard.load_data():
        st.error("Failed to load data. Please check your data directory.")
        return
    
    # Get available categories
    categories = dashboard.get_tech_categories()
    
    # Sidebar
    st.sidebar.title("Settings")
    
    # Date range selection
    st.sidebar.subheader("Date Range")
    min_date = dashboard.data['date'].min().date()
    max_date = dashboard.data['date'].max().date()
    
    date_range = st.sidebar.date_input(
        "Select date range",
        value=[max_date - timedelta(days=30), max_date],
        min_value=min_date,
        max_value=max_date
    )
    
    # Technology filter
    st.sidebar.subheader("Technology Filter")
    tech_options = ["All"] + categories
    selected_tech = st.sidebar.selectbox("Select Technology", tech_options, index=0)
    
    # Forecast horizon
    forecast_days = st.sidebar.slider("Forecast Horizon (days)", 7, 90, 30)
    
    # Filter data based on selection
    try:
        filtered_data = dashboard.get_tech_trends(
            start_date=date_range[0],
            end_date=date_range[1],
            category=selected_tech if selected_tech != "All" else None
        )
        
        # Get forecast
        forecast_data = dashboard.get_forecast(forecast_days)
        
        # Main content
        st.markdown("### Technology Adoption Overview")
        st.plotly_chart(dashboard.plot_trend(filtered_data, forecast_data), use_container_width=True)
        
        # Metrics and charts
        dashboard.show_metrics(filtered_data, forecast_data)
        
        # Two columns for additional visualizations
        col1, col2 = st.columns(2)
        
        with col1:
            st.plotly_chart(
                dashboard.plot_categories(filtered_data) or st.warning("No category data available"),
                use_container_width=True
            )
        
        with col2:
            st.markdown("### Data Summary")
            st.markdown(f"""
                <div style='padding: 20px; background-color: #f8f9fa; border-radius: 10px;'>
                    <p>• <b>Time Period:</b> {date_range[0].strftime('%b %d, %Y')} to {date_range[1].strftime('%b %d, %Y')}</p>
                    <p>• <b>Data Points:</b> {len(filtered_data):,}</p>
                    <p>• <b>Technologies:</b> {', '.join(categories) if len(categories) <= 4 else f'{len(categories)} categories'}</p>
                    <p>• <b>Forecast Horizon:</b> {forecast_days} days</p>
                </div>
            """, unsafe_allow_html=True)
        
        # Raw data section
        with st.expander("View Raw Data"):
            st.dataframe(filtered_data, use_container_width=True)
        
    except Exception as e:
        st.error(f"An error occurred: {str(e)}")
    
    # Footer
    st.markdown("---")
    st.markdown("*Last updated: " + datetime.now().strftime("%Y-%m-%d %H:%M") + "*")

if __name__ == "__main__":
    main()
