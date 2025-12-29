def calsi(a,b,c):
    
    if c == "+": 
        return a+b
    elif c == "-": 
        return a-b
    elif c == "/": 
        return a/b
    elif c == "*": 
        return a*b
    else:
        return "give me the fukking nuber not this type of shit"

print(calsi(a=int(input("enter the first number")),
      b=int(input("enter the second number")),
      c=input("entr the oparation  +,-,/,* ")))
  

