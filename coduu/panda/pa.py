import numpy as np
import pandas as pd

import seaborn as sns
import matplotlib.pyplot as plt


sns.set_style('whitegrid')

titanic = sns.load_dataset('titanic')
load = sns.load_dataset('titanic')
# print(titanic)



# extracting a new database into another dataframe
ex = load[["age", "fare", "class"]]
new = pd.DataFrame(ex)
print(ex)



# with condition

mini = load[(load["age"]>50) & (load["alive"]=="yes")]
print(mini)