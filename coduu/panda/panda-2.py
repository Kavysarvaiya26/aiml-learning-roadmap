import pandas as pan
table = {

    "Name" : ["Aman","Riya","Kavya","Neel","simran","Arjun","Meera","dev"],

    "Age":[20,21,19,22,20,23,21,24],
    "Marks":[85,90,70,65,88,80,92,76],
    "City" :["Delhi", "Mumbai","Ahmedabad" ,"Pune","Chennai","Bangalore" ,"Hyderabad" ,"Kolkata"]

}

dataframed_table = pan.DataFrame(table)
print("\n",dataframed_table)



# how to describe the table ------

# print(dataframed_table.describe())




# how to know shape and collum names ------

# print(f'the shape of our table is {dataframed_table.shape}')
# print(f'the colums of our table is {dataframed_table.columns}')




# how to select multiple raws

# pri = dataframed_table[['Name','Age']]
# print(pri)



# how to add single-conditions  &  multiple-conditions

single = dataframed_table[dataframed_table[ "Age"] > 20]
print(f"\n{single}")

multi = dataframed_table[(dataframed_table[ "Age"] > 20) & (dataframed_table["Marks"] > 80)]
print("\n",multi)

multi_1 = dataframed_table[(dataframed_table[ "Age"] > 20) | (dataframed_table["Marks"] > 80)]
print("\n",multi_1)