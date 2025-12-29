import numpy as np

array = np.array([[80,70,79],
                  [87,59,78],
                  [87,67,87],
                  [70,80,90]])

avarege = array.sum(axis=1)
avarege2 = array.mean(axis=1)
avarege4 = array.mean(axis=0)
avarege3 = array.min(axis=1)
avarege1 = array.max(axis=1)

print(f"the sum of all marks is {avarege}")
print(f"the avarege of all marks is {avarege2}")
print(f"the minimum marks of all subject is {avarege3} and maximum marks in all subject is {avarege1}")
print(f"Average marks per subject is{avarege4}")