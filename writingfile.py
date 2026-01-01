import csv
# open a csv file write mode
f = open("output.csv","w", newline = '')
# create a csv writer object from file
# csv.writer()
writer = csv.writer(f)
data = [['roll_number', 'name', 'submissions'],
          [1, 'satya', 222],
          [2, 'bhavya', 220],
          [3, 'tulasi', 221]]
writer.writerows(data)
f.close()