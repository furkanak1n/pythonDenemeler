import pandas as pd

data = {'Name': ['Alice', 'Bob', 'Charlie'],
        'Age': [25, 30, 35],
        'City': ['New York', 'Los Angeles', 'Chicago']
       }

df = pd.DataFrame(data)
print("DataFrame:")
print(df)

print("\nAccessing Columns:")
print("Names column:")
print(df['Name'])

df['Salary'] = [70000, 80000, 90000]
print("\nDataFrame after adding Salary column:")
print(df)

print("\nDescriptive Statistics:")
print(df.describe())

print("\nFiltering Data:")
filtered_df = df[df['Age'] > 28]
print("People older than 28:")
print(filtered_df)
