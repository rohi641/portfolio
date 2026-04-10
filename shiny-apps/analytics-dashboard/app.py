from shiny import App, render, ui, reactive
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
from typing import Dict, Any, List, Optional
import logging

# Import OOP utilities
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))
from utils import DataManager, AnalyticsEngine, DataConfig


class AnalyticsDashboardConfig:
    """Configuration for the Analytics Dashboard"""

    def __init__(self):
        self.title = "Analytics Dashboard"
        self.subtitle = "Real-time analytics and KPI tracking"
        self.date_column = 'Date'
        self.metric_columns = ['Revenue', 'Users', 'Conversions']
        self.kpi_config = {
            'revenue': {'type': 'sum', 'column': 'Revenue'},
            'users': {'type': 'sum', 'column': 'Users'},
            'conversion_rate': {'type': 'rate', 'numerator': 'Conversions', 'denominator': 'Users'}
        }


class AnalyticsDashboardUI:
    """UI components for the Analytics Dashboard"""

    def __init__(self, config: AnalyticsDashboardConfig):
        self.config = config

    def create_sidebar(self) -> ui.sidebar:
        """Create the sidebar with controls"""
        return ui.sidebar(
            ui.h3("Date Range"),
            ui.input_date_range(
                "date_range",
                "Select Date Range:",
                start=pd.Timestamp('2024-01-01').date(),
                end=pd.Timestamp('2024-06-30').date(),
                min=pd.Timestamp('2024-01-01').date(),
                max=pd.Timestamp('2024-06-30').date()
            ),
            ui.input_checkbox_group(
                "metrics",
                "Select Metrics:",
                choices={col.lower(): col for col in self.config.metric_columns},
                selected=[col.lower() for col in self.config.metric_columns[:2]]
            ),
        )

    def create_main_content(self) -> ui.navset_card_tab:
        """Create the main content area with tabs"""
        return ui.navset_card_tab(
            ui.nav_panel(
                "KPI Summary",
                ui.layout_columns(
                    ui.value_box("Total Revenue", ui.output_text("kpi_revenue"), theme="primary"),
                    ui.value_box("Total Users", ui.output_text("kpi_users"), theme="info"),
                    ui.value_box("Conversion Rate", ui.output_text("kpi_conversion"), theme="success"),
                    cols=3
                )
            ),
            ui.nav_panel(
                "Trends",
                ui.output_plot("trend_plot")
            ),
            ui.nav_panel(
                "Metrics Comparison",
                ui.output_plot("comparison_plot")
            ),
        )

    def create_layout(self) -> ui.page_fluid:
        """Create the complete page layout"""
        return ui.page_fluid(
            ui.h1(self.config.title),
            ui.p(self.config.subtitle),
            ui.layout_sidebar(
                self.create_sidebar(),
                self.create_main_content()
            )
        )


class AnalyticsDashboardLogic:
    """Business logic for the Analytics Dashboard"""

    def __init__(self, config: AnalyticsDashboardConfig, data_manager: DataManager, analytics_engine: AnalyticsEngine):
        self.config = config
        self.data_manager = data_manager
        self.analytics_engine = analytics_engine
        self.logger = logging.getLogger(__name__)

        # Generate sample data
        self._data = self._generate_sample_data()

    def _generate_sample_data(self) -> pd.DataFrame:
        """Generate sample time-series data"""
        dates = pd.date_range(start='2024-01-01', end='2024-06-30', freq='D')
        data = pd.DataFrame({
            'Date': dates,
            'Revenue': np.cumsum(np.random.normal(100, 30, len(dates))),
            'Users': np.cumsum(np.random.normal(5, 2, len(dates))),
            'Conversions': np.cumsum(np.random.normal(10, 3, len(dates))),
            'Bounce_Rate': np.random.uniform(20, 60, len(dates))
        })
        self.logger.info(f"Generated sample data with {len(data)} rows")
        return data

    def filter_data_by_date_range(self, start_date: str, end_date: str) -> pd.DataFrame:
        """Filter data by date range"""
        try:
            start = pd.to_datetime(start_date)
            end = pd.to_datetime(end_date)
            filtered = self._data[
                (self._data[self.config.date_column] >= start) &
                (self._data[self.config.date_column] <= end)
            ]
            self.logger.info(f"Filtered data to {len(filtered)} rows for date range {start_date} to {end_date}")
            return filtered
        except Exception as e:
            self.logger.error(f"Error filtering data by date: {e}")
            return self._data

    def calculate_kpis(self, data: pd.DataFrame) -> Dict[str, Any]:
        """Calculate KPIs from filtered data"""
        return self.analytics_engine.calculate_kpis(data, self.config.kpi_config)

    def create_trend_plot(self, data: pd.DataFrame, selected_metrics: List[str]) -> go.Figure:
        """Create trend plot for selected metrics"""
        try:
            fig = go.Figure()

            metric_map = {col.lower(): col for col in self.config.metric_columns}
            colors = ['green', 'blue', 'orange']

            for i, metric_key in enumerate(selected_metrics):
                if metric_key in metric_map:
                    metric_name = metric_map[metric_key]
                    if metric_name in data.columns:
                        fig.add_trace(go.Scatter(
                            x=data[self.config.date_column],
                            y=data[metric_name],
                            mode='lines',
                            name=metric_name,
                            line=dict(color=colors[i % len(colors)])
                        ))

            fig.update_layout(
                title="Metrics Over Time",
                xaxis_title="Date",
                yaxis_title="Value",
                hovermode='x unified',
                height=500
            )

            return fig
        except Exception as e:
            self.logger.error(f"Error creating trend plot: {e}")
            # Return empty plot
            import matplotlib.pyplot as plt
            fig, ax = plt.subplots()
            ax.text(0.5, 0.5, "Error creating plot", ha='center', va='center')
            return fig

    def create_comparison_plot(self, data: pd.DataFrame, selected_metrics: List[str]) -> go.Figure:
        """Create comparison plot for current metric values"""
        try:
            metric_map = {col.lower(): col for col in self.config.metric_columns}
            metrics = []
            values = []

            for metric_key in selected_metrics:
                if metric_key in metric_map:
                    metric_name = metric_map[metric_key]
                    if metric_name in data.columns and len(data) > 0:
                        metrics.append(metric_name)
                        values.append(data[metric_name].iloc[-1])

            if not metrics:
                import matplotlib.pyplot as plt
                fig, ax = plt.subplots()
                ax.text(0.5, 0.5, "No metrics selected", ha='center', va='center')
                return fig

            fig = go.Figure(data=[
                go.Bar(x=metrics, y=values, marker_color=['green', 'blue', 'orange'][:len(metrics)])
            ])

            fig.update_layout(
                title="Current Metric Values",
                yaxis_title="Value",
                height=400
            )

            return fig
        except Exception as e:
            self.logger.error(f"Error creating comparison plot: {e}")
            import matplotlib.pyplot as plt
            fig, ax = plt.subplots()
            ax.text(0.5, 0.5, "Error creating plot", ha='center', va='center')
            return fig


class AnalyticsDashboardApp:
    """Main application class for Analytics Dashboard"""

    def __init__(self):
        # Initialize configuration and dependencies
        self.config = AnalyticsDashboardConfig()
        self.data_config = DataConfig(base_path=Path(__file__).parent.parent.parent / "data")
        self.data_manager = DataManager(self.data_config)
        self.analytics_engine = AnalyticsEngine(self.data_manager)
        self.logic = AnalyticsDashboardLogic(self.config, self.data_manager, self.analytics_engine)
        self.ui = AnalyticsDashboardUI(self.config)

        # Create the Shiny app
        self.app_ui = self.ui.create_layout()
        self.app = App(self.app_ui, self.create_server(), debug=True)

    def create_server(self):
        """Create the Shiny server function"""
        logic = self.logic  # Capture reference for closures

        def server(input, output, session):

            @reactive.Calc
            def filtered_data():
                """Reactive calculation for filtered data"""
                return logic.filter_data_by_date_range(
                    input.date_range()[0],
                    input.date_range()[1]
                )

            @output
            @render.text
            def kpi_revenue():
                data = filtered_data()
                kpis = logic.calculate_kpis(data)
                return DataManager.format_number(kpis.get('revenue', 0))

            @output
            @render.text
            def kpi_users():
                data = filtered_data()
                kpis = logic.calculate_kpis(data)
                return DataManager.format_number(kpis.get('users', 0))

            @output
            @render.text
            def kpi_conversion():
                data = filtered_data()
                kpis = logic.calculate_kpis(data)
                return DataManager.format_percent(kpis.get('conversion_rate', 0))

            @output
            @render.plot
            def trend_plot():
                data = filtered_data()
                return logic.create_trend_plot(data, input.metrics())

            @output
            @render.plot
            def comparison_plot():
                data = filtered_data()
                return logic.create_comparison_plot(data, input.metrics())

        return server


# Create and run the application
if __name__ == "__main__":
    dashboard_app = AnalyticsDashboardApp()
    dashboard_app.app.run()

# Backward compatibility: expose app variable for Shiny CLI
app = AnalyticsDashboardApp().app
