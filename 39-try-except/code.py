try:
    num = int(input("enter number:"))
    print(num)
    x = 1/0
except ZeroDivisionError:
    print("division error ")   
except ValueError:
    print("value error")    
    
    
    
print("test")
