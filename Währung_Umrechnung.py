from tkinter import*

class Umrechner(Frame):
    def __init__(self, master=NONE):
        super().__init__(master)
        self.master = master
        self.master.geometry("600x400")
        
        self.label = Label(self, text="Rechne eine ausgewählte Währung um.")
        self.label.pack(pady=50)

        self.betrag_label = Label(self, text="Betrag")
        self.betrag_label.pack(pady=50)
        self.e1 = Entry(self)
        self.e1.pack()

        self.wechsel_label = Label(self, text="Wechsel")
        self.e2 = Entry(self)
        self.e2.pack()

        self.button = Button(self, text="Umrechnen", command=self.show_result)
        self.button.pack(pady=50)
     
        self.result_label = Label(self, text="")
        self.result_label.pack()

        self.pack()

    def show_result(self):
        betrag = float(self.e1.get())   # mit get bekommt man die Eingabe des Nutzers
        wechsel = float(self.e2.get())

        ergebnis = betrag * wechsel

        self.result_label.config(text=f"Ergebnis: {ergebnis}")




window = Tk()
window.title("Umrechner")
app = Umrechner(window)
window.mainloop()