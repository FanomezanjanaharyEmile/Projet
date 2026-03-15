from tkinter import*
from tkinter import ttk, messagebox
import sqlite3
import os
import time
import random


class Client:
    def __init__(self, root):

        self.root = root
        self.root.title("Client")
        self.root.geometry("1350x650+0+0")
        self.root.config(bg = 'cyan')
        

        

        #creation base de donner
        con = sqlite3.connect(database=r"D:/gest/reserve.db")
        cur = con.cursor()
        cur.execute("CREATE TABLE IF NOT EXISTS kilia(Matricule INTEGER PRIMARY KEY,DSG TEXT,Nom TEXT,Prénom TEXT,Pays TEXT,Adresse TEXT,Poste TEXT,TYpe_Identité TEXT,N°_Identité TEXT,Email TEXT,Mobile TEXT)")
        con.commit()
        con.close()
        
        
        #details de client
        self.frm_det = LabelFrame(self.root, text="details du client",font=("text new roman",15,"bold"), bg="cyan",width=1335,height=635)
        self.frm_det.place(x=10,y=10)

        #fram saisie
        self.frm_saisie = Frame(self.frm_det,width=480,height=510,bg="cyan",bd=2,relief=RAISED)
        self.frm_saisie.place(x=10,y=10)
        #zone de saisie
        
        self.lbl_matr = Label(self.frm_saisie,text="Matricul",font=("text new roman",13,"bold"),bg="cyan")
        self.lbl_matr.place(x=5,y=10)
        self.var_matr = StringVar()
        x= random.randint(1000000,9999999)
        self.var_matr.set(str(x))
        self.txt_matr = Entry(self.frm_saisie,textvariable=self.var_matr,font=("text new roman",15,"bold"),width=30)
        self.txt_matr.place(x=130,y=10)
        
        self.lbl_dsg = Label(self.frm_saisie,text="DS/G",font=("text new roman",13,"bold"),bg="cyan")
        self.lbl_dsg.place(x=5,y=50)

        self.var_dsg = StringVar()
        self.txt_dsg = Entry(self.frm_saisie,textvariable=self.var_dsg,font=("text new roman",15,"bold"))
        self.txt_dsg.place(x=130,y=50,width=336)
        
        self.lbl_nom = Label(self.frm_saisie,text="Nom",font=("text new roman",13,"bold"),bg="cyan")
        self.lbl_nom.place(x=5,y=90)
        self.var_nom = StringVar()
        self.txt_nom = Entry(self.frm_saisie,textvariable=self.var_nom,font=("text new roman",15,"bold"))
        self.txt_nom.place(x=130,y=90,width=336)
        
        self.lbl_prenom = Label(self.frm_saisie,text="Prénom",font=("text new roman",13,"bold"),bg="cyan")
        self.lbl_prenom.place(x=5,y=130)
        self.var_prenom = StringVar()
        self.txt_prenom = Entry(self.frm_saisie,textvariable=self.var_prenom,font=("text new roman",15,"bold"))
        self.txt_prenom.place(x=130,y=130,width=336)
        
        self.lbl_pays = Label(self.frm_saisie,text="Pays",font=("text new roman",13,"bold"),bg="cyan")
        self.lbl_pays.place(x=5,y=170)
        self.var_pays = StringVar()
        self.txt_pays = Entry(self.frm_saisie,textvariable=self.var_pays,font=("text new roman",15,"bold"))
        self.txt_pays.place(x=130,y=170,width=336)
        
        self.lbl_adress = Label(self.frm_saisie,text="Adress",font=("text new roman",13,"bold"),bg="cyan")
        self.lbl_adress.place(x=5,y=210)
        self.var_adress = StringVar()
        self.txt_adress = Entry(self.frm_saisie,textvariable=self.var_adress,font=("text new roman",15,"bold"))
        self.txt_adress.place(x=130,y=210,width=336)
        
        self.lbl_post = Label(self.frm_saisie,text="Code postal",font=("text new roman",13,"bold"),bg="cyan")
        self.lbl_post.place(x=5,y=250)
        self.var_post = StringVar()
        self.txt_post = Entry(self.frm_saisie,textvariable=self.var_post,font=("text new roman",15,"bold"))
        self.txt_post.place(x=130,y=250,width=336)
        
        self.lbl_idt = Label(self.frm_saisie,text="Type identité",font=("text new roman",13,"bold"),bg="cyan")
        self.lbl_idt.place(x=5,y=290)
        self.var_idt = StringVar()
        self.txt_idt = ttk.Combobox(self.frm_saisie,values=["CIN","Passport"],textvariable=self.var_idt,font=("text new roman",13,"bold"))
        self.txt_idt.current(0)
        self.txt_idt.place(x=130,y=290,width=336)
        
        self.lbl_numid = Label(self.frm_saisie,text="N° identité",font=("text new roman",13,"bold"),bg="cyan")
        self.lbl_numid.place(x=5,y=340)
        self.var_numid = StringVar()
        self.txt_numid = Entry(self.frm_saisie,textvariable=self.var_numid,font=("text new roman",15,"bold"))
        self.txt_numid.place(x=130,y=340,width=336)
        
        self.lbl_email = Label(self.frm_saisie,text="Email",font=("text new roman",13,"bold"),bg="cyan")
        self.lbl_email.place(x=5,y=400)
        self.var_email = StringVar()
        self.txt_email = Entry(self.frm_saisie,textvariable=self.var_email,font=("text new roman",15,"bold"))
        self.txt_email.place(x=130,y=400,width=336)
        
        self.lbl_mobil = Label(self.frm_saisie,text="Mobil",font=("text new roman",13,"bold"),bg="cyan")
        self.lbl_mobil.place(x=5,y=450)
        self.var_mobil = StringVar()
        self.txt_mobil = Entry(self.frm_saisie,textvariable=self.var_mobil,font=("text new roman",15,"bold"))
        self.txt_mobil.place(x=130,y=450,width=336)
    
        #fram bouton
        self.frm_rech = LabelFrame(self.frm_det, text="Rechercher par", font=("text new roman",15,"bold"), width=820,height=80)
        self.frm_rech.place(x=500,y=10)
        self.var_typ_rech = StringVar()
        self.type_rech = ttk.Combobox(self.frm_rech,textvariable=self.var_typ_rech ,values=["nom","N° identité","Mobile"])
        self.type_rech.current(0)
        self.type_rech.place(x=5,y=14)
        self.var_rech = StringVar()
        self.txt_rech = Entry(self.frm_rech,textvariable=self.var_rech,font=("text new roman",15,"bold"))
        self.txt_rech.place(x=190,y=10,width=336)
        self.btn_rech = Button(self.frm_rech, text="Rechercher",command=self.recherche,font=("text new roman",15,"bold"),bg="lightgray",relief=RAISED).place(x=550,y=5)
        self.btn_tous = Button(self.frm_rech, text="Tous",command=self.afficher,font=("text new roman",15,"bold"),bg="lightgray",relief=RAISED).place(x=720,y=5)

        #fram treeview
        self.frm_table = Frame(self.frm_det, width=820, height=500, relief=RAISED,bd=2,bg="cyan")
        self.frm_table.place(x=500,y=100)
        self.frm_tree = Frame(self.frm_table, relief=RAISED,bd=2)
        self.frm_tree.place(x=5,y=5, width=810, height=490) 
        scr_x = Scrollbar(self.frm_tree,orient=HORIZONTAL)
        scr_x.pack(side=BOTTOM,fill=X)
        scr_y = Scrollbar(self.frm_tree,orient=VERTICAL)
        scr_y.pack(side=RIGHT,fill=Y)
        self.client_list = ttk.Treeview(self.frm_tree, columns=("Matricule","DSG","Nom","Prénom","Pays","Adresse","Code Postale","TYpe Identité","N° Identité","Email","Mobile"),xscrollcommand=scr_x.set,yscrollcommand=scr_y.set)
        scr_x.config(command=self.client_list.xview)
        scr_y.config(command=self.client_list.yview)
        
        self.client_list.heading("Matricule",text="Matricule",anchor=W)
        self.client_list.heading("DSG",text="DSG",anchor=W)
        self.client_list.heading("Nom",text="Nom",anchor=W)
        self.client_list.heading("Prénom",text="Prénom",anchor=W)
        self.client_list.heading("Pays",text="Pays",anchor=W)
        self.client_list.heading("Adresse",text="Adresse",anchor=W)
        self.client_list.heading("Code Postale",text="Code Postale",anchor=W)
        self.client_list.heading("TYpe Identité",text="TYpe Identité",anchor=W)
        self.client_list.heading("N° Identité",text="N° Identité",anchor=W)
        self.client_list.heading("Email",text="Email",anchor=W)
        self.client_list.heading("Mobile",text="Mobile",anchor=W)
        self.client_list["show"]="headings"
        self.client_list.pack(fill=BOTH,expand=1)
        

        #fra bouton
        self.btn_reini = Button(self.root, text="<--",command=self.retour, bg = "red", font=("text new roman",15,"bold")).place(x=5, y=2,height=15)      
        self.frm_bouton = Frame(self.frm_det,bg="cyan",bd=2,relief=RAISED)
        self.frm_bouton.place(x=0,y=525,width=490,height=78)
        self.btn_ajout = Button(self.frm_bouton, text="ajouter",command=self.ajouter, bg = "green", font=("text new roman",15,"bold")).place(x=10, y=5)
        self.btn_mod = Button(self.frm_bouton, text="modifier",command=self.modifier, bg = "orange", font=("text new roman",15,"bold")).place(x=117, y=5)
        self.btn_supr = Button(self.frm_bouton, text="suprimer", command=self.suprimer, bg = "red", font=("text new roman",15,"bold")).place(x=230, y=5)
        self.btn_reini = Button(self.frm_bouton, text="reinitialiser",command=self.reinit, bg = "lightgray", font=("text new roman",15,"bold")).place(x=350, y=5)        
        self.client_list.bind("<ButtonRelease-1>",self.info)
        self.afficher()

    def ajouter(self):
        con = sqlite3.connect(database=r"D:/gest/reserve.db")
        cur = con.cursor()

        try:
            if self.var_nom.get()=="" or self.var_prenom.get()=="" or self.var_numid.get()=="":
                messagebox.showerror("Erreure", "veuillez remplire le champ obligatoire")
            else:
                cur.execute("select * from kilia where Matricule =?",(self.var_matr.get(),))
                row = cur.fetchone()
                if row !=None:
                    messagebox.showerror("Erreure", "le client existe deja")
                else:
                    cur.execute("insert into kilia(Matricule,DSG,Nom,Prénom,Pays,Adresse,Poste,TYpe_Identité,N°_Identité,Email,Mobile) values(?,?,?,?,?,?,?,?,?,?,?)",(
                        self.var_matr.get(),
                        self.var_dsg.get(),
                        self.var_nom.get(),
                        self.var_prenom.get(),
                        self.var_pays.get(),
                        self.var_adress.get(),
                        self.var_post.get(),
                        self.var_idt.get(),
                        self.var_numid.get(),
                        self.var_email.get(),
                        self.var_mobil.get()
                    ))
                    con.commit()
                    con.close()
                    messagebox.showinfo("Succes", "client ajouter")
                    self.afficher()
                    self.reinit()
        except Exception as ex :
            messagebox.showerror("eurreure", f"tsy mety {str(ex)}")

    def retour(self):
        self.root.destroy()
        os.system("python D:/gest/homme.py")

    def afficher(self):
        con = sqlite3.connect(database=r"D:/gest/reserve.db")
        cur = con.cursor()
        try:
            cur.execute("select * from kilia")
            rows = cur.fetchall()
            self.client_list.delete(*self.client_list.get_children())
            for row in rows:
                self.client_list.insert("",END,values=row)

            


        except Exception as ex :
            messagebox.showerror("eurreure", f"tsy mety {str(ex)}")
    def info(self, ev):
        r = self.client_list.focus()
        contenue = self.client_list.item(r)
        row = contenue["values"]
        self.var_matr.set(row[0])
        self.var_dsg.set(row[1])
        self.var_nom.set(row[2])
        self.var_prenom.set(row[3])
        self.var_pays.set(row[4])
        self.var_adress.set(row[5])
        self.var_post.set(row[6])
        self.var_idt.set(row[7])
        self.var_numid.set(row[8])
        self.var_email.set(row[9])
        self.var_mobil.set(row[10])

    def reinit(self):
        x= random.randint(1000000,9999999)
        self.var_matr.set(str(x))
        
        self.var_dsg.set("")
        self.var_nom.set("")
        self.var_prenom.set("")
        self.var_pays.set("")
        self.var_adress.set("")
        self.var_post.set("")
        self.var_idt.set("")
        self.var_numid.set("")
        self.var_email.set("")
        self.var_mobil.set("")

    def modifier(self):
        con = sqlite3.connect(database=r"D:/gest/reserve.db")
        cur = con.cursor()
        try:
            op = messagebox.askyesno("Succes", "Modifier")
            if op == True:
                cur.execute("update kilia set DSG=?,Nom=?,Prénom=?,Pays=?,Adresse=?,Poste=?,TYpe_Identité=?,N°_Identité=?,Email=?,Mobile=? where Matricule=?",(
                        
                        self.var_dsg.get(),
                        self.var_nom.get(),
                        self.var_prenom.get(),
                        self.var_pays.get(),
                        self.var_adress.get(),
                        self.var_post.get(),
                        self.var_idt.get(),
                        self.var_numid.get(),
                        self.var_email.get(),
                        self.var_mobil.get(),
                        self.var_matr.get(),
                         
                ))
                con.commit()
                con.close()
            
                self.afficher()
                self.reinit()
            
            
        except Exception as ex :
            messagebox.showerror("eurreure", f"tsy mety {str(ex)}")

    def suprimer(self):
        con = sqlite3.connect(database=r"D:/gest/reserve.db")
        cur = con.cursor()
        op = messagebox.askyesno("attention", "voulez-vous suprimer ?")
        if op == True:
            cur.execute("delete from kilia where Matricule = ?",(self.var_matr.get(),))
            con.commit()
            con.close()
            
            self.afficher()
            self.reinit()
    def recherche(self):
        con = sqlite3.connect(database=r"D:/gest/reserve.db")
        cur = con.cursor()
        try:
            if self.var_rech.get()=="":
                messagebox.showerror("erreure", "veuillez rempire le champ recherche")
            else:
                cur.execute("select * from kilia where nom = ?", (self.var_rech.get(),))
                rows = cur.fetchall()
                if len(rows)!=0:
                    self.client_list.delete(*self.client_list.get_children())
                    for row in rows:
                        self.client_list.insert("",END,values=row)
                else:
                    messagebox.showerror("erreure", "tsy misy")

        except Exception as ex :
            messagebox.showerror("eurreure", f"tsy mety {str(ex)}")

if __name__ == "__main__":

    root = Tk()
    obj = Client(root)
    root.mainloop()