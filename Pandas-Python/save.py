# HOW TOSAVE DATA IN PANDAS
          
# import pandas as pd               
# data =  {
#     "Name" : ['Affan','Sheikh','22'],
#     "Age" : ['Affan','Sheikh','22'],
#     "Gender" : ['Affan','Sheikh','Male']
# }

# df = pd.DataFrame(data)
# print(df)

# df.to_csv("output.csv",index=False)
# df.to_excel("output.xlsx",index=False)
# df.to_json("output.json",index=False)


     # HOW TO READ ROWS 
     
# import pandas as pd             

# df = pd.read_json("sample_Data.json")
# print("FIRST 10 ROWS ")
# print(df.head(10))


# print("LAST 10 ROWS ")
# print(df.tail(10))


   # HOW TO UNDERSTAND DATA LIKE NO OF ROWS?COLUMNS?DATATYPES?MISSING VALUES
   
# import pandas as pd        
# df = pd.read_json("sample_Data.json")
# print("Displaying the info of dataset")
# print(df.info()) 


  # HOW DESCRIBE FUNCTION WORKS
  
# import pandas as pd

# data = {
#     "Name": ["Alice", "Bob", "Charlie", "Diana", "Ethan", "Fiona", "George", "Hina", "Ian", "Jasmine"],
#     "Age": [28, 34, 25, 30, 40, 29, 38, 32, 27, 35],
#     "Salary": [50000, 62000, 45000, 58000, 72000, 54000, 68000, 61000, 47000, 63000],
#     "Performance": ["Excellent", "Good", "Average", "Good", "Excellent", "Average", "Poor", "Good", "Excellent", "Poor"]
# }

# df = pd.DataFrame(data)


# print("Sample DataFrame")
# print(df)


# print("Descriptive Statistics")
# print(df.describe())


#      HOW BIG IS DATASET?HOW MANY ROWS AND COLUMNS IN IT ?ITS SHAPE AND SIZE

# import pandas as pd

# data = {
#     "Name": ["Alice", "Bob", "Charlie", "Diana", "Ethan", "Fiona", "George", "Hina", "Ian", "Jasmine"],
#     "Age": [28, 34, 25, 30, 40, 29, 38, 32, 27, 35],
#     "Salary": [50000, 62000, 45000, 58000, 72000, 54000, 68000, 61000, 47000, 63000],
#     "Performance": ["Excellent", "Good", "Average", "Good", "Excellent", "Average", "Poor", "Good", "Excellent", "Poor"]
# }

# df = pd.DataFrame(data)
# print(df)

# print(f"Columns : {df.columns}")
# print(f"Shapes : {df.shape}")

# SELECT SINGLE COLUMN ? MULTIPLE COLUMNS?ROW FILTERING 

import pandas as pd

data = {
    "Name": ["Alice", "Bob", "Charlie", "Diana", "Ethan", "Fiona", "George", "Hina", "Ian", "Jasmine"],
    "Age": [28, 34, 25, 30, 40, 29, 38, 32, 27, 35],
    "Salary": [50000, 62000, 45000, 58000, 72000, 54000, 68000, 61000, 47000, 63000],
    "Performance": ["Excellent", "Good", "Average", "Good", "Excellent", "Average", "Poor", "Good", "Excellent", "Poor"]
}

df = pd.DataFrame(data)
print("Sample Dataset")
print(df)
# selecting single column
# print("Name of Single Column Series")
# Name = df['Name']
# print(Name)
# selecting multiple
# print("Selecting multiple columns")
# subset = df[['Name' , 'Salary']]
# print(subset)

# ROWS FILTERING 

import pandas as pd

data = {
    "Name": ["Alice", "Bob", "Charlie", "Diana", "Ethan", "Fiona", "George", "Hina", "Ian", "Jasmine"],
    "Age": [28, 34, 25, 30, 40, 29, 38, 32, 27, 35],
    "Salary": [50000, 62000, 45000, 58000, 72000, 54000, 68000, 61000, 47000, 63000],
    "Performance": ["Excellent", "Good", "Average", "Good", "Excellent", "Average", "Poor", "Good", "Excellent", "Poor"]
}

df = pd.DataFrame(data)
print("Sample Dataset")
print(df)
# applying conditions
# print("Salay higher than 50ks are")
# high_salary = df[df['Salary']>50000]
# print(high_salary)

# FILTERING ROWS USING MULTIPLE CONDITIONS
# print("Employee lists Age & their Salary")
# filtered = df[(df['Age'] >30) & (df['Salary'] > 50000)]
# print(filtered)

# filtering rows using or conditon for age or performance
print("Employee lists Age & their Salary")
filtered_or = df[(df['Age'] > 30) | (df['Performance']  == "Excellent")]
print(filtered_or)