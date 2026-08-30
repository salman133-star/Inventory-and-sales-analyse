import json
import pandas as pd
with open('supplier.json', 'r') as file:
    data = json.load(file)
print('New Stock items from supplier:')
# print(data)
df =pd.DataFrame(data)
print('Converted API Data: ')
print(df)
