from operator import index
from unittest.mock import inplace

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

#pandas = biblioteca construita peste numpy pentru gestiunea datelor rabelare (randur si coloane)
#expune 2 tipuri de date:
#1. Series = date unidimensionale
#2. DataFrame = date bidimensionale (foaia de calcul)

#series

s = pd.Series([10,20,30], index = ["a", "b", "c"])

df = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Carol'],
    'Age':[25,32,41],
    'Salary':[5000,6200,8000]
})

#print(df)
df = pd.read_csv("./employees.csv", index_col=0)

print(df)

#proprietati pe df
print("\n\n\n\n------DF head-----------\n",df.head()) #primele 5 randuri din df
print("\n\n\n\n---------DF tail---------\n",df.tail()) #ultiele 5 randuri
print("\n\n\n\n-----------DF info-------\n", df.info()) #structura df cu tipuri de date si valori null
print("\n\n-----DF describe--------\n", df.describe()) #statistici simple cu proivire la date
print("DF shape\n", df.shape)
print("DF columns\n", df.columns)
print("DF index\n", df.index)

#accesul la date - operatorul utilizat este cel de indexare
#coloane
ages = df["Age"] #extragerea datelor de pe o singura coloana
subset = df[["Name", "Salary"]] #extragerea datelor de pe 2 coloane

#randuri - folosind indecsi -- iloc = index location
df.iloc[0] #first row
df.iloc[0:3] #first 3 rows

#loc - regasire folosind label sau indice asociat in mod default
df.loc[1]
df.loc[1:3, ["Name", "Salary"]]

#filtrare folosind conditii boolean
df[df["Age"] > 30]
#sau conditii inlantuite
df[(df["Salary"] > 6000) & (df["Age"] < 40)]

#modificarea datelor din df
df["TaxedSalary"] = df["Salary"] * 0.9 #adauga o coloana noua numita TaxedSalary

# df.rename(columns={'Salary': 'GrossSalary'}, inplace=True)
# df.rename(columns={'GrossSalary': 'Salary'}, inplace=True) #am modificat la loc

#stergerea coloanelor
df.drop(columns = ["TaxedSalary"], inplace=True) #inplace face modificarile direct, fara sa mai fim nevoiti sa facem o noua variabila pt df-ul modificat
#stergerea randurilor
df.drop(index=[1], inplace=True)

#sanitizarea datelor
count = df.isna().sum()
print(count)
#cand vb de sanitizarea datelor ne vom regasi intr-unul din cele 2 scenarii:
# - avem date numerice => celulele lipsa se completeaza de regula cu media pe coloana sau o valoare convenabil aleasa
#- avem dat ecategorice(strings) =>celulele lipsa se completeaza de regula cu modulul (cea mai frecvent intalnita valoare pe o coloana) sau o valoare convenabil aleasa

#pt sanitizare fie vom sterge coloanele sau randurile cu valori lipsa, fie le completam
df.dropna() #drop any row with NaN
df.dropna(axis=1) #drop any column with NaN

df.fillna(0)
replace = df["Salary"].mean()
df["Salary"].fillna(replace,inplace=True)

#transformari de date
#vectorizata
df["AgeInMonths"] = df["Age"] * 12

#lambda si apply
df["IncomeBracket"] = df["Salary"].apply(lambda x: "High" if x > 6000 else "Low")

#metode din strings
df["Name"] = df["Name"].str.upper()


#statistica
#centrarea datelor => translatarea intregului set de date in raport cu o valoare ............ sa iei diecare elemet si sa scazi din el media
df["Salary_Centered"] = df["Salary"]  - df["Salary"].mean



#scalarea datelor => presupune sa aduci variabile la acelasi ordin de marime



#standardicarea datelor = centrare + scalare
df["Salary_std"] = (df["Salary"] - df["Salary"].mean()) /df["Salary"].std()

df["Salary"].mean()
df["Salary"].median()