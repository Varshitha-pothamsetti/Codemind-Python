import csv
f = open(r"C:\bamboo_data.csv","r")
reader=csv.reader(f)
student_data=list(reader)
count=0
a=0
sum=0
titles=student_data.pop(0)
for i in student_data:
   a=(len((i[titles.index('gender')])))
   if(a==4):
    count+=1
   elif(a==6):
     sum+=1
print("Male : ",count)
print("Female : ",sum)