import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from data_processing import load_data, harmonize_scales

def get_experience_vars(df, year):
    """
    Returns columns related to Student Experience.
    """
    if year == 2021:
        # Based on file description, vars are columns 20 to 43 (approx)
        # Or look for specific names
        # "Online lectures", "On campus lectures", ...
        # Based on view_file of 2021_data.csv lines 1
        # 'Online lectures', 'On campus lectures', 'Laboratories', 'Tutorials', 'Academic support', ...
        # Note: 'Academic support' appears twice. First is TE, second is SE?
        # Let's target specific names if possible.
        # Columns 20-43 in 2021 csv seem to be SE.
        # Let's list known ones from file desc:
        potential_cols = [
            'Online lectures', 'On campus lectures', 'Laboratories', 'Tutorials', 'Academic support',
            'Hub, library...', 'IT facilities', 'Class representatives', 'Student support services', 
            'Peer support', 'Lecture material, textbooks...', 'Pre exam advice', 'Post exam feedback',
            'Advice on coursework', 'Feedback on coursework', 'Support during practicals', 
            'Feedback on practicals', 'Small group workshops tutorials', 'Research seminars',
            'Team project', 'Engagement with postgraduate students', 'Opportunities to meet statisticians',
            'Careers support', 'Learning environment'
        ]
        # Filter existing columns
        cols = [c for c in potential_cols if c in df.columns]
        # Handle "Academic support" duplicate?? Pandas renames duplicates.
        # If the second 'Academic support' is the SE one...
        # We can check index location or try to find 'Academic support.1'
        if 'Academic support.1' in df.columns:
            cols.append('Academic support.1')
        elif 'Academic support' in df.columns and 'Academic support' not in cols:
             # Identify which one is which. 
             # Usually distinct due to surrounding cols.
             cols.append('Academic support')
        return cols

    elif year == 2023:
        # Columns starting with "What impact do the following have on your "Student Experience"?"
        cols = [c for c in df.columns if 'Student Experience' in c]
        return cols
    
    return []

def perform_clustering(df, cols, n_clusters=3):
    """
    Performs KMeans clustering.
    """
    # 1. Select data
    X = df[cols].copy()
    
    # Ensure numeric
    # Coerce all to numeric, errors='coerce' turns non-numeric to NaN
    X = X.apply(pd.to_numeric, errors='coerce')
    
    # Drop columns that are all NaN (totally non-numeric)
    X = X.dropna(axis=1, how='all')
    
    if X.empty:
        print("No numeric data for clustering.")
        return df, None, None, None

    # 2. Impute missing values (median)
    # If a column is all NaN, it's already dropped.
    # If a row has NaNs, fill with median of that column.
    X = X.fillna(X.median())
    
    # If still NaNs (e.g. median is NaN because all empty?), drop rows?
    # X.median() should be fine if at least one value exists.
    # Double check for remaining NaNs
    if X.isnull().values.any():
        print("Warning: NaNs remain after median imputation. Filling with 0.")
        X = X.fillna(0)
    
    # 3. Standardize
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    # 4. KMeans
    kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
    clusters = kmeans.fit_predict(X_scaled)
    
    # 5. Add to X (which is numeric)
    X['Cluster'] = clusters
    
    return X, kmeans, scaler, X_scaled

def analyze_clusters(df, cols, year):
    """
    Prints cluster centers and characteristics.
    """
    # Group by cluster and calculate mean of original variables
    cluster_means = df.groupby('Cluster')[cols].mean()
    print(f"\n--- {year} Cluster Analysis ---")
    print(cluster_means.T)
    
    # Visualize centers (Heatmap)
    plt.figure(figsize=(12, 8))
    sns.heatmap(cluster_means.T, cmap='RdYlGn', annot=True, fmt=".2f")
    plt.title(f'{year} Cluster Centers (Original Scale 1-5)')
    plt.tight_layout()
    plt.savefig(f'cluster_heatmap_{year}.png')
    print(f"Heatmap saved to cluster_heatmap_{year}.png")
    
    return cluster_means

def visualize_clusters_pca(X_scaled, clusters, year):
    """
    Visualizes clusters using PCA (2D).
    """
    pca = PCA(n_components=2)
    components = pca.fit_transform(X_scaled)
    
    plt.figure(figsize=(8, 6))
    sns.scatterplot(x=components[:,0], y=components[:,1], hue=clusters, palette='viridis', s=100)
    plt.title(f'{year} Clusters (PCA Projection)')
    plt.xlabel('PC1')
    plt.ylabel('PC2')
    plt.legend(title='Cluster')
    plt.tight_layout()
    plt.savefig(f'cluster_pca_{year}.png')
    print(f"PCA plot saved to cluster_pca_{year}.png")

if __name__ == "__main__":
    df21, df23 = load_data()
    
    if df21 is not None and df23 is not None:
        # Harmonize
        df21 = harmonize_scales(df21, 2021)
        df23 = harmonize_scales(df23, 2023)
        
        # 2023 Analysis
        cols23 = get_experience_vars(df23, 2023)
        if cols23:
            print(f"Clustering 2023 with {len(cols23)} variables...")
            print("Sample Column Head:")
            print(df23[cols23[0]].head())
            print("Dtype:", df23[cols23[0]].dtype)
            
            df23, _, _, X_scaled23 = perform_clustering(df23, cols23, n_clusters=3)
            # Check if df23 is valid (not original df returned on error)
            if 'Cluster' in df23.columns:
                 # Update cols to only those that survived formatting
                 cols23_numeric = [c for c in df23.columns if c != 'Cluster']
                 analyze_clusters(df23, cols23_numeric, 2023)
                 visualize_clusters_pca(X_scaled23, df23['Cluster'], 2023)
            else:
                 print("Clustering 2023 failed to produce clusters.")
        else:
            print("No 2023 Student Experience variables found.")

        # 2021 Analysis
        cols21 = get_experience_vars(df21, 2021)
        if cols21:
             print(f"Clustering 2021 with {len(cols21)} variables...")
             df21, _, _, X_scaled21 = perform_clustering(df21, cols21, n_clusters=3)
             
             if 'Cluster' in df21.columns:
                 cols21_numeric = [c for c in df21.columns if c != 'Cluster']
                 analyze_clusters(df21, cols21_numeric, 2021)
                 visualize_clusters_pca(X_scaled21, df21['Cluster'], 2021)
             else:
                 print("Clustering 2021 failed.")
        else:
             print("No 2021 Student Experience variables found.")
