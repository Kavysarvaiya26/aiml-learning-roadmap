import pandas as pd

kav = pd.read_csv("c:/Users/SARVAIYA KAVY/OneDrive/Desktop/aiml/coduu/panda/students.csv", encoding="latin1")
print("the info of file is :")
print(kav.info())

# data = {
#     "Name":["kavy","kabb","dnjan"],
#     "age":[80,90,32],
#     "city":["ahemdadbf","usra","dehli"],
# }

kav = pd.DataFrame(kav)

# kav.to_json("dict3.json")

# print(kav.head(2))
# print(kav.tail(2))