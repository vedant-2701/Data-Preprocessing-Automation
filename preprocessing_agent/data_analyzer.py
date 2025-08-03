# # Import necessary libraries
# import pandas as pd
# import numpy as np
# import os

# def analyze_data_structure(df: pd.DataFrame, high_cardinality_threshold: int = 100) -> list:
#     """
#     Analyzes the structure of a DataFrame and returns a list of dictionaries,
#     with a detailed report for each column.

#     The report for each column includes:
#     - Column name and data type.
#     - Missing value count and percentage.
#     - For numerical columns: basic statistics (mean, std, min, max, skewness).
#     - For categorical columns: number of unique values, an indicator for
#       high cardinality, and most frequent values.
#     - For datetime columns: the start and end date range, plus distribution of
#       days, months, and years.

#     Args:
#         df (pd.DataFrame): The DataFrame to analyze.
#         high_cardinality_threshold (int): The number of unique values above
#                                           which a categorical column is considered
#                                           to have high cardinality.

#     Returns:
#         list: A list of dictionaries, where each dictionary represents the
#               analysis report for a single column.
#     """
#     print("--- Starting Data Analysis ---")
    
#     total_rows = len(df)
#     analysis_report = []
    
#     for col in df.columns:
#         column_report = {
#             'column_name': col,
#             'data_type': str(df[col].dtype),
#         }
        
#         # Missing values
#         missing_count = df[col].isnull().sum()
#         missing_percent = (missing_count / total_rows) * 100
#         column_report['missing_values'] = {
#             'count': missing_count,
#             'percentage': round(missing_percent, 2)
#         }
        
#         # Detailed analysis based on data type
#         if pd.api.types.is_numeric_dtype(df[col]):
#             column_report['column_type'] = 'Numerical'
#             # Numerical stats
#             desc = df[col].describe()
#             column_report['stats'] = {
#                 'mean': round(desc['mean'], 2),
#                 'median': round(df[col].median(), 2),
#                 'std': round(desc['std'], 2),
#                 'skewness': round(df[col].skew(), 2),
#                 'min': round(desc['min'], 2),
#                 'max': round(desc['max'], 2)
#             }

#         elif pd.api.types.is_datetime64_any_dtype(df[col]):
#             column_report['column_type'] = 'Datetime'
#             # Datetime stats
#             column_report['stats'] = {
#                 'date_range': {
#                     'min': str(df[col].min()),
#                     'max': str(df[col].max())
#                 },
#                 'day_of_week_distribution': df[col].dt.day_name().value_counts().to_dict(),
#                 'most_common_month': df[col].dt.month_name().mode()[0],
#                 'most_common_year': int(df[col].dt.year.mode()[0])
#             }

#         else:
#             column_report['column_type'] = 'Categorical/Object'
#             # Categorical stats
#             unique_count = df[col].nunique()
#             column_report['stats'] = {
#                 'unique_values_count': unique_count,
#                 'is_high_cardinality': unique_count > high_cardinality_threshold,
#                 'most_frequent_values': df[col].value_counts().head(5).to_dict()
#             }
        
#         analysis_report.append(column_report)
    
#     print("--- Data Analysis Complete ---")
#     return analysis_report


# if __name__ == '__main__':
#     # --- Example Usage ---

#     # Construct a path relative to the script's location
#     # This will work even if the script is run from a different directory
#     script_dir = os.path.dirname(os.path.abspath(__file__))
#     file_path = os.path.join(script_dir, '..', 'data', 'titanic_train.csv')

#     # Load the Titanic dataset
#     try:
#         raw_df = pd.read_csv(file_path)
#         print("Successfully loaded the Titanic dataset.")
#         print(f"DataFrame shape: {raw_df.shape}\n")
        
#         # We need to explicitly convert the 'Age' column to a proper numerical type
#         # for analysis, as it may be loaded as object due to missing values.
#         # raw_df['Age'] = pd.to_numeric(raw_df['Age'], errors='coerce')

#         # We will create a dummy 'Date' column for demonstration purposes.
#         raw_df['date'] = pd.to_datetime(raw_df['Ticket'].str.replace(' ', '').str.replace('.', '').str.extract('(\d{6})', expand=False), format='%y%m%d', errors='coerce')

#         # Call the analysis function and get the report
#         report = analyze_data_structure(raw_df, high_cardinality_threshold=100)

#         print(report)

#         # Print the returned report
#         print("\n--- Returned Analysis Report ---")
#         for column_data in report:
#             print(f"\nReport for column '{column_data['column_name']}':")
#             for key, value in column_data.items():
#                 print(f"  - {key}: {value}")

#     except FileNotFoundError:
#         print(f"Error: The file was not found at {file_path}")
#         print("Please ensure the file is in the correct 'data' directory.")


# Import necessary libraries
import pandas as pd
import numpy as np

class DataAnalyzer:
    """
    A class to analyze the structure of a DataFrame and generate a detailed report.

    The report for each column includes:
    - Column name and data type.
    - Missing value count and percentage.
    - For numerical columns: basic statistics (mean, std, min, max, skewness).
    - For categorical columns: number of unique values, an indicator for
      high cardinality, and most frequent values.
    - For datetime columns: the start and end date range, plus distribution of
      days, months, and years.
    """
    def __init__(self, df: pd.DataFrame, high_cardinality_threshold: int = 100):
        """
        Initializes the DataAnalyzer with a DataFrame and a high cardinality threshold.

        Args:
            df (pd.DataFrame): The DataFrame to analyze.
            high_cardinality_threshold (int): The number of unique values above
                                              which a categorical column is considered
                                              to have high cardinality.
        """
        self.df = df
        self.high_cardinality_threshold = high_cardinality_threshold
        print("--- DataAnalyzer object created ---")

    def analyze(self) -> list:
        """
        Analyzes the DataFrame and returns a list of dictionaries,
        with a detailed report for each column.

        Returns:
            list: A list of dictionaries, where each dictionary represents the
                  analysis report for a single column.
        """
        print("--- Starting Data Analysis ---")
        
        total_rows = len(self.df)
        analysis_report = []
        
        for col in self.df.columns:
            column_report = {
                'column_name': col,
                'data_type': str(self.df[col].dtype),
            }
            
            # Missing values
            missing_count = self.df[col].isnull().sum()
            missing_percent = (missing_count / total_rows) * 100
            column_report['missing_values'] = {
                'count': missing_count,
                'percentage': round(missing_percent, 2)
            }
            
            # Detailed analysis based on data type
            if pd.api.types.is_numeric_dtype(self.df[col]):
                column_report['column_type'] = 'Numerical'
                # Numerical stats
                desc = self.df[col].describe()
                column_report['stats'] = {
                    'mean': round(desc['mean'], 2),
                    'median': round(self.df[col].median(), 2),
                    'std': round(desc['std'], 2),
                    'skewness': round(self.df[col].skew(), 2),
                    'min': round(desc['min'], 2),
                    'max': round(desc['max'], 2)
                }

            elif pd.api.types.is_datetime64_any_dtype(self.df[col]):
                column_report['column_type'] = 'Datetime'
                # Datetime stats
                column_report['stats'] = {
                    'date_range': {
                        'min': str(self.df[col].min()),
                        'max': str(self.df[col].max())
                    },
                    'day_of_week_distribution': self.df[col].dt.day_name().value_counts().to_dict(),
                    'most_common_month': self.df[col].dt.month_name().mode()[0],
                    'most_common_year': int(self.df[col].dt.year.mode()[0])
                }

            else:
                column_report['column_type'] = 'Categorical/Object'
                # Categorical stats
                unique_count = self.df[col].nunique()
                column_report['stats'] = {
                    'unique_values_count': unique_count,
                    'is_high_cardinality': unique_count > self.high_cardinality_threshold,
                    'most_frequent_values': self.df[col].value_counts().head(5).to_dict()
                }
            
            analysis_report.append(column_report)
        
        print("--- Data Analysis Complete ---")
        return analysis_report
