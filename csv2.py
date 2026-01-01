import csv
f = open(r"C:\Users\varshitha\Downloads\bamboo_data.csv", "r")
reader = csv.reader(f)

data = list(reader)
# print(len(data))

f1=open("CollegeAEC","w",newline='')
writer1=csv.writer(f1)
f2=open("CollegeACET","w",newline='')
writer2=csv.writer(f2)
f3=open("CollegeACOE","w",newline='')
writer3=csv.writer(f3)
titles=data.pop(0)
for record in data:
    if(record[titles.index("college")]=='AEC'):
         writer1.writerow([record])
    elif(record[titles.index("college")]=='ACET'):
         writer2.writerow([record])
    elif(record[titles.index("college")]=='ACOE'):
         writer3.writerow([record])
f.close()
f1.close()
f2.close()
f3.close()
