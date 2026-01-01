import csv
f = open(r"C:\bamboo_data.csv","r")
reader= csv.reader(f)
student_data=list(reader)
titles= student_data.pop(0)
for i in student_data:
    sum = 0
    print(i[titles.index('lc_easy')] + i[titles.index('lc_medium')] + i[titles.index('lc_hard')])
    print(i[titles.index('roll_number')])
    print(i[titles.index('name')])
    print("lc_total : " + sum)