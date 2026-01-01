import csv
f = open(r"C:\bamboo_data.csv","r")
reader = csv.reader(f)
student_data = list(reader)
titles = student_data.pop(0)  # Remove the header row
genders, colleges, branches = [], [], []
count = {'ACET': {}, 'AEC': {}}
acnt = {'Male': 0, 'Female': 0}
tcnt = {'AEC': {'Male': 0, 'Female': 0}, 'ACET': {'Male': 0, 'Female': 0}}
total_codes = {'ACET': 0, 'AEC': 0}

unique_branches = set()
for record in student_data:
    gender = record[titles.index('gender')]
    college = record[titles.index('college')]
    branch = record[titles.index('branch')]
    
    genders.append(gender)
    colleges.append(college)
    branches.append(branch)
    

    unique_branches.add(branch)
    if college == 'ACET':
        acnt[gender] += 1
    elif college == 'AEC':
        tcnt['AEC'][gender] += 1
    

    if college in total_codes:
        total_codes[college] += sum(int(record[titles.index(key)]) for key in [
            'lc_easy', 'lc_medium', 'lc_hard', 
            'gfg_school', 'gfg_basic', 
            'gfg_easy', 'gfg_medium', 'gfg_hard', 
            'cc_total_problems'
        ])


summary = {
    'AEC': {
        'total_students': colleges.count('AEC'),
        'No_of_Male_Students': tcnt['AEC']['Male'],
        'No_of_Female_Students': tcnt['AEC']['Female'],
        'total_Nof_Codes': total_codes['AEC']
    },
    'ACET': {
        'total_students': colleges.count('ACET'),
        'No_of_Male_Students': acnt['Male'],
        'No_of_Female_Students': acnt['Female'],
        'total_Nof_Codes': total_codes['ACET']
    },
    'total_branch':unique_branches,
    'total_branches': len(unique_branches)
}
print(summary)