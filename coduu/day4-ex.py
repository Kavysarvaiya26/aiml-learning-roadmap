weight = float(input("enter your wheight :"))
unit = input("enter the waight kilogram or pound (K or L) :")

if unit == "K":
     weight = weight * 2.202
     unit = "pound"
     print(f"your weigth in {unit} is {round(weight, 2)}")
     
elif unit == "L":
    weight = weight / 2.202
    unit = "kilogram"
    print(f"your weigth in {unit} is {weight}")
    
else: 
    print("the operation is invalid")

