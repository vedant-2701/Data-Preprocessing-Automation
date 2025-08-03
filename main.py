# Import necessary libraries
import pandas as pd
import numpy as np
import os
from preprocessing_agent.data_analyzer import DataAnalyzer

if __name__ == '__main__':
    # --- Example Usage ---

    # Construct a path relative to the script's location
    # This will work even if the script is run from a different directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(script_dir, 'data', 'titanic_train.csv')

    # Load the Titanic dataset
    try:
        raw_df = pd.read_csv(file_path)
        print("Successfully loaded the Titanic dataset.")
        print(f"DataFrame shape: {raw_df.shape}\n")
        
        # We need to explicitly convert the 'Age' column to a proper numerical type
        # for analysis, as it may be loaded as object due to missing values.
        # raw_df['Age'] = pd.to_numeric(raw_df['Age'], errors='coerce')

        # We will create a dummy 'Date' column for demonstration purposes.
        raw_df['date'] = pd.to_datetime(raw_df['Ticket'].str.replace(' ', '').str.replace('.', '').str.extract('(\d{6})', expand=False), format='%y%m%d', errors='coerce')

        # Instantiate the DataAnalyzer class
        analyzer = DataAnalyzer(df=raw_df, high_cardinality_threshold=100)

        # Call the analyze method to get the report
        report = analyzer.analyze()

        print(report)

        # Print the returned report
        print("\n--- Returned Analysis Report ---")
        for column_data in report:
            print(f"\nReport for column '{column_data['column_name']}':")
            for key, value in column_data.items():
                print(f"  - {key}: {value}")

    except FileNotFoundError:
        print(f"Error: The file was not found at {file_path}")
        print("Please ensure the file is in the correct 'data' directory.")
    except ImportError:
        print("Error: Could not import the DataAnalyzer class.")
        print("Please ensure you have a `__init__.py` file in the `preprocessing_agent` folder.")
