import pandas as pd
import sys
sys.path.append('.')
from modules.data_cleaning import load_and_clean_data

def recommend_jobs(user_skills):
    df = load_and_clean_data()
    
    # Convert user skills to a clean list
    user_skill_list = [s.strip().title() for s in user_skills.split(',')]
    
    results = []
    
    for _, row in df.iterrows():
        job_skills = [s.strip() for s in row['Skills'].split(',')]
        
        # Find how many skills match
        matched = [s for s in user_skill_list if s in job_skills]
        match_score = len(matched) / len(job_skills) * 100
        
        if match_score > 0:
            results.append({
                'Job_Title': row['Job_Title'],
                'Company': row['Company'],
                'Location': row['Location'],
                'Matched_Skills': ', '.join(matched),
                'Match_%': round(match_score, 1),
                'Salary': row['Salary']
            })
    
    result_df = pd.DataFrame(results)
    result_df = result_df.sort_values('Match_%', ascending=False)
    result_df = result_df.drop_duplicates(subset='Job_Title')
    
    print("\n--- Recommended Jobs for you ---")
    print(result_df.to_string(index=False))
    return result_df

if __name__ == '__main__':
    user_input = input("Enter your skills (e.g. Python, SQL, Excel): ")
    recommend_jobs(user_input)