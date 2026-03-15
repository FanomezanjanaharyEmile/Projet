from tkinter import*
from tkinter import ttk, messagebox
import sqlite3
import os
import time


class Reservation:
    def __init__(self, root):

        self.root = root
        self.root.title("Reservation")
        self.root.geometry("1350x650+0+0")
        self.root.config(bg = 'cyan')

    # création de base de donées des getions
        con = sqlite3.connect(database=r"D:/gest/reserve.db")
        cur = con.cursor()
        cur.execute("CREATE TABLE IF NOT EXISTS reserv(Nom TEXT INTEGER PRIMARY KEY,marque TEXT,quantite INTEGER,PU TEXT,puni TEXT)")
        con.commit()
        con.close()

        # détais des gestions
        self.frm_det = LabelFrame(self.root, text="details du client",font=("text new roman",15,"bold"), bg="cyan",width=1335,height=635)
        self.frm_det.place(x=10,y=10)
        
        # zone d'entré du produit
        #fram saisie
        self.frm_saisie = Frame(self.frm_det,width=480,height=510,bg="cyan",bd=2,relief=RAISED)
        self.frm_saisie.place(x=10,y=10)

        #zone de saisie       
        self.lbl_matr = Label(self.frm_saisie,text="Nom du produit",font=("Nom du produit",13,"bold"),bg="cyan")
        self.lbl_matr.place(x=5,y=10)
        self.var_nom_prod = StringVar()
        self.txt_matr = Entry(self.frm_saisie,textvariable=self.var_nom_prod,font=("text new roman",15,"bold"),width=30)
        self.txt_matr.place(x=5,y=50)

        self.lbl_dsg = Label(self.frm_saisie,text="marque",font=("text new roman",13,"bold"),bg="cyan")
        self.lbl_dsg.place(x=5,y=90)
        self.var_marque = StringVar()
        self.txt_matr = Entry(self.frm_saisie,textvariable=self.var_marque,font=("text new roman",15,"bold"),width=30)
        self.txt_matr.place(x=5,y=130)

        self.lbl_dsg = Label(self.frm_saisie,text="quantité",font=("text new roman",13,"bold"),bg="cyan")
        self.lbl_dsg.place(x=5,y=170)
        self.var_quant = StringVar()
        self.txt_matr = Entry(self.frm_saisie,textvariable=self.var_quant,font=("text new roman",15,"bold"),width=30)
        self.txt_matr.place(x=5,y=210)

        self.lbl_dsg = Label(self.frm_saisie,text="Paquet/unité",font=("text new roman",13,"bold"),bg="cyan")
        self.lbl_dsg.place(x=5,y=240)

        self.var_pu = StringVar()
        self.lbl_nom = ttk.Combobox(self.frm_saisie,values=["paquet","unité"],textvariable=self.var_pu,font=("text new roman",13,"bold"))
        self.lbl_nom.place(x=5,y=270)

        self.lbl_prix_unit = Label(self.frm_saisie,text="Prix Unitaire",font=("text new roman",13,"bold"),bg="cyan")
        self.lbl_prix_unit.place(x=5,y=310)
        self.var_prix_unit = StringVar()
        self.txt_prix_unit = Entry(self.frm_saisie,textvariable=self.var_prix_unit,font=("text new roman",15,"bold"),width=30)
        self.txt_prix_unit.place(x=5,y=340)


        #fram bouton
        self.frm_rech = LabelFrame(self.frm_det, text="Rechercher par", font=("text new roman",15,"bold"), width=820,height=80)
        self.frm_rech.place(x=500,y=10)
        self.var_typ_rech = StringVar()
        self.type_rech = ttk.Combobox(self.frm_rech,textvariable=self.var_typ_rech ,values=["nom du produit","Marque"])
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
        self.client_list = ttk.Treeview(self.frm_tree, columns=("Nom de produit","Marque","Quantité","Paquet ou Unité","Prix Unitaire"),xscrollcommand=scr_x.set,yscrollcommand=scr_y.set)
        scr_x.config(command=self.client_list.xview)
        scr_y.config(command=self.client_list.yview)
        
        self.client_list.heading("Nom de produit",text="Nom de produit",anchor=W)
        self.client_list.heading("Marque",text="Marque",anchor=W)
        self.client_list.heading("Quantité",text="Quantité",anchor=W)
        self.client_list.heading("Paquet ou Unité",text="Paquet ou Unité",anchor=W)
        self.client_list.heading("Prix Unitaire",text="Prix Unitaire",anchor=W)        
        self.client_list["show"]="headings"
        self.client_list.pack(fill=BOTH,expand=1)

        # zone bouton
        self.frm_bouton = Frame(self.frm_det,bg="cyan",bd=2,relief=RAISED)
        self.frm_bouton.place(x=0,y=525,width=490,height=78)
        self.btn_ajout = Button(self.frm_bouton, text="ajouter",command=self.ajouter, bg = "green", font=("text new roman",15,"bold")).place(x=10, y=5)
        self.btn_mod = Button(self.frm_bouton, text="modifier",command=self.modifier, bg = "orange", font=("text new roman",15,"bold")).place(x=117, y=5)
        self.btn_supr = Button(self.frm_bouton, text="suprimer", command=self.suprimer, bg = "red", font=("text new roman",15,"bold")).place(x=230, y=5)
        self.btn_reini = Button(self.frm_bouton, text="reinitialiser",command=self.reinit, bg = "lightgray", font=("text new roman",15,"bold")).place(x=350, y=5)        
        self.btn_reini = Button(self.root, text="<--",command=self.retour, bg = "red", font=("text new roman",15,"bold")).place(x=5, y=2,height=15)        


        # appele de fonction info
        self.client_list.bind("<ButtonRelease-1>",self.info)
        self.afficher()
    def retour(self):
        self.root.destroy()
        os.system("python D:/gest/homme.py")

    def recherche(self):
        pass 
    def afficher(self):
        con = sqlite3.connect(database=r"D:/gest/reserve.db")
        cur = con.cursor()
        try:
            cur.execute("select * from reserv")
            rows = cur.fetchall()
            self.client_list.delete(*self.client_list.get_children())
            for row in rows:
                self.client_list.insert("",END,values=row)

        except Exception as ex :
            messagebox.showerror("eurreure", f"tsy mety {str(ex)}")


    def ajouter(self):
        con = sqlite3.connect(database=r"D:/gest/reserve.db")
        cur = con.cursor()

        try:
            if self.var_nom_prod.get()=="" or self.var_marque.get()=="" or self.var_quant.get()=="":
                messagebox.showerror("Erreure", "veuillez remplire le champ obligatoire")
            else:
                cur.execute("select * from reserv where Nom =?",(self.var_nom_prod.get(),))
                row = cur.fetchone()
                if row !=None:
                    messagebox.showerror("Erreure", "le client existe deja")
                else:
                    cur.execute("insert into reserv(Nom ,marque ,quantite ,PU ,puni ) values(?,?,?,?,?)",(
                        self.var_nom_prod.get(),
                        self.var_marque.get(),
                        self.var_quant.get(),
                        self.var_pu.get(),
                        self.var_prix_unit.get()
                        
                    ))
                    con.commit()
                    con.close()
                    messagebox.showinfo("Succes", "client ajouter")
                    self.afficher()
                    self.reinit()
        except Exception as ex :
            messagebox.showerror("eurreure", f"tsy mety {str(ex)}")
    
    def info(self, ev):
        self.txt_matr.config(state="readonly")
        r = self.client_list.focus()
        contenue = self.client_list.item(r)
        row = contenue["values"]
        self.var_nom_prod.set(row[0])
        self.var_marque.set(row[1])
        self.var_quant.set(row[2])
        self.var_pu.set(row[3])
        self.var_prix_unit.set(row[4])
        
    def modifier(self):
        con = sqlite3.connect(database=r"D:/gest/reserve.db")
        cur = con.cursor()
        try:
            op = messagebox.askyesno("Succes", "modifier")
            if op == True:
                cur.execute("update reserv set marque=? ,quantite=? ,PU=? ,puni=? where Nom=?",(
                self.var_marque.get(),
                self.var_quant.get(),
                self.var_pu.get(),
                self.var_prix_unit.get(),
                self.var_nom_prod.get(),
                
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
            cur.execute("delete from reserv where Nom = ?",(self.var_nom_prod.get(),))
            con.commit()
            con.close()
            
            self.afficher()
            self.reinit()
    def reinit(self):
        self.var_nom_prod.set("")
        self.var_marque.set("")
        self.var_quant.set("")
        self.var_pu.set("")
        self.var_prix_unit.set("")
        
if __name__ == "__main__":

    root = Tk()
    obj = Reservation(root)
    root.mainloop()