"""
Shared utilities for Shiny applications
"""

import pandas as pd
from pathlib import Path
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def load_data(file_path: str) -> pd.DataFrame:
    """
    Load data from a CSV file with error handling
    
    Args:
        file_path: Path to the CSV file
        
    Returns:
        DataFrame or empty DataFrame if file not found
    """
    try:
        df = pd.read_csv(file_path)
        logger.info(f"Loaded {len(df)} rows from {file_path}")
        return df
    except FileNotFoundError:
        logger.warning(f"Data file not found: {file_path}")
        return pd.DataFrame()
    except Exception as e:
        logger.error(f"Error loading data: {e}")
        return pd.DataFrame()


def get_sample_data() -> pd.DataFrame:
    """Get sample data for demonstrations"""
    return pd.DataFrame({
        'Date': pd.date_range('2024-01-01', periods=100),
        'Value': range(100),
        'Category': ['A', 'B', 'C'] * 33 + ['A']
    })


def format_number(value: float, decimal_places: int = 2) -> str:
    """Format number as string with thousand separator"""
    return f"{value:,.{decimal_places}f}"


def format_percent(value: float, decimal_places: int = 1) -> str:
    """Format number as percentage"""
    return f"{value:.{decimal_places}f}%"
