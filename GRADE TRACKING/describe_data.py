import pandas as pd

file_path = r"C:\PROJECTS\STATISTICAL ANALYSIS\GRADE TRACKING\extracted_cambridge_data.csv"
df = pd.read_csv(file_path)

print("DataFrame Info:")
df.info()

print("\nDataFrame Description:")
print(df.describe().to_string())