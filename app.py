import pandas as pd
df = pd.read_csv('inventory.csv') # Read CSV file into a dataframe
low_stock = df[df['Stock_Quantity'] < 100] # filter items less than 100 quantity
# print(low_stock)
df['Total_Revenue'] = df['Stock_Quantity'] * df['Selling_Price']
# print(df)
df['Total_Profit'] = (df['Selling_Price'] - df['Cost_Price']) * df['Stock_Quantity']
# print(df)
df.to_csv('updated_inventory.csv', index=False)
# print(df)
grand_profit = df['Total_Profit'].sum()
# print(f"Total expected profit:RS.{grand_profit}")
top_items = df.sort_values(by='Total_Profit',ascending=False)
print("Top Profitable items: ")
print(top_items.head(2))
