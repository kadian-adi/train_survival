import pandas as pd 
import matplotlib.pyplot as plt
import numpy as np
import random
df = pd.read_csv("train.csv")
#print(df.head())
#Inspect the data: shape, types, missing values
#print(df.shape)
#print(df.info())
#print(df.isnull().sum())
#print(df.columns)
for col in df.columns:
    if df[col].isnull().any():
        df[col] = df[col].fillna(df[col].mode()[0]) 
#print(df.isnull().sum())

#Analyze survival rates by gender, class, and age group
#gender
male_survived = df[(df['Sex'] == 'male') & (df['Survived'] == 1)]
female_survived = df[(df['Sex'] == 'female') & (df['Survived'] == 1)]
#print("male_survived:" , len(male_survived))
#print("female_survived:" , len(female_survived))

#graph
sex_group = ['Male','female']
sex_count = [len(male_survived),len(female_survived)]
fig , axes = plt.subplots(1,2, figsize=(12,5))
class_am = pd.crosstab(df['Sex'],df['Survived'],normalize='index')

class_am.plot(kind='bar',stacked=False,ax=axes[0],color=['red','pink'],edgecolor='black',width=0.25)
#axes[0].bar(sex_group,sex_count, color=['blue','pink'],edgecolor='black')
axes[0].set_title('Survived Passenger by gender group')
axes[0].legend(['Deceased (0)','Survived (1)'])
axes[0].set_ylabel('No of Surviver')

axes[0].grid(axis='y', linestyle='--',alpha=0.7)
plt.tight_layout()
plt.show()
#age group
age_group = ['teen','adult','old']

teen = {}
adult = {}
old = {}

ages = df[(df['Age']>=0) & (df['Survived']==1)]['Age'].tolist()
for i, age  in enumerate(ages):
    if age < 18:
        teen[i] = {}
    elif 18 <= age <= 60:
        adult[i] = {}
    else:
        old[i] = {}


print("teen survived:" , len(teen))
print("adult survived:" , len(adult))
print("old survived:" , len(old))
#graph
age_count = [len(teen),len(adult),len(old)]
fig , axes = plt.subplots(1,2, figsize=(12,5))
#class_at = pd.crosstab(df['Age'],df['Survived'],normalize='index')
#class_at.plot(kind='bar',stacked=True,ax=axes[0],color=['g','m','y'],edgecolor='black',width=0.25)
axes[0].bar(age_group,age_count, color=['blue','orange','green'],edgecolor='black')
axes[0].set_title('Survived Passenger by age group')
axes[0].set_ylabel('No of Surviver')
axes[0].legend(['Deceased (0)','Survived (1)'])
axes[0].grid(axis='y', linestyle='--',alpha=0.7)
plt.tight_layout()
plt.show()
#class
first_pclass = {}
secomd_pclass = {}
third_pclass = {}
classs = df[(df['Pclass']>=0) & (df['Survived']==1)]['Pclass'].tolist()
for i, Pclass  in enumerate(classs):
    if Pclass ==1:
        first_pclass[i] = {}
    elif Pclass == 2:
        secomd_pclass[i] = {}
    else:
        third_pclass[i] = {}
print("first_class survived:" , len(first_pclass))
print("second_class survived:" , len(secomd_pclass))
print("third_class survived:" , len(third_pclass))
#graph
class_group = ['first_class','second_class','third_class']
class_count = [len(first_pclass),len(secomd_pclass),len(third_pclass)]
fig , axes = plt.subplots(1,2, figsize=(14,5))
class_ct = pd.crosstab(df['Pclass'],df['Survived'],normalize='index')
class_ct.plot(kind='bar', stacked=False, ax=axes[0],color=['yellow','red','purple'],edgecolor='black',width=0.35)


axes[0].set_title('Survived Passenger by class group')
axes[0].set_ylabel('Survival relative frequemcy by ticket class')
axes[0].set_xlabel('passenger class')
axes[0].legend(['Deceased (0)','Survived (1)'])
axes[0].grid(axis='y', linestyle='--',alpha=0.7)
plt.tight_layout()
plt.show()


