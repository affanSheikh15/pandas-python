#     #HOW TO READ DATA IN PANDAS
# import pandas as pd             
#  # read files
# df = pd.read_csv("sales_data_sample.csv",encoding="latin1")
# print(df)
# df = pd.read_excel("SampleSuperstore.xlsx")
# print(df)

# df = pd.read_json("sample_Data.json")
# print(df)



import pandas as pd              
df = pd.read_csv("sales_data_sample.csv",encoding='latin1')
print(df)
          
# df.info()
df.describe()