f = open("records.txt","r")
lines = f.readlines()
d = {}
for i in lines:
    roll, *marks = i.strip('\n').split()
    d[roll] = list(map(int, marks))
print(d)
output = [i + '\n' for i in d if sum(d[i]) < 400]
f1 = open("out.txt","w")
f1.close()
f.close()