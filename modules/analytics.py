import pandas as pd
import sys
sys.path.append('.')
from modules.data_cleaning import load_and_clean_data

def get_top_skills(df):
    all_skills = []
    for skills in df['Skills']:
        for skill in skills.split(','):
            all_skills.append(skill.strip())
    
    skill_counts = pd.Series(all_skills).value_counts()
    print("\n--- Top Demanded Skills ---")
    print(skill_counts.head(10))
    return skill_counts

def get_top_cities(df):
    city_counts = df['Location'].value_counts()
    print("\n--- Top Hiring Cities ---")
    print(city_counts)
    return city_counts

def get_salary_by_role(df):
    salary = df.groupby('Job_Title')['Salary'].mean().sort_values(ascending=False)
    print("\n--- Average Salary by Role ---")
    print(salary)
    return salary

if __name__ == '__main__':
    df = load_and_clean_data()
    get_top_skills(df)
    get_top_cities(df)
    get_salary_by_role(df)