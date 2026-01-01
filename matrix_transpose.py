def matrix(a):
    return [[a[j][i]for j in range(len(a))] for i in range(len(a))]
a = [[1, 2],
     [4, 5]]
print("Transpose of a:")
x = matrix(a)
for i in x:
    print(i)
