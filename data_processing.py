import pandas as pd
import numpy as np

def load_data():
    """
    Loads the 2021 and 2023 datasets.
    """
    try:
        df_2021 = pd.read_csv('2021_data.csv')
        df_2023 = pd.read_csv('2023_data.csv')
        # 2023 data has metadata rows. Data starts at index 2.
        df_2023 = df_2023.iloc[2:].reset_index(drop=True)
        
        print("Data loaded successfully.")
        return df_2021, df_2023
    except FileNotFoundError as e:
        print(f"Error loading data: {e}")
        return None, None

def harmonize_scales(df, year):
    """
    Converts Likert scales to numeric (1-5).
    """
    if year == 2021:
        scale_map = {
            'Not at all useful': 1, 'Slightly useful': 2, 'Moderately useful': 3, 'Very useful': 4, 'Extremely useful': 5,
            'Highly negative': 1, 'Moderately negative': 2, 'Neutral': 3, 'Moderately positive': 4, 'Highly positive': 5,
            'Worst property': 1, 'Bad property': 2, 'Good property': 4, 'Best property': 5,
            '1': 1, '2': 2, '3': 3, '4': 4, '5': 5
        }
    elif year == 2023:
        scale_map = {
            'Irrelevant': 1, 'Not so important': 2, 'Neutral': 3, 'Important': 4, 'Essential': 5,
            '1': 1, '2': 2, '3': 3, '4': 4, '5': 5
        }
    
    # Apply mapping
    for col in df.select_dtypes(include='object').columns:
        # Strip whitespace first
        df[col] = df[col].astype(str).str.strip()
        
        # Check if column has values in the map keys
        unique_vals = set(df[col].dropna().unique())
        
        
        if unique_vals.intersection(scale_map.keys()):
             # Valid Likert column found
             df[col] = df[col].map(scale_map)
             df[col] = pd.to_numeric(df[col], errors='coerce')

    return df

def get_bridge_variables():
    """
    Returns a dictionary mapping harmonized variable names to their column names in 2021 and 2023.
    """
    bridge_vars = {
        'Clarity of lecture content': {
            '2021': 'Clarity of lecture content', 
            '2023': 'How would you rate the following in terms of Teaching Excellence? - Clarity of lecture content'
        },
        'Personality of lecturer': {
            '2021': 'Personality of the teacher', 
            '2023': 'How would you rate the following in terms of Teaching Excellence? - Personality of the lecturer'
        },
        'Academic support': {
            '2021': 'Academic support', # Note: verify if this is the TE one (first occurrence)
            '2023': 'How would you rate the following in terms of Teaching Excellence? - Academic support from lecturers'
        },
        'Advice for exams': {
            '2021': 'Advice for exams', # 'Advice for coursework or exams' might be 'Advice for exams' in actual csv
            '2023': 'How would you rate the following in terms of Teaching Excellence? - Advice for coursework or exams'
        },
        'Team projects': {
            '2021': 'Team project', 
            '2023': 'How would you rate the following in terms of Teaching Excellence? - Includes team projects [group work]'
        },
         'Problem Based Learning': {
            '2021': 'Problem based learning', 
            '2023': 'How would you rate the following in terms of Teaching Excellence? - Includes Problem-Based Learning [PBL]'
        }
    }
    return bridge_vars

if __name__ == "__main__":
    df21, df23 = load_data()
    if df21 is not None:
        print("2021 Columns:", df21.columns.tolist())
        # Handle duplicate columns in 2021 if pandas didn't deduplicate uniquely enough
        # Pandas usually does 'Col', 'Col.1'
        
        df21_clean = harmonize_scales(df21, 2021)
        print("2021 Data Head (Harmonized):")
        print(df21_clean[['Clarity of lecture content', 'Personality of the teacher']].head())
        
    if df23 is not None:
        # print("2023 Columns:", df23.columns.tolist())
        df23_clean = harmonize_scales(df23, 2023)
        print("2023 Data Head (Harmonized):")
        target_col = 'How would you rate the following in terms of Teaching Excellence? - Clarity of lecture content'
        if target_col in df23_clean.columns:
            print(df23_clean[[target_col]].head())
        else:
            print(f"Column '{target_col}' not found in 2023 data.")
