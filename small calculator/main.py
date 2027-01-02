# importing module
import addition

# importing function from module
# syntax: from module_name import func_name
from subtraction import sub

import multiplication
from division import div

# main block
if __name__=="__main__":
    #main code
    print("Welcome to small calculator")
    while True:
        print("select operation: \n 1.Addition \n 2.Subtraction " \
                            "\n 3.Multiplication \n 4.Division \n 5.Exit")
        choice=int(input("Enter your operation:"))
        if choice==1:
            a,b=map(int,input("Enter two numbers:").split())
            res=addition.add(x=a,y=b)
            print(res)
        elif choice==2:
            a,b=map(int,input("Enter two numbers:").split())
            res=sub(x=a,y=b)
            print(res)
        elif choice==3:
            a,b=map(int,input("Enter two numbers:").split())
            res=multiplication.mul(x=a,y=b)
            print(res)
        elif choice==4:
            a,b=map(int,input("Enter two numbers:").split())
            res=div(x=a,y=b)
            print(res)
        elif choice==5:
            print("Exited")
            break
        else:
            print("Invalid choice,select in between 1-5")
    
        
