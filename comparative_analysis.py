import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from data_processing import load_data, harmonize_scales, get_bridge_variables

def compare_means(df21, df23, bridge_vars):
    """
    Calculates and compares means for Teaching Excellence items.
    """
    results = []
    
    for var_name, mapping in bridge_vars.items():
        col21 = mapping['2021']
        col23 = mapping['2023']
        
        # Ensure columns exist
        if col21 not in df21.columns:
            print(f"Warning: {col21} not found in 2021 data")
            continue
        if col23 not in df23.columns:
            print(f"Warning: {col23} not found in 2023 data")
            continue
            
        mean21 = df21[col21].mean()
        std21 = df21[col21].std()
        
        mean23 = df23[col23].mean()
        std23 = df23[col23].std()
        
        results.append({
            'Variable': var_name,
            '2021 Mean': mean21,
            '2021 Std': std21,
            '2023 Mean': mean23,
            '2023 Std': std23,
            'Difference': mean23 - mean21
        })
    
    return pd.DataFrame(results)

def plot_butterfly_chart(comparison_df):
    """
    Plots a butterfly/bar chart comparing 2021 vs 2023 means.
    """
    df = comparison_df.set_index('Variable')
    
    # Plotting
    fig, ax = plt.subplots(figsize=(10, 6))
    
    y = range(len(df))
    height = 0.35
    
    # 2021 Bars (Left side) - Trick: make them negative or just offset?
    # Better: Grouped horizontal bar chart
    df[['2021 Mean', '2023 Mean']].plot(kind='barh', ax=ax, color=['skyblue', 'salmon'])
    
    ax.set_title('Teaching Excellence Perceptions: 2021 vs 2023')
    ax.set_xlabel('Mean Score (1-5)')
    ax.set_xlim(1, 5) # Likert scale usually 1-5
    plt.tight_layout()
    plt.savefig('butterfly_chart.png')
    print("Chart saved to butterfly_chart.png")

if __name__ == "__main__":
    df21, df23 = load_data()
    if df21 is not None and df23 is not None:
        df21 = harmonize_scales(df21, 2021)
        df23 = harmonize_scales(df23, 2023)
        
        bridge_vars = get_bridge_variables()
        comparison = compare_means(df21, df23, bridge_vars)
        
        print("Comparison Results:")
        print(comparison)
        
        plot_butterfly_chart(comparison)
