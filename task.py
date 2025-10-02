import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load the dataset
# The fix: Precede the string with 'r' to treat backslashes literally.
df = pd.read_csv(r"C:\Users\binsi\OneDrive\Desktop\Project\skillcraft Technology\indian population new.csv")
# --- Data Cleaning ---

# 1. Clean 'Population' (Remove commas, convert to numeric)
df['Population'] = df['Population'].str.replace(',', '', regex=False)
df['Population'] = pd.to_numeric(df['Population'], errors='coerce')

# 2. Clean '% Increase in Population' (Remove '%', convert to numeric)
df['% Increase in Population'] = df['% Increase in Population'].str.replace('%', '', regex=False)
df['% Increase in Population'] = pd.to_numeric(df['% Increase in Population'], errors='coerce')

# 3. Clean 'Urban Population % of Total Population' (Replace 'Null', convert to numeric)
df['Urban Population % of Total Population'] = df['Urban Population % of Total Population'].replace('Null', np.nan)
df['Urban Population % of Total Population'] = pd.to_numeric(df['Urban Population % of Total Population'], errors='coerce')

# Define the columns needed for all plots and drop any remaining rows with missing data (NaN)
plotting_cols = [
    'Year', 'Population', 'Life Expectancy', 'Infant Mortality Rate',
    'Birth Rate', 'Fertility Rate', 'Death Rate', 'Population Density',
    'Net Migration Rate', '% Increase in Population', 'Urban Population % of Total Population'
]
df_cleaned_all = df[plotting_cols].dropna()

# --- 10 Charts Generation ---

# 1. Line Chart: 'Population' vs 'Year'
plt.figure(figsize=(12, 6))
plt.plot(df_cleaned_all['Year'], df_cleaned_all['Population'] / 1e9, marker='o')
plt.xlabel('Year')
plt.ylabel('Population (in Billions)')
plt.title('Chart 1: Indian Population Over the Years (Line Chart)')
plt.grid(True)
plt.savefig('chart_1_population_line.png')
plt.close()

# 2. Bar Chart: 'Infant Mortality Rate' vs 'Year'
plt.figure(figsize=(12, 6))
plt.bar(df_cleaned_all['Year'], df_cleaned_all['Infant Mortality Rate'], color='skyblue')
plt.xlabel('Year')
plt.ylabel('Infant Mortality Rate (per 1,000 live births)')
plt.title('Chart 2: Infant Mortality Rate Over the Years (Bar Chart)')
plt.xticks(df_cleaned_all['Year'][::5], rotation=45, ha='right')
plt.grid(axis='y')
plt.tight_layout()
plt.savefig('chart_2_infant_mortality_bar.png')
plt.close()

# 3. Histogram: 'Birth Rate' distribution
plt.figure(figsize=(8, 6))
plt.hist(df_cleaned_all['Birth Rate'], bins=10, edgecolor='black', alpha=0.7)
plt.xlabel('Birth Rate (per 1,000 people)')
plt.ylabel('Frequency (Number of Years)')
plt.title('Chart 3: Distribution of Birth Rate (Histogram)')
plt.grid(axis='y', alpha=0.5)
plt.tight_layout()
plt.savefig('chart_3_birth_rate_histogram.png')
plt.close()

# 4. Scatter Plot: 'Fertility Rate' vs 'Life Expectancy'
plt.figure(figsize=(8, 6))
plt.scatter(df_cleaned_all['Life Expectancy'], df_cleaned_all['Fertility Rate'], color='green', alpha=0.8)
plt.xlabel('Life Expectancy (in years)')
plt.ylabel('Fertility Rate (births per woman)')
plt.title('Chart 4: Fertility Rate vs Life Expectancy (Scatter Plot)')
plt.grid(True)
plt.tight_layout()
plt.savefig('chart_4_fertility_vs_life_expectancy_scatter.png')
plt.close()

# 5. Area Chart: 'Urban Population % of Total Population' vs 'Year'
plt.figure(figsize=(12, 6))
plt.fill_between(df_cleaned_all['Year'], df_cleaned_all['Urban Population % of Total Population'], color='purple', alpha=0.5)
plt.plot(df_cleaned_all['Year'], df_cleaned_all['Urban Population % of Total Population'], color='purple', alpha=0.8)
plt.xlabel('Year')
plt.ylabel('Urban Population %')
plt.title('Chart 5: Urban Population Percentage Over Time (Area Chart)')
plt.xticks(df_cleaned_all['Year'][::5], rotation=45, ha='right')
plt.grid(axis='y')
plt.tight_layout()
plt.savefig('chart_5_urban_population_area.png')
plt.close()

# 6. Bar Chart (Sorted): Top 10 years by '% Increase in Population'
top_10_pop_inc = df_cleaned_all.sort_values(by='% Increase in Population', ascending=False).head(10)
plt.figure(figsize=(10, 6))
plt.bar(top_10_pop_inc['Year'].astype(str), top_10_pop_inc['% Increase in Population'], color='salmon')
plt.xlabel('Year')
plt.ylabel('% Increase in Population')
plt.title('Chart 6: Top 10 Years by Population Increase Percentage (Bar Chart)')
plt.xticks(rotation=45, ha='right')
plt.grid(axis='y')
plt.tight_layout()
plt.savefig('chart_6_top_10_pop_increase_bar.png')
plt.close()

# 7. Line Chart: 'Death Rate' vs 'Year'
plt.figure(figsize=(12, 6))
plt.plot(df_cleaned_all['Year'], df_cleaned_all['Death Rate'], color='red', marker='s')
plt.xlabel('Year')
plt.ylabel('Death Rate (per 1,000 people)')
plt.title('Chart 7: Death Rate Over the Years (Line Chart)')
plt.xticks(df_cleaned_all['Year'][::5], rotation=45, ha='right')
plt.grid(True)
plt.tight_layout()
plt.savefig('chart_7_death_rate_line.png')
plt.close()

# 8. Histogram: 'Population Density' distribution
plt.figure(figsize=(8, 6))
plt.hist(df_cleaned_all['Population Density'], bins=10, color='teal', edgecolor='black', alpha=0.7)
plt.xlabel('Population Density (people per sq km)')
plt.ylabel('Frequency (Number of Years)')
plt.title('Chart 8: Distribution of Population Density (Histogram)')
plt.grid(axis='y', alpha=0.5)
plt.tight_layout()
plt.savefig('chart_8_pop_density_histogram.png')
plt.close()

# 9. Scatter Plot: 'Infant Mortality Rate' vs 'Death Rate'
plt.figure(figsize=(8, 6))
plt.scatter(df_cleaned_all['Death Rate'], df_cleaned_all['Infant Mortality Rate'], color='darkorange', alpha=0.8)
plt.xlabel('Death Rate (per 1,000 people)')
plt.ylabel('Infant Mortality Rate (per 1,000 live births)')
plt.title('Chart 9: Infant Mortality Rate vs Death Rate (Scatter Plot)')
plt.grid(True)
plt.tight_layout()
plt.savefig('chart_9_imm_vs_death_rate_scatter.png')
plt.close()

# 10. Line Chart: 'Net Migration Rate' vs 'Year'
plt.figure(figsize=(12, 6))
plt.plot(df_cleaned_all['Year'], df_cleaned_all['Net Migration Rate'], color='brown', marker='^')
plt.xlabel('Year')
plt.ylabel('Net Migration Rate (per 1,000 people)')
plt.title('Chart 10: Net Migration Rate Over the Years (Line Chart)')
plt.axhline(0, color='gray', linestyle='--') # Add a zero line for reference
plt.xticks(df_cleaned_all['Year'][::5], rotation=45, ha='right')
plt.grid(True)
plt.tight_layout()
plt.savefig('chart_10_net_migration_line.png')
plt.close()