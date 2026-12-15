import pandas as pd
import numpy as np

# 1. Read Data from CSV File
print("1. Read Data from CSV File")

dataFrame = pd.read_csv("Student.csv")

print("Our dataframe")
print(dataFrame)


# 2. Read Data from JSON File
print("\n2. Read Data from JSON File")

a = '[[["fruit","Apple"],["size","Large"],["color","Red"]]]'

data = pd.DataFrame(
    {key: val for key, val in eval(a)[0]},
    index=[0]
)

print(data)


# 3. Basic Data Pre-processing
print("\n3. Basic Data Pre-processing")

df = pd.read_csv("Titanic.csv")

print("Complete Data:")
print(df.to_string())

print("\nFirst 25 Records:")
print(df.head(25))

print("\nRemove Rows Containing Missing Values:")
df.dropna(inplace=True)
print(df.head(25))

print("\nFill Missing Values with 0:")
df2 = df.fillna(value=0)
print(df2)

print("\nFill Missing Values with 5:")
df3 = df.fillna(value=5)
print(df3)


# 4. Manipulate and Transform Data - Iris Dataset
print("\n4. Manipulate and Transform Data")

iris = pd.read_csv("Iris.csv")

print("\nSepal Length Column:")
print(iris['sepal_length'])

print("\nMultiply Sepal Length by 2:")
print(iris['sepal_length'] * 2)

print("\nApply Conditions:")
print(iris['sepal_length'] == 2)

print(iris['species'] == 'setosa')


# 5. Grouping
print("\n5. Grouping")

groups = iris.groupby('species')

print("\nSetosa Group:")
print(groups.get_group('setosa'))


# 6. Filtering
print("\n6. Filtering")

d = pd.read_csv("Titanic.csv")

df = pd.DataFrame(d)

print("\nComplete DataFrame:")
print(df)

print("\nSingle Condition (Age < 20):")
print(df.loc[df['Age'] < 20])

print("\nMultiple Conditions:")
print(df.loc[(df['Age'] < 20) & (df['SibSp'] == 0)])

print("\nFilter Using String Condition:")
print(df.loc[df['Sex'].str.contains("fe")])


# 7. Sorting
print("\n7. Sorting")

list1 = [4, 10, 1, 7, 5, 8, 12]

print("\nSort List in Ascending Order:")
print(sorted(list1))

print("\nSort List in Descending Order:")
print(sorted(list1, reverse=True))

Tuple1 = ((4,5), (10,12), (5,4), (8,7))

print("\nSort a Tuple:")
print(sorted(Tuple1))
