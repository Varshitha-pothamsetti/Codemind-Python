# import scv module
import csv
f = open(r"C:\Users\varshitha\OneDrive\Documents\Data.cdsv","r")
reader = csv.reader(f)
student_data = list(reader) #covert reder object to a list
#print(reader)
#print(student_data) 
#for i in range(1,len(student_data)):
 #   print(student_data[i][2])
#print(student_data) 
titles = student_data.pop(0)
for i in student_data:
    print(i[titles.index(' branch')])
         