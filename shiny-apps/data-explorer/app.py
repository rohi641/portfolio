from shiny import App, render, ui, reactive
import pandas as pd
import plotly.express as px
from pathlib import Path

# Load sample data
data_path = Path(__file__).parent.parent.parent / "data" / "sample_data.csv"
df = pd.read_csv(data_path) if data_path.exists() else pd.DataFrame({
    "Category": ["A", "B", "C", "D", "E"],
    "Value": [10, 20, 15, 25, 30],
    "Year": [2020, 2020, 2020, 2020, 2020]
})

# Define UI
app_ui = ui.page_fluid(
    ui.h2("Data Explorer Dashboard"),
    
    ui.layout_sidebar(
        ui.sidebar(
            ui.h3("Controls"),
            ui.input_selectize(
                "category",
                "Select Category:",
                choices=sorted(df["Category"].unique()),
                multiple=True,
                selected=sorted(df["Category"].unique())[:2]
            ),
            ui.input_numeric(
                "min_value",
                "Minimum Value:",
                value=df["Value"].min(),
                min=df["Value"].min(),
                max=df["Value"].max()
            ),
            ui.input_checkbox("show_table", "Show Data Table", value=True),
        ),
        
        ui.navset_tab(
            ui.nav(
                "Visualization",
                ui.output_plot("plot"),
                class_="p-3"
            ),
            ui.nav(
                "Data Table",
                ui.output_table("table"),
                class_="p-3"
            ),
            ui.nav(
                "Summary",
                ui.output_text("summary"),
                class_="p-3"
            ),
        )
    )
)

# Define server
def server(input, output, session):
    
    @reactive.Calc
    def filtered_data():
        """Filter data based on user inputs"""
        data = df[
            (df["Category"].isin(input.category())) &
            (df["Value"] >= input.min_value())
        ]
        return data
    
    @output
    @render.plot
    def plot():
        """Render interactive plot"""
        data = filtered_data()
        if data.empty:
            import matplotlib.pyplot as plt
            fig, ax = plt.subplots()
            ax.text(0.5, 0.5, "No data to display", ha='center', va='center')
            return fig
        
        # Using plotly for better interactivity
        import plotly.express as px
        fig = px.bar(data, x="Category", y="Value", title="Values by Category")
        return fig
    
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
        if data.empty:
            return "No data selected"
        
        summary_text = f"""
        Summary Statistics:
        - Total Records: {len(data)}
        - Sum of Values: {data['Value'].sum():.2f}
        - Average Value: {data['Value'].mean():.2f}
        - Max Value: {data['Value'].max():.2f}
        - Min Value: {data['Value'].min():.2f}
        """
        return summary_text

# Create app
app = App(app_ui, server, debug=True)
