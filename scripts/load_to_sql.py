"""
Load Data to SQL Database
==========================
This script loads the cleaned energy data into a SQLite database.

Operations:
1. Create SQLite database connection
2. Create energy_data table with appropriate schema
3. Load cleaned CSV data into the database
4. Verify data insertion
5. Create indexes for better query performance

Author: Your Name
Date: 2025
"""

import pandas as pd
from sqlalchemy import create_engine, text, inspect
import os


def create_database_engine(db_path):
    """
    Create SQLAlchemy engine for SQLite database.
    
    Args:
        db_path (str): Path to SQLite database file
        
    Returns:
        sqlalchemy.engine.Engine: Database engine
    """
    print(f"Creating database connection to: {db_path}")
    
    # Create database directory if it doesn't exist
    db_dir = os.path.dirname(db_path)
    if db_dir and not os.path.exists(db_dir):
        os.makedirs(db_dir)
        print(f"✓ Created directory: {db_dir}")
    
    # Create SQLAlchemy engine
    engine = create_engine(f'sqlite:///{db_path}')
    print(f"✓ Database engine created successfully!")
    
    return engine


def load_cleaned_data(file_path):
    """
    Load the cleaned CSV data.
    
    Args:
        file_path (str): Path to cleaned CSV file
        
    Returns:
        pd.DataFrame: Loaded dataframe
    """
    print(f"\nLoading cleaned data from: {file_path}")
    
    try:
        df = pd.read_csv(file_path)
        print(f"✓ Data loaded successfully!")
        print(f"  Shape: {df.shape}")
        print(f"  Columns: {len(df.columns)}")
        return df
    except FileNotFoundError:
        print(f"✗ Error: File not found at {file_path}")
        print(f"  Please run 'data_cleaning.py' first to create the cleaned data file.")
        return None
    except Exception as e:
        print(f"✗ Error loading data: {e}")
        return None


def insert_data_to_sql(df, engine, table_name='energy_data'):
    """
    Insert dataframe into SQL database.
    
    Args:
        df (pd.DataFrame): Dataframe to insert
        engine (sqlalchemy.engine.Engine): Database engine
        table_name (str): Name of the table to create
    """
    print(f"\n{'='*60}")
    print(f"INSERTING DATA INTO DATABASE")
    print(f"{'='*60}")
    
    print(f"\nTable name: {table_name}")
    print(f"Rows to insert: {len(df):,}")
    print(f"Columns: {len(df.columns)}")
    
    try:
        # Insert data into SQL table
        # if_exists='replace' will drop the table if it exists and create a new one
        print("\nInserting data... (this may take a moment)")
        
        df.to_sql(
            name=table_name,
            con=engine,
            if_exists='replace',  # Replace table if it exists
            index=False,           # Don't insert DataFrame index
            chunksize=1000         # Insert in chunks for better performance
        )
        
        print(f"✓ Data inserted successfully into '{table_name}' table!")
        
    except Exception as e:
        print(f"✗ Error inserting data: {e}")
        raise


def create_indexes(engine, table_name='energy_data'):
    """
    Create indexes on the database table for better query performance.
    
    Args:
        engine (sqlalchemy.engine.Engine): Database engine
        table_name (str): Name of the table
    """
    print(f"\n{'='*60}")
    print(f"CREATING INDEXES FOR PERFORMANCE")
    print(f"{'='*60}")
    
    indexes = [
        f"CREATE INDEX IF NOT EXISTS idx_country ON {table_name}(country)",
        f"CREATE INDEX IF NOT EXISTS idx_year ON {table_name}(year)",
        f"CREATE INDEX IF NOT EXISTS idx_country_year ON {table_name}(country, year)"
    ]
    
    try:
        with engine.connect() as conn:
            for idx_sql in indexes:
                conn.execute(text(idx_sql))
                print(f"✓ Created index: {idx_sql.split('idx_')[1].split(' ON')[0]}")
            conn.commit()
        
        print("\n✓ All indexes created successfully!")
        
    except Exception as e:
        print(f"✗ Error creating indexes: {e}")


def verify_data(engine, table_name='energy_data'):
    """
    Verify that data was inserted correctly.
    
    Args:
        engine (sqlalchemy.engine.Engine): Database engine
        table_name (str): Name of the table to verify
    """
    print(f"\n{'='*60}")
    print(f"VERIFYING DATA INSERTION")
    print(f"{'='*60}")
    
    try:
        with engine.connect() as conn:
            # Count total rows
            result = conn.execute(text(f"SELECT COUNT(*) as count FROM {table_name}"))
            row_count = result.fetchone()[0]
            print(f"\n✓ Total rows in database: {row_count:,}")
            
            # Get column names
            inspector = inspect(engine)
            columns = inspector.get_columns(table_name)
            print(f"✓ Total columns: {len(columns)}")
            
            # Show sample data
            print(f"\n{'='*60}")
            print("SAMPLE DATA (First 5 rows)")
            print(f"{'='*60}")
            result = conn.execute(text(f"SELECT * FROM {table_name} LIMIT 5"))
            sample_df = pd.DataFrame(result.fetchall(), columns=result.keys())
            print(sample_df.to_string(index=False))
            
            # Show year range
            result = conn.execute(text(f"SELECT MIN(year) as min_year, MAX(year) as max_year FROM {table_name}"))
            year_range = result.fetchone()
            print(f"\n✓ Year range: {year_range[0]} - {year_range[1]}")
            
            # Show number of unique countries
            result = conn.execute(text(f"SELECT COUNT(DISTINCT country) as country_count FROM {table_name}"))
            country_count = result.fetchone()[0]
            print(f"✓ Number of unique countries: {country_count}")
            
    except Exception as e:
        print(f"✗ Error verifying data: {e}")


def main():
    """
    Main function to run the data loading pipeline.
    """
    # Configuration
    cleaned_data_path = 'data/owid-energy-data-cleaned.csv'
    database_path = 'database/energy.db'
    table_name = 'energy_data'
    
    print("="*60)
    print("GLOBAL ENERGY DATABASE CREATION")
    print("="*60)
    
    # Step 1: Create database engine
    engine = create_database_engine(database_path)
    
    # Step 2: Load cleaned data
    df = load_cleaned_data(cleaned_data_path)
    if df is None:
        return
    
    # Step 3: Insert data into database
    insert_data_to_sql(df, engine, table_name)
    
    # Step 4: Create indexes
    create_indexes(engine, table_name)
    
    # Step 5: Verify data insertion
    verify_data(engine, table_name)
    
    # Final message
    print(f"\n{'='*60}")
    print("✓ DATABASE SETUP COMPLETED SUCCESSFULLY!")
    print(f"{'='*60}")
    print(f"\nDatabase location: {database_path}")
    print(f"Table name: {table_name}")
    print(f"\nYou can now run SQL queries against this database!")


if __name__ == "__main__":
    main()
