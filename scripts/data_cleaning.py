"""
Data Cleaning Script for Global Energy Analysis
================================================
This script loads the OWID energy dataset and performs data cleaning operations.

Key operations:
1. Load CSV data
2. Handle missing values
3. Filter for key columns
4. Remove rows with critical missing data
5. Export cleaned data

Author: Your Name
Date: 2025
"""

import pandas as pd
import numpy as np
import os


def load_data(file_path):
    """
    Load the energy dataset from CSV file.
    
    Args:
        file_path (str): Path to the CSV file
        
    Returns:
        pd.DataFrame: Loaded dataframe
    """
    print(f"Loading data from {file_path}...")
    try:
        df = pd.read_csv(file_path)
        print(f"✓ Data loaded successfully! Shape: {df.shape}")
        return df
    except FileNotFoundError:
        print(f"✗ Error: File not found at {file_path}")
        return None
    except Exception as e:
        print(f"✗ Error loading data: {e}")
        return None


def select_key_columns(df):
    """
    Select only the key columns needed for analysis.
    
    Args:
        df (pd.DataFrame): Original dataframe
        
    Returns:
        pd.DataFrame: Dataframe with selected columns
    """
    # Key columns for our analysis
    key_columns = [
        'country',
        'year',
        'iso_code',
        'population',
        'gdp',
        'primary_energy_consumption',
        'renewables_consumption',
        'fossil_fuel_consumption',
        'nuclear_consumption',
        'solar_consumption',
        'wind_consumption',
        'hydro_consumption',
        'biofuel_consumption',
        'coal_consumption',
        'gas_consumption',
        'oil_consumption',
        'electricity_generation',
        'renewables_electricity',
        'fossil_electricity',
        'nuclear_electricity',
        'solar_electricity',
        'wind_electricity',
        'hydro_electricity',
        'low_carbon_electricity',
        'renewable_electricity_share',
        'low_carbon_electricity_share',
        'co2',
        'co2_per_capita',
        'energy_per_capita',
        'energy_per_gdp'
    ]
    
    # Filter columns that exist in the dataframe
    available_columns = [col for col in key_columns if col in df.columns]
    
    print(f"\nSelecting {len(available_columns)} key columns from {len(df.columns)} total columns...")
    df_filtered = df[available_columns].copy()
    
    return df_filtered


def clean_data(df):
    """
    Clean the dataframe by handling missing values and filtering data.
    
    Args:
        df (pd.DataFrame): Input dataframe
        
    Returns:
        pd.DataFrame: Cleaned dataframe
    """
    print("\n" + "="*60)
    print("DATA CLEANING PROCESS")
    print("="*60)
    
    # Initial data info
    print(f"\n1. Initial data shape: {df.shape}")
    print(f"   Rows: {df.shape[0]:,} | Columns: {df.shape[1]}")
    
    # Check missing values before cleaning
    print("\n2. Missing values per column (top 10):")
    missing_before = df.isnull().sum().sort_values(ascending=False).head(10)
    for col, count in missing_before.items():
        pct = (count / len(df)) * 100
        print(f"   {col:40} {count:8,} ({pct:5.1f}%)")
    
    # Remove rows where critical columns are missing
    critical_columns = ['country', 'year']
    print(f"\n3. Removing rows with missing critical columns: {critical_columns}")
    df_cleaned = df.dropna(subset=critical_columns)
    print(f"   Rows after removing missing critical data: {len(df_cleaned):,}")
    
    # Filter for years >= 1980 (more complete data)
    print("\n4. Filtering for years >= 1980...")
    df_cleaned = df_cleaned[df_cleaned['year'] >= 1980].copy()
    print(f"   Rows after year filter: {len(df_cleaned):,}")
    
    # Remove rows where ALL numeric columns are NaN (no useful data)
    numeric_cols = df_cleaned.select_dtypes(include=[np.number]).columns
    print(f"\n5. Removing rows where all {len(numeric_cols)} numeric columns are NaN...")
    df_cleaned = df_cleaned.dropna(subset=numeric_cols, how='all')
    print(f"   Rows after removing empty rows: {len(df_cleaned):,}")
    
    # Fill remaining NaN values with 0 for numeric columns (optional approach)
    # This assumes missing = no consumption/generation for that energy type
    print("\n6. Filling remaining NaN values with 0 for numeric columns...")
    for col in numeric_cols:
        if col in df_cleaned.columns:
            df_cleaned[col].fillna(0, inplace=True)
    
    # Rename 'co2' to 'co2_emissions' for clarity
    if 'co2' in df_cleaned.columns:
        df_cleaned.rename(columns={'co2': 'co2_emissions'}, inplace=True)
        print("\n7. Renamed 'co2' column to 'co2_emissions' for clarity")
    
    # Sort by country and year
    df_cleaned = df_cleaned.sort_values(['country', 'year']).reset_index(drop=True)
    
    # Final summary
    print("\n" + "="*60)
    print("CLEANING SUMMARY")
    print("="*60)
    print(f"Original rows:     {df.shape[0]:,}")
    print(f"Cleaned rows:      {len(df_cleaned):,}")
    print(f"Rows removed:      {df.shape[0] - len(df_cleaned):,}")
    print(f"Reduction:         {((df.shape[0] - len(df_cleaned)) / df.shape[0] * 100):.1f}%")
    print(f"\nFinal shape:       {df_cleaned.shape}")
    print(f"Date range:        {df_cleaned['year'].min()} - {df_cleaned['year'].max()}")
    print(f"Number of countries: {df_cleaned['country'].nunique()}")
    print("="*60)
    
    return df_cleaned


def save_cleaned_data(df, output_path):
    """
    Save cleaned dataframe to CSV.
    
    Args:
        df (pd.DataFrame): Cleaned dataframe
        output_path (str): Path to save the CSV
    """
    print(f"\nSaving cleaned data to {output_path}...")
    try:
        df.to_csv(output_path, index=False)
        print(f"✓ Cleaned data saved successfully!")
    except Exception as e:
        print(f"✗ Error saving data: {e}")


def main():
    """
    Main function to run the data cleaning pipeline.
    """
    # Define file paths
    input_file = 'data/owid-energy-data.csv'
    output_file = 'data/owid-energy-data-cleaned.csv'
    
    # Load data
    df = load_data(input_file)
    if df is None:
        return
    
    # Select key columns
    df_filtered = select_key_columns(df)
    
    # Clean data
    df_cleaned = clean_data(df_filtered)
    
    # Save cleaned data
    save_cleaned_data(df_cleaned, output_file)
    
    print("\n✓ Data cleaning completed successfully!")
    print(f"\nYou can now use '{output_file}' for further analysis.")


if __name__ == "__main__":
    main()
