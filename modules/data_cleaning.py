import pandas as pd

def load_and_clean_data():
    df = pd.read_csv('data/jobs.csv')
    
    df = df.drop_duplicates()
    df = df.fillna('Unknown')
    
    df['Job_Title'] = df['Job_Title'].str.strip().str.title()
    df['Company'] = df['Company'].str.strip().str.title()
    df['Location'] = df['Location'].str.strip().str.title()
    
    def clean_skills(skills):
        skill_list = [s.strip().title() for s in skills.split(',')]
        return ','.join(skill_list)
    
    df['Skills'] = df['Skills'].apply(clean_skills)
    
    df['Salary'] = pd.to_numeric(df['Salary'], errors='coerce')
    df['Salary'] = df['Salary'].fillna(0)
    
    print("Data cleaned successfully!")
    print(f"Total jobs: {len(df)}")
    print(df.head())
    
    return df

if __name__ == '__main__':
    load_and_clean_data()