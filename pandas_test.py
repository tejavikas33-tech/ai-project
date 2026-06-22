import pandas as pd 

data ={
    "Name":["Teja","Vikas","Chethu","Samith","Sai"],
    "Marks":[90,100,80,90,95],
    "Age":[18,19,16,20,23]
} 
df = pd.DataFrame(data)
df = pd.read_csv("students.csv")

print(df)
print( "Average marks: " , df["Marks"].mean())
print("Highest Marks: ", df["Marks"].max())
print("Lowest marks: ", df["Marks"].min())
print("Average age:", df["Age"].mean())
print(df["Name"])