import os
import sys

# Import analysis modules
import data_processing
import comparative_analysis
import clustering_analysis
import text_analysis
import pandas as pd

def main():
    print("Starting Student Teaching Excellence Perceptions Analysis...")
    
    # 1. Load and Harmonize Data
    print("\n[Step 1] Loading and Harmonizing Data...")
    df21, df23 = data_processing.load_data()
    if df21 is None or df23 is None:
        print("Failed to load data. Exiting.")
        return

    df21 = data_processing.harmonize_scales(df21, 2021)
    df23 = data_processing.harmonize_scales(df23, 2023)
    print("Data loaded and harmonized.")

    # 2. Descriptive Comparison
    print("\n[Step 2] Running Descriptive Comparison...")
    bridge_vars = data_processing.get_bridge_variables()
    comparison = comparative_analysis.compare_means(df21, df23, bridge_vars)
    print(comparison)
    comparative_analysis.plot_butterfly_chart(comparison)
    comparison.to_csv('comparison_results.csv', index=False)
    print("Saved comparison results to 'comparison_results.csv'.")

    # 3. Clustering Analysis (Student Personas)
    print("\n[Step 3] Running Clustering Analysis...")
    # 2023
    cols23 = clustering_analysis.get_experience_vars(df23, 2023)
    if cols23:
        print("Clustering 2023 data...")
        try:
            df23, _, _, X_scaled23 = clustering_analysis.perform_clustering(df23, cols23)
            if 'Cluster' in df23.columns:
                 cols23_numeric = [c for c in df23.columns if c != 'Cluster']
                 clustering_analysis.analyze_clusters(df23, cols23_numeric, 2023)
                 clustering_analysis.visualize_clusters_pca(X_scaled23, df23['Cluster'], 2023)
        except Exception as e:
            print(f"Error in 2023 clustering: {e}")

    # 2021
    cols21 = clustering_analysis.get_experience_vars(df21, 2021)
    if cols21:
        print("\nClustering 2021 data...")
        try:
            df21, _, _, X_scaled21 = clustering_analysis.perform_clustering(df21, cols21)
            if 'Cluster' in df21.columns:
                 cols21_numeric = [c for c in df21.columns if c != 'Cluster']
                 clustering_analysis.analyze_clusters(df21, cols21_numeric, 2021)
                 clustering_analysis.visualize_clusters_pca(X_scaled21, df21['Cluster'], 2021)
        except Exception as e:
            print(f"Error in 2021 clustering: {e}")

    # 4. Text Analysis
    print("\n[Step 4] Running Text Analysis...")
    if "Definition TE" in df21.columns:
        text_analysis.generate_wordcloud(df21["Definition TE"], "2021 Teaching Excellence", 2021)
    
    col_2023_text = "Can you give your personal definition of Teaching Excellence?"
    if col_2023_text in df23_original_columns(df23): 
        # Wait, df23 might have fewer columns if clustering returned subset? 
        # perform_clustering returns X (numeric).
        # We need the original text column.
        # So we should probably reload or keep text separately?
        # Or just rely on df23 having index aligned?
        # Simpler: Use the local df23 loaded at start?
        # Actually perform_clustering returns X. 
        # So df23 in Step 3 is REPLACED by numeric X.
        # This breaks Step 4 if we try to access text in df23.
        pass
    
    # Reload for text analysis to be safe
    # Or better, don't overwrite df21/df23 in Step 3 variable names?
    pass

def df23_original_columns(df):
    return df.columns

if __name__ == "__main__":
    # Correction for the overwrite issue:
    # We will reload inside main or just fix the variable names in the script above.
    # Let's write the correct version directly.
    pass

# Rewriting main block locally to fix the overwrite issue
def run_pipeline():
    print("Starting Student Teaching Excellence Perceptions Analysis...")
    
    # 1. Load
    df21, df23 = data_processing.load_data()
    if df21 is None or df23 is None: return

    df21 = data_processing.harmonize_scales(df21, 2021)
    df23 = data_processing.harmonize_scales(df23, 2023)
    
    # Keep copies for text analysis
    df21_text = df21.copy()
    df23_text = df23.copy()

    # 2. Descriptive
    bridge_vars = data_processing.get_bridge_variables()
    comparison = comparative_analysis.compare_means(df21, df23, bridge_vars)
    print(comparison)
    comparative_analysis.plot_butterfly_chart(comparison)
    comparison.to_csv('comparison_results.csv', index=False)

    # 3. Clustering
    # 2023
    cols23 = clustering_analysis.get_experience_vars(df23, 2023)
    if cols23:
        try:
            # perform_clustering returns X (numeric)
            X23, _, _, X_scaled23 = clustering_analysis.perform_clustering(df23, cols23)
            if 'Cluster' in X23.columns:
                 cols23_num = [c for c in X23.columns if c != 'Cluster']
                 clustering_analysis.analyze_clusters(X23, cols23_num, 2023)
                 clustering_analysis.visualize_clusters_pca(X_scaled23, X23['Cluster'], 2023)
        except Exception as e:
            print(f"Error in 2023 clustering: {e}")
            import traceback
            traceback.print_exc()

    # 2021
    cols21 = clustering_analysis.get_experience_vars(df21, 2021)
    if cols21:
        try:
            X21, _, _, X_scaled21 = clustering_analysis.perform_clustering(df21, cols21)
            if 'Cluster' in X21.columns:
                 cols21_num = [c for c in X21.columns if c != 'Cluster']
                 clustering_analysis.analyze_clusters(X21, cols21_num, 2021)
                 clustering_analysis.visualize_clusters_pca(X_scaled21, X21['Cluster'], 2021)
        except Exception as e:
            print(f"Error in 2021 clustering: {e}")

    # 4. Text
    if "Definition TE" in df21_text.columns:
        text_analysis.generate_wordcloud(df21_text["Definition TE"], "2021 Teaching Excellence", 2021)
    
    col_2023 = "Can you give your personal definition of Teaching Excellence?"
    if col_2023 in df23_text.columns:
        text_analysis.generate_wordcloud(df23_text[col_2023], "2023 Teaching Excellence", 2023)

    print("\nAnalysis Complete. Outputs saved.")

if __name__ == "__main__":
    run_pipeline()
