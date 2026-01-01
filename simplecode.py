import csv
def create_csvs(d,titles):
    for branch,data in d.items():
        new_file=open(f"{branch}.csv","w",newline='')
        writer=csv.writer(new_file)
        writer.writerow(titles)
        writer.writerows(data)
        new_file.close()
f = open(r"C:\Users\varshitha\Downloads\bamboo_data.csv", "r")
reader = csv.reader(f)
data = list(reader)
titles = data.pop(0)
d = {}
for record in data:
    branch = record[titles.index('branch')]
    if branch in d:
        d[branch].append(record)
    else:
        d[branch] = [record]
create_csvs(d, titles)
f.close()