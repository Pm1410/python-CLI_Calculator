
def add(x,y):
    return x+y


def subtract(x,y):
    return x-y

def multiply(x,y):
    return x*y

def divide(x,y):
    return x/y

def add_hist(x,y,com,out,h):

    d={"command":com,"No. 1":x,"No.2":y,"output":out}
    h.append(d)
    return h 
    
def show_hist(h,n):
    if len(h)==0:
        return "No History"
    if n<=len(h):
        return h[-n]
    else:
        print("Invalid Input")
        n=int(input("New Input:"))
        return show_hist(h,n)
def take_input():
    while True:
        try:
            x=float(input("Enter the First No.:"))
            y=float(input("Enter the Second No.:"))
            return x,y
        
        except ValueError :
            print("Invalid Value")
        
import json
print("Calculator Started")
print("add : 0 \nsubtract : 1 \nmultiply : 2 \ndivide : 3 \nhistory : 4 \nexit  : 5")
try:
    with open("history.txt",'r') as f: 
        h=json.load(f)
except FileNotFoundError:
        h=[]
    
while True:
    try:
        u=int(input("Enter your Command:"))
    except ValueError:
        print("Invalid Input")
        continue
    if u == 5:
        print("thank you")
        break
    
    elif u == 4:
        n=int(input("Enter which history you want to know:"))
        print(show_hist(h,n))

    

    elif u == 0:
        x,y = take_input()
        result=add(x,y)
        print(result)
        h=add_hist(x,y,"add",result,h)

    elif u == 1:
        x,y = take_input()
        result=subtract(x,y)
        print(result)
        h=add_hist(x,y,"sub",result,h)
    
    elif u == 2:
        x,y = take_input()
        result = multiply(x,y)
        print(result)
        h=add_hist(x,y,"mul",result,h)
    
    elif u == 3:
        
        while True:
            x,y = take_input()
            try:
                result=(divide(x,y))
                print(result)
                h=add_hist(x,y,"div",result,h)
                break
            except ZeroDivisionError as e:
                print(e)
    else :
        print("Invalid Command")
    
    with open("history.txt",'w') as f:
        json.dump(h,f)
    
