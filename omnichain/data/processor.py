import pandas as pd
from typing import List, Dict
from omnichain.core.models import Product
import logging

logger = logging.getLogger(__name__)

class DataProcessor:
    @staticmethod
    def process_inventory_data(data: List[Dict]) -> pd.DataFrame:
        """Converts raw inventory list to a Pandas DataFrame for analysis."""
        logger.info(f"Processing inventory data for {len(data)} items")
        df = pd.DataFrame(data)
        if not df.empty and 'weight' in df.columns:
            df['weight_kg'] = df['weight'] * 0.453592  # Example: conversion from lbs to kg
        return df

    @staticmethod
    def validate_skus(df: pd.DataFrame) -> bool:
        """Validates that all products have a valid SKU format."""
        if df.empty:
            return True
        return df['sku'].str.match(r'^[A-Z0-9-]+$').all()

    @staticmethod
    def summarize_stock(df: pd.DataFrame) -> Dict[str, float]:
        """Returns summary statistics of the stock."""
        if df.empty:
            return {}
        return {
            "total_count": len(df),
            "total_weight": df['weight'].sum() if 'weight' in df.columns else 0.0,
            "avg_weight": df['weight'].mean() if 'weight' in df.columns else 0.0
        }
