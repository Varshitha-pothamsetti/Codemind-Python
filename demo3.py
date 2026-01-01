f = open("abcd.txt", "w")
f.write("hello i wrote this in python")
f.writelines(["\npython\n", "programmming\n", "language\n"])
f.close()