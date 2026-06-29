import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

#Load Files
df=pd.read_csv("heart.csv")

#Contents of Dataset
print(df.shape)
print(df.columns)
print(df.info())

#Check Missing values
print(df.isnull().sum())

#Check Duplicate rows
print(df.duplicated().sum())

#Remove Duplicate rows
df=df.drop_duplicates()

#Statistical summary
print(df.describe())

#Save Clean dataset
df.to_csv("heart_cleaned.csv",index=False)

#Load Files
df=pd.read_csv("heart_cleaned.csv")

#Target variable analysis
plt.figure(figsize=(6,4))
sns.countplot(x="target",data=df)
plt.title("Heart Disease Distribution")
plt.xlabel("Target")
plt.ylabel("Count")
plt.show()

#Age Distribution
plt.figure(figsize=(8,5))
sns.histplot(df["age"],bins=15,kde=True)
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Count")
plt.show()

#Gender Distribution
plt.figure(figsize=(6,4))
sns.countplot(x="sex",data=df)
plt.title("Gender Distribution")
plt.xlabel("Sex (0=Feame,1=Male)")
plt.ylabel("Count")
plt.show()

#Correlation heatmap
plt.figure(figsize=(12,8))
sns.heatmap(df.corr(),annot=True,cmap="coolwarm")
plt.title("Correlation heatmap")
plt.show()

#Boxplot(Outlier Detection)
plt.figure(figsize=(15,8))
sns.boxplot(data=df)
plt.title("Boxplot of Features")
plt.xticks(rotation=45)
plt.show()