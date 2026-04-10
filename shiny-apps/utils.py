"""
Shared utilities for Shiny applications
"""

import pandas as pd
from pathlib import Path
import logging
from typing import Optional, Dict, Any, List
from dataclasses import dataclass
import requests
from datetime import datetime, timezone


@dataclass
class DataConfig:
    """Configuration for data loading and processing"""
    base_path: Path
    default_encoding: str = 'utf-8'
    date_columns: Optional[list] = None
    numeric_columns: Optional[list] = None


class DataManager:
    """Object-oriented data management utilities"""

    def __init__(self, config: DataConfig):
        self.config = config
        self.logger = logging.getLogger(__name__)
        self._cache: Dict[str, pd.DataFrame] = {}

    def load_csv(self, filename: str, use_cache: bool = True) -> pd.DataFrame:
        """
        Load data from a CSV file with error handling and caching

        Args:
            filename: Name of the CSV file (relative to base_path)
            use_cache: Whether to use cached data if available

        Returns:
            DataFrame or empty DataFrame if file not found
        """
        cache_key = f"csv_{filename}"

        if use_cache and cache_key in self._cache:
            self.logger.info(f"Using cached data for {filename}")
            return self._cache[cache_key].copy()

        file_path = self.config.base_path / filename

        try:
            df = pd.read_csv(
                file_path,
                encoding=self.config.default_encoding
            )

            # Convert specified columns
            if self.config.date_columns:
                for col in self.config.date_columns:
                    if col in df.columns:
                        df[col] = pd.to_datetime(df[col])

            if self.config.numeric_columns:
                for col in self.config.numeric_columns:
                    if col in df.columns:
                        df[col] = pd.to_numeric(df[col], errors='coerce')

            self.logger.info(f"Loaded {len(df)} rows from {filename}")
            self._cache[cache_key] = df.copy()
            return df

        except FileNotFoundError:
            self.logger.warning(f"Data file not found: {file_path}")
            return pd.DataFrame()
        except Exception as e:
            self.logger.error(f"Error loading data from {filename}: {e}")
            return pd.DataFrame()

    def get_sample_data(self) -> pd.DataFrame:
        """Get sample data for demonstrations"""
        return pd.DataFrame({
            'Date': pd.date_range('2024-01-01', periods=100),
            'Value': list(range(100)),
            'Category': ['A', 'B', 'C'] * 33 + ['A']
        })

    def clear_cache(self):
        """Clear the data cache"""
        self._cache.clear()
        self.logger.info("Data cache cleared")

    @staticmethod
    def format_number(value: float, decimal_places: int = 2) -> str:
        """Format number as string with thousand separator"""
        return f"{value:,.{decimal_places}f}"

    @staticmethod
    def format_percent(value: float, decimal_places: int = 1) -> str:
        """Format number as percentage"""
        return f"{value:.{decimal_places}f}%"


class AnalyticsEngine:
    """Business logic for analytics calculations"""

    def __init__(self, data_manager: DataManager):
        self.data_manager = data_manager
        self.logger = logging.getLogger(__name__)

    def calculate_kpis(self, df: pd.DataFrame, config: Dict[str, Any]) -> Dict[str, Any]:
        """
        Calculate Key Performance Indicators from data

        Args:
            df: Input DataFrame
            config: Configuration dictionary with KPI definitions

        Returns:
            Dictionary of calculated KPIs
        """
        results = {}

        try:
            for kpi_name, kpi_config in config.items():
                if kpi_config.get('type') == 'sum':
                    column = kpi_config.get('column')
                    if column and column in df.columns:
                        results[kpi_name] = df[column].sum()
                elif kpi_config.get('type') == 'mean':
                    column = kpi_config.get('column')
                    if column and column in df.columns:
                        results[kpi_name] = df[column].mean()
                elif kpi_config.get('type') == 'count':
                    results[kpi_name] = len(df)
                elif kpi_config.get('type') == 'rate':
                    numerator_col = kpi_config.get('numerator')
                    denominator_col = kpi_config.get('denominator')
                    if numerator_col in df.columns and denominator_col in df.columns:
                        numerator = df[numerator_col].sum()
                        denominator = df[denominator_col].sum()
                        results[kpi_name] = (numerator / denominator * 100) if denominator > 0 else 0

            self.logger.info(f"Calculated {len(results)} KPIs")
            return results

        except Exception as e:
            self.logger.error(f"Error calculating KPIs: {e}")
            return {}

    def filter_data(self, df: pd.DataFrame, filters: Dict[str, Any]) -> pd.DataFrame:
        """
        Apply filters to DataFrame

        Args:
            df: Input DataFrame
            filters: Dictionary of filter conditions

        Returns:
            Filtered DataFrame
        """
        filtered_df = df.copy()

        try:
            for column, condition in filters.items():
                if column not in filtered_df.columns:
                    continue

                if isinstance(condition, dict):
                    if 'min' in condition:
                        filtered_df = filtered_df[filtered_df[column] >= condition['min']]
                    if 'max' in condition:
                        filtered_df = filtered_df[filtered_df[column] <= condition['max']]
                    if 'values' in condition:
                        filtered_df = filtered_df[filtered_df[column].isin(condition['values'])]
                else:
                    filtered_df = filtered_df[filtered_df[column] == condition]

            self.logger.info(f"Filtered data from {len(df)} to {len(filtered_df)} rows")
            return filtered_df

        except Exception as e:
            self.logger.error(f"Error filtering data: {e}")
            return df


@dataclass
class GitHubProject:
    """Represents a GitHub project/repository"""
    name: str
    full_name: str
    description: Optional[str]
    language: Optional[str]
    stars: int
    forks: int
    updated_at: datetime
    html_url: str
    topics: List[str]
    homepage: Optional[str] = None

    @property
    def display_name(self) -> str:
        """Get a clean display name for the project"""
        return self.name.replace('-', ' ').replace('_', ' ').title()

    @property
    def last_updated_days(self) -> int:
        """Get days since last update"""
        now = datetime.now(timezone.utc)
        updated = self.updated_at
        if updated.tzinfo is None:
            updated = updated.replace(tzinfo=timezone.utc)
        return (now - updated).days


class GitHubProjectManager:
    """Manages GitHub project fetching and caching"""

    def __init__(self, username: str, token: Optional[str] = None):
        self.username = username
        self.token = token
        self.logger = logging.getLogger(__name__)
        self._cache: Dict[str, List[GitHubProject]] = {}
        self.base_url = "https://api.github.com"

    def _get_headers(self) -> Dict[str, str]:
        """Get headers for GitHub API requests"""
        headers = {
            'Accept': 'application/vnd.github.v3+json',
            'User-Agent': 'Portfolio-Website/1.0'
        }
        if self.token:
            headers['Authorization'] = f'token {self.token}'
        return headers

    def fetch_user_repos(self, use_cache: bool = True, max_repos: int = 10) -> List[GitHubProject]:
        """
        Fetch user's public repositories from GitHub

        Args:
            use_cache: Whether to use cached data
            max_repos: Maximum number of repos to fetch (sorted by updated date)

        Returns:
            List of GitHubProject objects
        """
        cache_key = f"user_repos_{self.username}"

        if use_cache and cache_key in self._cache:
            self.logger.info(f"Using cached GitHub repos for {self.username}")
            return self._cache[cache_key]

        try:
            url = f"{self.base_url}/users/{self.username}/repos"
            params = {
                'sort': 'updated',
                'direction': 'desc',
                'per_page': max_repos,
                'type': 'public'
            }

            response = requests.get(url, headers=self._get_headers(), params=params, timeout=10)
            response.raise_for_status()

            repos_data = response.json()
            projects = []

            for repo in repos_data:
                try:
                    project = GitHubProject(
                        name=repo['name'],
                        full_name=repo['full_name'],
                        description=repo.get('description'),
                        language=repo.get('language'),
                        stars=repo.get('stargazers_count', 0),
                        forks=repo.get('forks_count', 0),
                        updated_at=datetime.fromisoformat(repo['updated_at'].replace('Z', '+00:00')),
                        html_url=repo['html_url'],
                        topics=repo.get('topics', []),
                        homepage=repo.get('homepage')
                    )
                    projects.append(project)
                except (KeyError, ValueError) as e:
                    self.logger.warning(f"Error parsing repo {repo.get('name', 'unknown')}: {e}")
                    continue

            self._cache[cache_key] = projects
            self.logger.info(f"Fetched {len(projects)} GitHub projects for {self.username}")
            return projects

        except requests.RequestException as e:
            self.logger.error(f"Error fetching GitHub repos for {self.username}: {e}")
            return []
        except Exception as e:
            self.logger.error(f"Unexpected error fetching GitHub repos: {e}")
            return []

    def get_featured_projects(self, min_stars: int = 0, languages: Optional[List[str]] = None) -> List[GitHubProject]:
        """
        Get featured projects based on criteria

        Args:
            min_stars: Minimum star count
            languages: List of programming languages to filter by

        Returns:
            Filtered list of projects
        """
        projects = self.fetch_user_repos()

        filtered = []
        for project in projects:
            if project.stars >= min_stars:
                if languages and project.language not in languages:
                    continue
                filtered.append(project)

        return filtered

    def clear_cache(self):
        """Clear the GitHub cache"""
        self._cache.clear()
        self.logger.info("GitHub cache cleared")


# Global instances for backward compatibility
_data_config = DataConfig(base_path=Path(__file__).parent.parent.parent / "data")
_data_manager = DataManager(_data_config)
_analytics_engine = AnalyticsEngine(_data_manager)

# Backward compatibility functions
def load_data(file_path: str) -> pd.DataFrame:
    """Legacy function for backward compatibility"""
    return _data_manager.load_csv(file_path)

def get_sample_data() -> pd.DataFrame:
    """Legacy function for backward compatibility"""
    return _data_manager.get_sample_data()

def format_number(value: float, decimal_places: int = 2) -> str:
    """Legacy function for backward compatibility"""
    return DataManager.format_number(value, decimal_places)

def format_percent(value: float, decimal_places: int = 1) -> str:
    """Legacy function for backward compatibility"""
    return DataManager.format_percent(value, decimal_places)
