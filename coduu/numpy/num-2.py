import numpy as np

a = np.array([[75, 82, 90],
              [ 60, 70, 80],
              [88, 92, 95],
              [55, 65, 72]])


print("Sum of each row:", np.sum(a, axis=1))
print("average of each row:", np.average(a, axis=1))
