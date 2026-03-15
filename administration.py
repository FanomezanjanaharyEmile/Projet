from tkinter import*
from tkinter import ttk, messagebox
import sqlite3
import os
import time
import random


class Vent:
    def __init__(self, root):

        self.root = root
        self.root.title("Client")
        self.root.geometry("1350x650+0+0")
        self.root.config(bg = 'cyan')


if __name__ == "__main__":

    root = Tk()
    obj = Vent(root)
    root.mainloop()