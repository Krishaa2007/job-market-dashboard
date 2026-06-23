 
import csv

rows = [
    ['Job_Title','Company','Location','Skills','Salary'],
    ['Data Analyst','TCS','Chennai','Python,SQL,Excel',600000],
    ['Data Scientist','Infosys','Bengaluru','Python,ML,TensorFlow',950000],
    ['Business Analyst','Wipro','Hyderabad','Excel,SQL,Power BI',550000],
    ['Data Engineer','HCL','Bengaluru','Python,SQL,Spark',800000],
    ['ML Engineer','Amazon','Hyderabad','Python,ML,Deep Learning',1200000],
    ['Data Analyst','Cognizant','Chennai','SQL,Tableau,Excel',580000],
    ['Data Scientist','Google','Bengaluru','Python,ML,Statistics',1500000],
    ['Business Analyst','Accenture','Mumbai','Excel,Power BI,SQL',620000],
    ['Data Analyst','Flipkart','Bengaluru','Python,SQL,Power BI',700000],
    ['ML Engineer','Microsoft','Hyderabad','Python,ML,Azure',1300000],
    ['Data Engineer','IBM','Chennai','SQL,Spark,Hadoop',750000],
    ['Data Analyst','Zoho','Chennai','Python,SQL,Excel',520000],
    ['Data Scientist','Razorpay','Bengaluru','Python,Statistics,ML',1100000],
    ['Business Analyst','Deloitte','Mumbai','SQL,Excel,Tableau',670000],
    ['Data Analyst','Capgemini','Pune','SQL,Excel,Power BI',510000],
]

with open('data/jobs.csv', 'w', newline='') as f:
    csv.writer(f).writerows(rows)

print('jobs.csv created successfully!')