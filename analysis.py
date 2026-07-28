import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("jobs_clean.csv")

skills = ['sql', 'python', 'excel', 'power bi', 'tableau', 'machine learning']
skill_counts = df[skills].sum().sort_values(ascending=False)

plt.figure(figsize=(8,5))
skill_counts.plot(kind='bar', color='steelblue')
plt.title('Skill Demand in Data Science/Analytics Postings (India)')
plt.ylabel('Number of postings mentioning skill')
plt.tight_layout()
plt.savefig("charts/skill_demand.png")
plt.clf()

plt.figure(figsize=(8,5))
sns.histplot(df['salary_avg_lacs'].dropna(), bins=20, color='seagreen')
plt.title("Salary Distribution (₹ Lacs PA) — Disclosed Postings Only")
plt.xlabel("Average Salary (₹ Lacs per annum)")
plt.tight_layout()
plt.savefig("charts/salary_distribution.png")
plt.clf()

plt.figure(figsize=(8,5))
df['Locations'].value_counts().head(10).plot(kind='barh', color='coral')
plt.title("Top 10 Locations Hiring")
plt.xlabel("Number of postings")
plt.tight_layout()
plt.savefig("charts/top_locations.png")
plt.clf()

print("=== SKILL DEMAND ===")
print(skill_counts)
print("\n=== SALARY STATS (₹ Lacs, disclosed only) ===")
print(df['salary_avg_lacs'].describe())
print("\n=== TOP LOCATIONS ===")
print(df['Locations'].value_counts().head(10))
print("\n=== EXPERIENCE STATS ===")
print(df['min_experience'].describe())