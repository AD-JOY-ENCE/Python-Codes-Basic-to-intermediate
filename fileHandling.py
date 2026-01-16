        # read

# f=open('employ.txt',"r")
# text=f.read()
# print(text)
# f.close()



         #create a file write mode

# f=open('newfile3.txt',"w")


          #read a binary,png,jpeg file

# f=open('employ.txt',"rb")
# text=f.read()
# print(text)
# f.close()
          
          #writing a file

# f=open('newfile3.txt',"w")
# f.write("Hello,bro")
# f.close()


            #append a file = text add kora last e

# f=open('newfile3.txt',"a")
# f.write("\n My name is Aovinondon Dey Joy")
# f.close()
  
           # use of with oparator

with open("newfile2.txt","a") as f :
    f.write("Nice. Good work,bro")