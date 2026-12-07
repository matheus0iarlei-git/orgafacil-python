import tkinter as tk
from tkinter import ttk


class Aplicacao(tk.Tk):

    def __init__(self, sistema):
        super().__init__()

        self.sistema = sistema

        self.title("OrçaFácil")
        self.geometry("1100x700")
        self.minsize(900, 600)

        self.configurar_estilo()

    def configurar_estilo(self):
        estilo = ttk.Style(self)
        estilo.theme_use("clam")

        estilo.configure(
            "TFrame",
            background="#F5F5F7"
        )

        estilo.configure(
            "TLabel",
            background="#F5F5F7",
            foreground="#252333",
            font=("Segoe UI", 11)
        )