import pandas as pd
import matplotlib.pyplot as plt

#data loading
df=pd.read_csv(r"C:\Users\DELL\Downloads\Titanic-Dataset.csv")

print(df['Age'].isnull().sum())
print(df['Embarked'].isnull().sum())
print(df['Cabin'].isnull().sum())

#data cleaning
df['Age']=df['Age'].fillna(df['Age'].mean())
df['Embarked']=df['Embarked'].fillna(df['Embarked'].mode()[0])
df=df.drop('Cabin',axis=1)

print(df['Age'].isnull().sum())
print(df['Embarked'].isnull().sum())

#Survival rate by gender
Survival_by_gender=df.groupby('Sex')['Survived'].mean()
#Survival rate by class
Survival_by_class=df.groupby('Pclass')['Survived'].mean()
#Average age of survivors vs non-survivors
avg_age_by_survival_status=df.groupby('Survived')['Age'].mean()

plt.bar(Survival_by_gender.index,Survival_by_gender.values,color=['pink','lightblue'])
plt.title('Survival rate by gender')
plt.xlabel('Gender')
plt.ylabel('Survival rate')
plt.show()

plt.bar(Survival_by_class.index,Survival_by_class.values,color=['gold','silver','brown'])
plt.title('Survival by Class')
plt.xlabel('Class')
plt.ylabel('Survival Rate')
plt.show()

Survived_Ages = df[df['Survived'] == 1]['Age']
died_ages=df[df['Survived']==0]['Age']
plt.hist(Survived_Ages,bins=20,alpha=0.5,label='Survived',color='Green')
plt.hist(died_ages,bins=20,alpha=0.5,label='Died',color='Red')
plt.xlabel('Age')
plt.ylabel('Number of passangers')
plt.legend()
plt.show()