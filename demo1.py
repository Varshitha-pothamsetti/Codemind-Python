#Opening the file 
#open("flie path","mode")
#only when file that you want to open
#and source file are int he same folder
#open ("file_name","mode")
f=open("example.txt","r")
#content=f.read()
#content=f.readlines()
string = f.read()
nums = list(map(int,string.split()))
#print(content)
print(sum(nums))
f.close()