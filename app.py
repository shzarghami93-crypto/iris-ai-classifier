import tkinter as tk 
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import matplotlib.pyplot as plt
import seaborn as sns

import numpy as np

from sklearn.metrics import accuracy_score, precision_score, confusion_matrix

data=pd.read_excel("iris_dataset.xlsx")
train,test=train_test_split(data,test_size=0.2)
train.to_excel("train.xlsx",index=False)
test.to_excel("test.xlsx",index=False)
x=train[["SepalLengthCm"	,"SepalWidthCm",	"PetalLengthCm",	"PetalWidthCm"]]
y=train["Species"]

model=LogisticRegression()
model.fit(x,y)

test_x=test[["SepalLengthCm","SepalWidthCm","PetalLengthCm","PetalWidthCm"]]
test_y=test["Species"]

pred=model.predict(test_x)

cm=confusion_matrix(test_y,pred)

def click():
    global img
    sl=float(e1.get())
    sw=float(e2.get())
    pl=float(e3.get())
    pw=float(e4.get())

    pred=model.predict(np.array([sl,sw,pl,pw]).reshape((1,-1)))[0]
    result.config(text='answer:' +pred)


############################################################################
screen=tk.Tk()
screen.geometry("400x600")
screen.config(bg="#79CFF4")
screen.title('iris ai')
screen.iconbitmap('iris_classifier.ico')

e1=tk.Entry()
e1.place(x=200,y=100,anchor="center")
l1=tk.Label(text="	SepalLengthCm",bg="#79CFF4").place(x=80,y=100,anchor="center")


e2=tk.Entry()
e2.place(x=200,y=150,anchor="center")
l2=tk.Label(text='SepalWidthCm',bg="#79CFF4").place(x=100,y=150,anchor="center")


e3=tk.Entry()
e3.place(x=200,y=200,anchor="center")
l3=tk.Label(text='PetalLengthCm',bg="#79CFF4").place(x=100,y=200,anchor="center")



e4=tk.Entry()
e4.place(x=200,y=250,anchor="center")
l4=tk.Label(text="PetalWidthCm",bg="#79CFF4").place(x=100,y=250,anchor="center")

result=tk.Label(screen,text="",bg="#79CFF4",font=("Arial",12))
result.place(x=200,y=420,anchor="center")


b=tk.Button(text="click me",command=click).place(x=200,y=350,anchor="center")



screen.mainloop()