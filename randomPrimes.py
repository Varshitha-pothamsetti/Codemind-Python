import random
nums = [str(random.randint(1, 100000)) + '\n' for i in range(1000)]
f = open("random_numbers.txt","w")
f.writelines(nums)
f.close()