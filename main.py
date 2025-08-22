from medical_data_visualizer import load_and_clean_data, calculate_bmi, draw_cat_plot, draw_heat_map

# --- Step 1: Load and clean the data ---
file_path = "medical_data.csv"  # CSV file should be in the same folder
df = load_and_clean_data(file_path)

# --- Step 2: Calculate BMI ---
df = calculate_bmi(df)

# --- Step 3: Draw plots ---

# 3a. Distribution of age
if 'age' in df.columns:
    draw_cat_plot(df, column='age')

# 3b. BMI distribution by sex (if 'sex' column exists)
if 'sex' in df.columns and 'bmi' in df.columns:
    draw_cat_plot(df, column='bmi', hue='sex')

# 3c. Correlation heatmap of numeric columns
draw_heat_map(df)
