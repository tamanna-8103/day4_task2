import pandas as pd
import matplotlib.pyplot as plt

# 1. Messy Dataset banana (jaise real life me milta hai)
data = {
    'Name': ['Tamanna', 'Rahul', 'Priya', None, 'Aman', 'Priya', 'Sneha', None, 'Rahul', 'Karan'],
    'Age': [20, 22, None, 21, 23, 22, 19, 24, 22, None],
    'City': ['Bhopal', 'Indore', 'Bhopal', 'Bhopal', None, 'Indore', 'Ujjain', 'Bhopal', 'Indore', 'Bhopal'],
    'Marks': [85, 90, 78, 88, None, 90, 92, 75, 90, 65],
    'Course': ['Python', 'Python', 'Java', 'Python', 'Java', 'Java', 'Python', 'Java', 'Python', 'Python']
}
df = pd.DataFrame(data)
print("--- Original Messy Data ---")
print(df)
print("\nMissing Values:")
print(df.isnull().sum())

# 2. Cleaning - Nulls handle karna
df['Name'] = df['Name'].fillna('Unknown')
df['Age'] = df['Age'].fillna(df['Age'].mean())
df['City'] = df['City'].fillna('Unknown')
df['Marks'] = df['Marks'].fillna(df['Marks'].mean())

# 3. Duplicates hatana
df = df.drop_duplicates()
print("\n--- After Cleaning ---")
print(df)

# 4. Group Analytics
print("\n--- Average Marks by Course ---")
print(df.groupby('Course')['Marks'].mean())

print("\n--- Average Marks by City ---")
print(df.groupby('City')['Marks'].mean())

print("\n--- Count by Course ---")
print(df['Course'].value_counts())

print("\n--- Describe ---")
print(df.describe())

# 5. Visualization - Grouped Bar Chart
avg_by_city = df.groupby('City')['Marks'].mean()
avg_by_city.plot(kind='bar', color=['skyblue', 'orange', 'green', 'pink'])
plt.title('Average Marks by City')
plt.ylabel('Marks')
plt.tight_layout()
plt.savefig('marks_by_city.png')
print("\nGraph saved as marks_by_city.png")