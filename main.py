age  = int(input("Ener your age here: "))
try:
    
    if age <=18:
        raise ValueError
    else:
        print("You Are of Age")
    if age%2==0:
        print("Your age is aswell an even number")
    else:
        print("Age is an Odd Number")
except:
    print("You are too young and not of age") 
    if age%2==0:
        print("Your age is aswell an even number")
    else:
        print("Age is aswell an Odd Number")  
    