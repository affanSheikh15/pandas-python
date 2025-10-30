# import pandas as pd

# data = {
#     "Name": ["Alice", "Bob", "Charlie", "Diana", "Ethan", "Fiona", "George", "Hina", "Ian", "Jasmine"],
#     "Age": [28, 34, 25, 30, 40, 29, 38, 32, 27, 35],
#     "Salary": [50000, 62000, 45000, 58000, 72000, 54000, 68000, 61000, 47000, 63000],
#     "Performance": ["Excellent", "Good", "Average", "Good", "Excellent", "Average", "Poor", "Good", "Excellent", "Poor"]
# }

# df = pd.DataFrame(data)
# print("Sample Dataset")
# print(df)
# # HOW TO ADD COLUMN IN DATA SET USING INSERT FUNCTION

# df.insert(0,"Employee ID",[10,20,30,40,50,60,70,80,90,100])
# print(df)

# # PRECISE LOCATION PR VALUE UPDATE
# df.loc[0,"Salary"] = 60000
# print(df)

# WHOLE COLUMN KI VALUE UPDATE by 5% increment

# df['Salary'] = df["Salary"] * 1.05
# print(df)

# TO REMOVE COLUMNS AND ROWS SINGLE AND MULTIPLES
# print("Modified Data")
# df.drop(columns="Performance",inplace=True)
# print(df)

    # HOW TO HANDLE MISSING VALUES AND DETECT THEM 
    
# import pandas as pd

# data = {
#     "Name": ["Alice", "Bob", None, "Diana", "Ethan", "Fiona", "George", "Hina", "Ian", "Jasmine"],
#     "Age": [28, 34, None, 30, 40, 29, 38, 32, 27, 35],
#     "Salary": [50000, 62000, 45000, 58000, 72000, 54000, None, 61000, 47000, 63000],
#     "Performance": ["Excellent", "Good", "Average", "Good", "Excellent", "Average", "Poor", "Good", "Excellent", "Poor"]
# }

# df = pd.DataFrame(data)
# print("Sample Dataset")
# print(df)





# print(df.isnull().sum())

# dropna delete missing values


# df.dropna(inplace=True)
# print(df)

# fillna to fill value in missing values


# df.fillna(0,inplace=True)
# print(df)
# print("AGE MISSING VALUES")
# df['Age'] = df['Age'].fillna(df['Age'].mean())
# print(df)
# print("SALARY MISSING VALUES")
# df['Salary'] = df['Salary'].fillna(df['Salary'].mean())
# print(df)


 # INTERPOLITION USED FOR ESTIMATED VALUES IN DATASET like for missing values it used estimated val
 # for time series work , numeric e.g sales 
# import pandas as pd           

# data = {
#     "time": ["2025-07-01 08:00:00", "2025-07-01 09:00:00", "2025-07-01 10:00:00", "2025-07-01 11:00:00", "2025-07-01 12:00:00", "2025-07-01 13:00:00"],
#     "value": [100, None, 130, None, 170, 190]
# }


# df = pd.DataFrame(data)
# print("Before Interpolition")
# print(df)

# # print("After interpolition")
# df['value'] = df['value'].interpolate(method="linear")
# print(df)
# # df['value'] = df["value"].interpolate(method="linear")
# # print(df)


# SORTING VALUES FROM 1 OR MULTIPLE COLUMN , ASCENDING TRUE = MIN SE MAX , ASCENDING FALSE = MAX SE MIN


import pandas as pd

data = {
    "Name": ["Alice", "Bob", "Rapchik", "Diana", "Ethan", "Fiona", "George", "Hina", "Ian", "Jasmine"],
    "Age": [28, 34, 48, 30, 40, 29, 38, 32, 27, 35],
    "Salary": [50000, 62000, 45000, 58000, 72000, 54000, 70000, 61000, 47000, 63000],
}

df = pd.DataFrame(data)
print(df)
# SINGLE COLUMN MIN SE MAX
print("Values in ascending order are as after sorting")
df.sort_values(by='Age',ascending=True,inplace=True)
print(df)
# # MULTIPLE COLUMNS MIN / MAX BOTH 
# print("Values in descending order are as after sorting")
# df.sort_values(by=['Age','Salary'],ascending=[True,False],inplace=True)
# print(df)

# SUMARRY CALCULATIONS

# import pandas as pd

# data = {
#    "Name": ["Alice", "Bob", "Rapchik", "Diana", "Ethan", "Fiona", "George", "Hina", "Ian", "Jasmine"],
#      "Age": [28, 32, 38, 30, 40, 29, 38, 32, 27, 28],
#      "Salary": [50000, 62000, 45000, 58000, 72000, 54000, 70000, 61000, 47000, 63000],
# }

# df = pd.DataFrame(data)
# print(df)

# print("MEAN VALUE OF SALARY IS")
# average_salary = df['Salary'].mean()
# print(average_salary)

# GROUPING AND AGGREGATION 

# import pandas as pd

# data = {
#    "Name": ["Alice", "Bob", "Rapchik", "Diana", "Ethan", "Fiona", "George", "Hina", "Ian", "Jasmine"],
#      "Age": [28, 32, 38, 30, 40, 29, 38, 32, 27, 28],
#      "Salary": [50000, 62000, 45000, 58000, 72000, 54000, 70000, 61000, 47000, 63000],
# }

# df = pd.DataFrame(data)
# print(df)
# # SINGLE COLUMN
# print("AFTER PERFORMING GROUPING AND AGGERATION IN AGE AND SALARY")
# grouped = df.groupby('Age')['Salary'].sum()
# print(grouped)
# # multiple columns
# print("AFTER PERFORMING GROUPING AND AGGERATION IN AGE AND SALARY")
# grouped = df.groupby(['Age','Name'])['Salary'].sum()
# print(grouped)

# MERGE AND JOINING(INNER,OUTER,LEFT,RIGHT)

# import pandas as pd

# df_customers = pd.DataFrame({
#     "Customer ID": [101, 102],
#     "Name": ["Alice", "Bob"]
# })

# df_orders = pd.DataFrame({
#     "Customer ID": [103, 104],
#     "Name": ["Ramsey", "David"]
# })

# df_merged = pd.merge(df_customers,df_orders,on="Customer ID",how="inner")
# # inner = keys sameonly those printed
# print("Inner join")
# print(df_merged)

# df_merged = pd.merge(df_customers,df_orders,on="Customer ID",how="outer")
# # outer = keys same only those printed jo match nhi wahan missing = nan
# print("Outer join")
# print(df_merged)

# df_merged = pd.merge(df_customers,df_orders,on="Customer ID",how="left")
# # left = left values matches ayengi only for right side right side nan values
# print("Left join")
# print(df_merged)

# df_merged = pd.merge(df_customers,df_orders,on="Customer ID",how="right")
# # inner =  right values matches ayengi only for left side right side nan values
# print("Right join")
# print(df_merged)

# df_concat = pd.concat([df_customers,df_orders],ignore_index=True)
# print(df_concat)
