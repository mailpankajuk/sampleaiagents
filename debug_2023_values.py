import pandas as pd
from data_processing import load_data
from clustering_analysis import get_experience_vars

if __name__ == "__main__":
    df21, df23 = load_data()
    cols = get_experience_vars(df23, 2023)
    
    print(f"Found {len(cols)} experience columns.")
    if cols:
        col = cols[0]
        print(f"Inspecting column: {col}")
        print("Unique values (repr):")
        unique_vals = df23[col].unique()
        for v in unique_vals:
            print(repr(v))
            
        # Check mapping manually
        scale_map = {
            'Irrelevant': 1, 'Not so important': 2, 'Neutral': 3, 'Important': 4, 'Essential': 5,
            '1': 1, '2': 2, '3': 3, '4': 4, '5': 5
        }
        
        print("\nChecking intersection:")
        stripped_vals = [str(v).strip() for v in unique_vals if pd.notna(v)]
        print("Stripped values:", stripped_vals)
        intersection = set(stripped_vals).intersection(scale_map.keys())
        print("Intersection with map keys:", intersection)
        
        print("\nTesting harmonization logic on this column:")
        # Simulate data_processing logic
        s = df23[col].copy()
        s = s.astype(str).str.strip()
        mapped = s.map(scale_map)
        print("Mapped head:")
        print(mapped.head())
        print("Mapped unique:", mapped.unique())
