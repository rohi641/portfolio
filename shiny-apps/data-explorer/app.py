from shiny import App, render, ui, reactive
import pandas as pd
import plotly.express as px
from pathlib import Path
from typing import Dict, Any, List, Optional
import logging

# Import OOP utilities
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))
from utils import DataManager, AnalyticsEngine, DataConfig


class DataExplorerConfig:
    """Configuration for the Data Explorer"""

    def __init__(self):
        self.title = "Data Explorer Dashboard"
        self.data_file = "sample_data.csv"
        self.category_column = "Category"
        self.value_column = "Value"
        self.default_categories = 2


class DataExplorerUI:
    """UI components for the Data Explorer"""

    def __init__(self, config: DataExplorerConfig, sample_data: pd.DataFrame):
        self.config = config
        self.sample_data = sample_data

    def create_sidebar(self) -> ui.sidebar:
        """Create the sidebar with controls"""
        return ui.sidebar(
            ui.h3("Controls"),
            ui.input_selectize(
                "category",
                "Select Category:",
                choices=sorted(self.sample_data[self.config.category_column].unique()),
                multiple=True,
                selected=sorted(self.sample_data[self.config.category_column].unique())[:self.config.default_categories]
            ),
            ui.input_numeric(
                "min_value",
                "Minimum Value:",
                value=int(self.sample_data[self.config.value_column].min()),
                min=int(self.sample_data[self.config.value_column].min()),
                max=int(self.sample_data[self.config.value_column].max())
            ),
            ui.input_checkbox("show_table", "Show Data Table", value=True),
        )

    def create_main_content(self) -> ui.navset_card_tab:
        """Create the main content area with tabs"""
        return ui.navset_card_tab(
            ui.nav_panel(
                "Visualization",
                ui.output_plot("plot")
            ),
            ui.nav_panel(
                "Data Table",
                ui.output_table("table")
            ),
            ui.nav_panel(
                "Summary",
                ui.output_text("summary")
            ),
        )

    def create_layout(self) -> ui.page_fluid:
        """Create the complete page layout"""
        return ui.page_fluid(
            ui.h2(self.config.title),
            ui.layout_sidebar(
                self.create_sidebar(),
                self.create_main_content()
            )
        )


class DataExplorerLogic:
    """Business logic for the Data Explorer"""

    def __init__(self, config: DataExplorerConfig, data_manager: DataManager, analytics_engine: AnalyticsEngine):
        self.config = config
        self.data_manager = data_manager
        self.analytics_engine = analytics_engine
        self.logger = logging.getLogger(__name__)

        # Load data
        self._data = self._load_data()

    def _load_data(self) -> pd.DataFrame:
        """Load data from file or generate sample data"""
        try:
            data = self.data_manager.load_csv(self.config.data_file)
            if data.empty:
                self.logger.warning(f"No data found in {self.config.data_file}, using sample data")
                data = self.data_manager.get_sample_data()
            return data
        except Exception as e:
            self.logger.error(f"Error loading data: {e}, using sample data")
            return self.data_manager.get_sample_data()

    def filter_data(self, selected_categories: List[str], min_value: float) -> pd.DataFrame:
        """Filter data based on user selections"""
        try:
            filtered = self._data[
                (self._data[self.config.category_column].isin(selected_categories)) &
                (self._data[self.config.value_column] >= min_value)
            ]
            self.logger.info(f"Filtered data to {len(filtered)} rows")
            return filtered
        except Exception as e:
            self.logger.error(f"Error filtering data: {e}")
            return pd.DataFrame()

    def create_visualization(self, data: pd.DataFrame) -> px.bar:
        """Create bar chart visualization"""
        try:
            if data.empty:
                # Return empty figure
                import plotly.graph_objects as go
                fig = go.Figure()
                fig.update_layout(
                    title="No Data to Display",
                    xaxis_title=self.config.category_column,
                    yaxis_title=self.config.value_column
                )
                return fig

            fig = px.bar(
                data,
                x=self.config.category_column,
                y=self.config.value_column,
                title=f"{self.config.value_column} by {self.config.category_column}",
                color=self.config.category_column,
                template="plotly_white"
            )

            fig.update_layout(
                showlegend=False,
                height=500
            )

            return fig
        except Exception as e:
            self.logger.error(f"Error creating visualization: {e}")
            # Return error figure
            import plotly.graph_objects as go
            fig = go.Figure()
            fig.update_layout(title="Error creating visualization")
            return fig

    def generate_summary(self, data: pd.DataFrame) -> str:
        """Generate summary statistics"""
        try:
            if data.empty:
                return "No data selected"

            summary_stats = {
                'total_records': len(data),
                'unique_categories': data[self.config.category_column].nunique(),
                'sum_values': data[self.config.value_column].sum(),
                'avg_value': data[self.config.value_column].mean(),
                'max_value': data[self.config.value_column].max(),
                'min_value': data[self.config.value_column].min()
            }

            summary_text = f"""
            Summary Statistics:
            - Total Records: {summary_stats['total_records']}
            - Unique Categories: {summary_stats['unique_categories']}
            - Sum of Values: {DataManager.format_number(summary_stats['sum_values'])}
            - Average Value: {DataManager.format_number(summary_stats['avg_value'])}
            - Maximum Value: {DataManager.format_number(summary_stats['max_value'])}
            - Minimum Value: {DataManager.format_number(summary_stats['min_value'])}
            """

            return summary_text.strip()
        except Exception as e:
            self.logger.error(f"Error generating summary: {e}")
            return "Error generating summary statistics"


class DataExplorerApp:
    """Main application class for Data Explorer"""

    def __init__(self):
        # Initialize configuration and dependencies
        self.config = DataExplorerConfig()
        self.data_config = DataConfig(base_path=Path(__file__).parent.parent.parent / "data")
        self.data_manager = DataManager(self.data_config)
        self.analytics_engine = AnalyticsEngine(self.data_manager)

        # Create sample data for UI initialization
        sample_data = self.data_manager.get_sample_data()

        # Initialize UI and logic
        self.ui = DataExplorerUI(self.config, sample_data)
        self.logic = DataExplorerLogic(self.config, self.data_manager, self.analytics_engine)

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
                return logic.filter_data(
                    input.category(),
                    input.min_value()
                )

            @output
            @render.plot
            def plot():
                """Render interactive plot"""
                data = filtered_data()
                return logic.create_visualization(data)

            @output
            @render.table
            def table():
                """Render data table"""
                return filtered_data()

            @output
            @render.text
            def summary():
                """Render summary statistics"""
                data = filtered_data()
                return logic.generate_summary(data)

        return server


# Create and run the application
if __name__ == "__main__":
    explorer_app = DataExplorerApp()
    explorer_app.app.run()

# Backward compatibility: expose app variable for Shiny CLI
app = DataExplorerApp().app
