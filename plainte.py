from tkinter import*
app = Tk()

def somm():
    
    res.config(text=str(int(nb1.get())+int(nb2.get())))
nb1 = StringVar()
nb2 = StringVar()
n1 = Entry(app, textvariable=nb1)
n1.pack()
n2 = Entry(app,textvariable=nb2)
n2.pack()
res  = Label(app,text="valeure")
res.pack()

btn = Button(app,text="calculer",command=somm)
btn.pack()

app.mainloop()