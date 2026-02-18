import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud
from data_processing import load_data

def generate_wordcloud(text_data, title, year):
    """
    Generates and saves a word cloud.
    """
    if text_data.empty:
        print(f"No text data for {year}")
        return

    # Join all text
    text = " ".join(text_data.dropna().astype(str).tolist())
    
    # Generate word cloud
    wordcloud = WordCloud(width=800, height=400, background_color='white').generate(text)
    
    # Plot
    plt.figure(figsize=(10, 5))
    plt.imshow(wordcloud, interpolation='bilinear')
    plt.axis('off')
    plt.title(title)
    plt.tight_layout()
    plt.savefig(f'wordcloud_{year}.png')
    print(f"Word cloud saved to wordcloud_{year}.png")

if __name__ == "__main__":
    df21, df23 = load_data()
    
    if df21 is not None:
        # 2021 Text Column: "Definition TE"
        if "Definition TE" in df21.columns:
            print("Generating 2021 Word Cloud...")
            generate_wordcloud(df21["Definition TE"], "2021 Teaching Excellence Definition", 2021)
        else:
            print("Column 'Definition TE' not found in 2021 data.")
            
    if df23 is not None:
        # 2023 Text Column: "Can you give your personal definition of Teaching Excellence?"
        col_name = "Can you give your personal definition of Teaching Excellence?"
        if col_name in df23.columns:
            print("Generating 2023 Word Cloud...")
            generate_wordcloud(df23[col_name], "2023 Teaching Excellence Definition", 2023)
        else:
            print(f"Column '{col_name}' not found in 2023 data.")
