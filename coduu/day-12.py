try:
    a = int(input("enter the first value you want to divide"))
    b = int(input("enter the second value you want to divide"))
    print(a/b)
except  ZeroDivisionError:
    print("this value in not divisable")
except ValueError:
    print("this is invalid input")

finally:
    print("yoooooooooooooooooo")