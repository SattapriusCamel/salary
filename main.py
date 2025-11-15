import pandas as pd

data_set = {'ID': [1,2,3,4], 'Name': ['Pankaj', 'Meghna', 'David', 'Lisa'], 'Role': ['CEO',None, None, None], 'Salary':[100,200, None , None] }
newdataframe = pd.DataFrame(data_set)
print(newdataframe)
print(newdataframe.head(2))
print(newdataframe.tail(2))
misscount = 0
for x in newdataframe:
    if x == None:
        misscount += 1

print(misscount) 


print(newdataframe.info())
nulldrop = newdataframe.dropna()
print(nulldrop)
n = newdataframe['Salary'].fillna(300)
print(n)