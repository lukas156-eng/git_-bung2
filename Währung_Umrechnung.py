from tkinter import*

class Umrechner(Frame):
    def __init__(self, master=NONE):
        super().__init__(master)
        self.master = master
        self.master.geometry("300x300")

        self.language = "de"

        self.sprachen_button = Button(self, text="Wandle die Sprache um:", command=self.change_language)
        self.sprachen_button.pack(pady=10)
        
        self.label = Label(self, text="Rechne eine ausgewählte Währung um.")
        self.label.pack(pady=10)

        self.betrag_label = Label(self, text="Betrag€")
        self.betrag_label.pack(pady=10)
        self.e1 = Entry(self)
        self.e1.pack()

        self.wechsel_label = Label(self, text="Wechsel")
        self.wechsel_label.pack(pady=10)
        self.e2 = Entry(self)
        self.e2.pack()

        self.button = Button(self, text="Umrechnen", command=self.show_result)
        self.button.pack(pady=10)

     
        self.result_label = Label(self, text="")
        self.result_label.pack()

        self.pack()

    def show_result(self):
        betrag = float(self.e1.get())   # mit get bekommt man die Eingabe des Nutzers
        wechsel = self.e2.get().upper()

        if wechsel == "YEN":
            ergebnisyen = betrag * 183.07
            
            self.result_label.config(text=f"Ergebnis: {ergebnisyen:.2f}¥")

        elif wechsel == "USD":
            ergebnisus = betrag * 1.16
            self.result_label.config(text=f"Ergebnis: {ergebnisus:.2f}$")

        
    def change_language(self):
        if self.language == "de":
            self.language = "en"
            self.sprachen_button.config(text="Change the language:")
            self.label.config(text="Convert a selected currency.")
            self.betrag_label.config(text="Amount€")
            self.wechsel_label.config(text="Change (lowercase)")
            self.button.config(text="convert")
        else:
            self.language = "de"
            self.sprachen_button.config(text="Wandle die Sprache um:")
            self.label.config(text="Rechne eine ausgewählte Währung um.")
            self.betrag_label.config(text="Betrag€")
            self.wechsel_label.config(text="Wechsel (kleingeschrieben)")
            self.button.config(text="Umrechnen")


window = Tk()
window.title("Umrechner")
app = Umrechner(window)
window.mainloop()