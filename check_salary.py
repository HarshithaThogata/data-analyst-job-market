import pandas as pd

df = pd.read_csv('jobs_clean.csv')
print(df['salary_avg_lacs'].describe())
print('Non-null salary rows:', df['salary_avg_lacs'].notna().sum(), 'out of', len(df))