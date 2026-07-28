import pandas as pd
import re

df = pd.read_csv("Naukri_Data_Scientist_and_Data_Analytics_Jobs_Data.csv",
                  encoding="latin-1", on_bad_lines="skip", engine="python")

df.dropna(subset=['Job Titles', 'Skills'], inplace=True)

# extract salary range in Lacs, e.g. "3-5 Lacs PA" -> min=3, max=5
def extract_salary_lacs(text):
    if pd.isna(text):
        return None, None
    nums = re.findall(r'\d+\.?\d*', str(text))
    if len(nums) >= 2:
        return float(nums[0]), float(nums[1])
    elif len(nums) == 1:
        return float(nums[0]), float(nums[0])
    return None, None

df['salary_min_lacs'], df['salary_max_lacs'] = zip(*df['Package'].map(extract_salary_lacs))
df['salary_avg_lacs'] = df[['salary_min_lacs', 'salary_max_lacs']].mean(axis=1)

# extract min experience in years, e.g. "2-5 Yrs" -> 2
def extract_min_exp(text):
    if pd.isna(text):
        return None
    nums = re.findall(r'\d+', str(text))
    return int(nums[0]) if nums else None

df['min_experience'] = df['Experience Required'].map(extract_min_exp)

# skill flags from the Skills column (comma-separated string)
df['skills_lower'] = df['Skills'].str.lower()
for skill in ['sql', 'python', 'excel', 'power bi', 'tableau', 'machine learning', 'r ']:
    col_name = skill.strip()
    df[col_name] = df['skills_lower'].str.contains(skill, regex=False, na=False).astype(int)

df.drop(columns=['skills_lower'], inplace=True)
df.to_csv("jobs_clean.csv", index=False)
print("Cleaned data saved. Rows:", len(df))
print(df[['Job Titles', 'salary_min_lacs', 'salary_max_lacs', 'salary_avg_lacs', 'min_experience']].head())