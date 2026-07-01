#1) Read the full file
fo=open("f1.txt")#read mode
print(fo.read())#reading complete file
fo.close()

#2) read first five characters only
fo=open("f1.txt")#read mode
print(fo.read(3))
print(fo.read(3))
fo.close()

#3) count vowels in the file
fo=open("f1.txt")
ch=fo.read(1)
c=0
while ch:#if existing
    if ch in ['a','e','u','o','u','A','E','I','O','U']:
        c+=1
    ch=fo.read(1)
print("Total number of vowels : ",c)

#5) write in the file f2.txt
fo=open("f2.txt", 'w')#file will be created automatically
fo.write("Hey")
fo.write(" Tubah\n")
fo.write("Atticus\n")
fo.close()
#6) append in tthe file f2.txt
fo=open("f2.txt",'a')#try with 'w' also
fo.append("\nHow are you?")
fo.close()




