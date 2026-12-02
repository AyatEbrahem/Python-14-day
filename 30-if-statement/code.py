egyptian = True
if egyptian == True:
    print("iam egyptian")
    
egyptian = True
if egyptian:
    print("iam egyptian")
    
egyptian = False
if  not egyptian:
    print("iam egyptian")

egyptian = False
if egyptian:
    print("iam egyptian")
else:
    print("iam not egyptian")
print("_________________________________")
email = "x@gmail.com"
password = 1234
if email == "x@gmail.com" and  password == 1234: 
    print("Welcome")
elif email == "x@gmail.com" and  password != 1234: 
    print("invalid password")
elif email != "x@gmail.com" and  password == 1234: 
    print("invalid email")
else :     
    print("invalid password")  
