import csv
def get_star_rating(rating):
    rating=int(rating)
    if rating < 1400:
        return 1
    elif rating <1600:
        return 2
    elif rating < 1800:
        return 3

f = open(r"C:\bamboo_data.csv" , "r")

# create a csv reader object
reader = csv.reader(f)

data = list(reader)
# print(len(data))

titles = data.pop(0)

f1 = open("codechef.csv", "w", newline='')
writer = csv.writer(f1) # creating a writer object
writer.writerow(['roll_number', 'star_rating'])

for record in data:
    # print(record[titles.index("roll_number")], record[titles.index("cc_rating")])
    roll = record[titles.index("roll_number")]
    rating =record[titles.index("cc_rating")]
    star_rating = get_star_rating(rating)
    writer.writerow([roll, star_rating])
f.close()
f1.close()