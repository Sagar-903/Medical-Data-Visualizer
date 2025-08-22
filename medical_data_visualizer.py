import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def load_and_clean_data(file_path, weight_keywords=None, height_keywords=None):
    """
    Loads the CSV file, cleans column names, and finds weight/height columns automatically.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Dataset file not found: {file_path}")

    df = pd.read_csv(file_path)
    print("Columns in CSV:", df.columns.tolist())  # Optional: check column names

    # Clean column names
    df.columns = df.columns.str.strip().str.lower().str.replace('-', '_').str.replace('(', '').str.replace(')', '')

    # Strip whitespace from string columns
    str_cols = df.select_dtypes(include='object').columns
    df[str_cols] = df[str_cols].apply(lambda x: x.str.strip())

    # Automatically detect weight and height columns
    if weight_keywords is None:
        weight_keywords = ['weight', 'weightkg', 'body_weight']
    if height_keywords is None:
        height_keywords = ['height', 'heightcm', 'stature']

    weight_col = next((col for col in df.columns if any(k in col for k in weight_keywords)), None)
    height_col = next((col for col in df.columns if any(k in col for k in height_keywords)), None)

    if weight_col is None or height_col is None:
        raise KeyError(f"Could not automatically detect weight or height columns. Found: weight={weight_col}, height={height_col}")

    # Rename to standard names
    df.rename(columns={weight_col: 'weight', height_col: 'height'}, inplace=True)

    # Convert numeric columns safely
    numeric_cols = ['weight', 'height', 'age']
    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')

    return df

def calculate_bmi(df):
    """
    Calculates BMI and adds it as a new column.
    """
    df['bmi'] = df['weight'] / ((df['height'] / 100) ** 2)
    return df

def draw_cat_plot(df, column, hue=None):
    """
    Draws a categorical plot (count plot) for a given column.
    """
    if column not in df.columns:
        raise KeyError(f"Column '{column}' does not exist in the DataFrame.")

    plt.figure(figsize=(8,6))
    sns.countplot(data=df, x=column, hue=hue)
    plt.title(f"Distribution of {column}" + (f" by {hue}" if hue else ""))
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def draw_heat_map(df, corr_columns=None):
    """
    Draws a heatmap of correlations between numeric columns.
    """
    if corr_columns is None:
        corr_columns = df.select_dtypes(include='number').columns.tolist()

    if not corr_columns:
        raise ValueError("No numeric columns found to compute correlation.")

    corr_matrix = df[corr_columns].corr()

    plt.figure(figsize=(10,8))
    sns.heatmap(corr_matrix, annot=True, fmt=".2f", cmap="coolwarm")
    plt.title("Correlation Heatmap")
    plt.tight_layout()
    plt.show()
