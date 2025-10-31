import pandas as pd

# Define the path to your CSV file
output_csv_file_path = r'C:\PROJECTS\STATISTICAL ANALYSIS\GRADE TRACKING\extracted_cambridge_data.csv'

try:
    # Read the extracted CSV file into a pandas DataFrame
    df_extracted = pd.read_csv(output_csv_file_path)

    # Define the years to retain
    years_to_retain = [2021.0, 2022.0, 2023.0, 2024.0, 2025.0]

    # Filter the DataFrame to only include the specified years
    df_filtered = df_extracted[df_extracted['Year'].isin(years_to_retain)].copy()

    # Save the filtered DataFrame back to the same CSV file
    df_filtered.to_csv(output_csv_file_path, index=False)

    print(f"Successfully filtered data for years {years_to_retain} and saved to '{output_csv_file_path}'")
    print("First 5 rows of the filtered DataFrame:")
    print(df_filtered.head())
    print("Last 5 rows of the filtered DataFrame:")
    print(df_filtered.tail())

except FileNotFoundError:
    print(f"Error: The file '{output_csv_file_path}' was not found.")
except KeyError as e:
    print(f"Error: The 'Year' column was not found: {e}")
except Exception as e:
    print(f"An error occurred: {e}")