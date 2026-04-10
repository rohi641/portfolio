from shiny import App, render, ui, reactive
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import plotly.express as px
import plotly.graph_objects as go

# Generate sample time-series data
dates = pd.date_range(start='2024-01-01', end='2024-06-30', freq='D')
data = pd.DataFrame({
    'Date': dates,
    'Revenue': np.cumsum(np.random.normal(100, 30, len(dates))),
    'Users': np.cumsum(np.random.normal(5, 2, len(dates))),
    'Conversions': np.cumsum(np.random.normal(10, 3, len(dates))),
    'Bounce_Rate': np.random.uniform(20, 60, len(dates))
})

# Define UI
app_ui = ui.page_fluid(
    ui.h1("Analytics Dashboard"),
    ui.p("Real-time analytics and KPI tracking"),
    
    ui.layout_sidebar(
        ui.sidebar(
            ui.h3("Date Range"),
            ui.input_date_range(
                "date_range",
                "Select Date Range:",
                start=data['Date'].min().date(),
                end=data['Date'].max().date(),
                min=data['Date'].min().date(),
                max=data['Date'].max().date()
            ),
            ui.input_checkbox_group(
                "metrics",
                "Select Metrics:",
                choices={"revenue": "Revenue", "users": "Users", "conversions": "Conversions"},
                selected=["revenue", "users"]
            ),
        ),
        
        ui.navset_tab(
            ui.nav(
                "KPI Summary",
                ui.layout_columns(
                    ui.value_box("Total Revenue", ui.output_text("kpi_revenue"), theme="primary"),
                    ui.value_box("Total Users", ui.output_text("kpi_users"), theme="info"),
                    ui.value_box("Conversion Rate", ui.output_text("kpi_conversion"), theme="success"),
                    cols=3
                ),
                class_="p-3"
            ),
            ui.nav(
                "Trends",
                ui.output_plot("trend_plot"),
                class_="p-3"
            ),
            ui.nav(
                "Metrics Comparison",
                ui.output_plot("comparison_plot"),
                class_="p-3"
            ),
        )
    )
)

# Define server
def server(input, output, session):
    
    @reactive.Calc
    def filtered_data():
        """Filter data by date range"""
        start_date = pd.to_datetime(input.date_range()[0])
        end_date = pd.to_datetime(input.date_range()[1])
        
        return data[
            (data['Date'] >= start_date) &
            (data['Date'] <= end_date)
        ]
    
    @output
    @render.text
    def kpi_revenue():
        df = filtered_data()
        return f"${df['Revenue'].iloc[-1]:,.0f}" if len(df) > 0 else "$0"
    
    @output
    @render.text
    def kpi_users():
        df = filtered_data()
        return f"{df['Users'].iloc[-1]:,.0f}" if len(df) > 0 else "0"
    
    @output
    @render.text
    def kpi_conversion():
        df = filtered_data()
        if len(df) > 0:
            rate = (df['Conversions'].sum() / df['Users'].sum() * 100) if df['Users'].sum() > 0 else 0
            return f"{rate:.1f}%"
        return "0%"
    
    @output
    @render.plot
    def trend_plot():
        """Plot trends over time"""
        df = filtered_data()
        if df.empty:
            import matplotlib.pyplot as plt
            fig, ax = plt.subplots()
            ax.text(0.5, 0.5, "No data in selected range", ha='center', va='center')
            return fig
        
        # Create multi-axis plot
        fig = go.Figure()
        
        if "revenue" in input.metrics():
            fig.add_trace(go.Scatter(
                x=df['Date'], y=df['Revenue'],
                mode='lines', name='Revenue',
                line=dict(color='green')
            ))
        
        if "users" in input.metrics():
            fig.add_trace(go.Scatter(
                x=df['Date'], y=df['Users'],
                mode='lines', name='Users',
                line=dict(color='blue')
            ))
        
        if "conversions" in input.metrics():
            fig.add_trace(go.Scatter(
                x=df['Date'], y=df['Conversions'],
                mode='lines', name='Conversions',
                line=dict(color='orange')
            ))
        
        fig.update_layout(
            title="Metrics Over Time",
            xaxis_title="Date",
            yaxis_title="Value",
            hovermode='x unified',
            height=500
        )
        
        return fig
    
    @output
    @render.plot
    def comparison_plot():
        """Compare metrics"""
        df = filtered_data()
        if df.empty:
            import matplotlib.pyplot as plt
            fig, ax = plt.subplots()
            ax.text(0.5, 0.5, "No data in selected range", ha='center', va='center')
            return fig
        
        selected_metrics = []
        if "revenue" in input.metrics():
            selected_metrics.append(('Revenue', df['Revenue'].iloc[-1]))
        if "users" in input.metrics():
            selected_metrics.append(('Users', df['Users'].iloc[-1]))
        if "conversions" in input.metrics():
            selected_metrics.append(('Conversions', df['Conversions'].iloc[-1]))
        
        if not selected_metrics:
            import matplotlib.pyplot as plt
            fig, ax = plt.subplots()
            ax.text(0.5, 0.5, "No metrics selected", ha='center', va='center')
            return fig
        
        metrics, values = zip(*selected_metrics)
        
        fig = go.Figure(data=[
            go.Bar(x=metrics, y=values, marker_color=['green', 'blue', 'orange'][:len(metrics)])
        ])
        
        fig.update_layout(
            title="Current Metric Values",
            yaxis_title="Value",
            height=400
        )
        
        return fig

# Create app
app = App(app_ui, server, debug=True)
