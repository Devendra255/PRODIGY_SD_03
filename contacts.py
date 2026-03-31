import customtkinter
import pickle
import os

class Contacts:
    def __init__(self, cid:int, name:str, number:int, email:str):
        self.id = cid
        self.name = name
        self.number = number
        self.email = email

    def get(self, attr):
        if attr == "cid":
            return self.id
        if attr == "name":
            return self.name
        if attr == "number":
            return self.number
        if attr == "email":
            return self.email
        return "wrong attr"

    def set(self, attr, val):
        if attr == "cid":
            self.id = val
            return 0
        if attr == "name":
            self.name = val
            return 0
        if attr == "number":
            self.number = val
            return 0
        if attr == "email":
            self.email = val
            return 0
        return 1

class App(customtkinter.CTk):
    def __init__(self):
        super().__init__()

        self.title("My Contacts")
        self.geometry("700x700")
        self.grid_columnconfigure(0, weight=1)

        self.con = self.load_contacts()

        initial_radio_val = self.con[0].get("cid") if self.con else 1
        self.radio_var = customtkinter.IntVar(value=initial_radio_val)

        self.option_frame = customtkinter.CTkFrame(self, height=50)
        self.option_frame.grid_columnconfigure(0, weight=1)
        self.option_frame.grid(row=0, column=0, padx=10, pady=(10, 0), sticky="new", columnspan=2)

        self.new_contact = customtkinter.CTkButton(self.option_frame, text="New Contact", command=self.newContact)
        self.delete_contact = customtkinter.CTkButton(self.option_frame, text="Delete Contact", command=self.deletContact)
        self.edit_contact = customtkinter.CTkButton(self.option_frame, text="Edit Contact", command=self.editContact)
        self.new_contact.grid(row=0, column=2, padx=10, pady=10, sticky="ne")
        self.edit_contact.grid(row=0, column=1, padx=10, pady=10)
        self.delete_contact.grid(row=0, column=0, padx=10, pady=10, sticky="nw")

        self.update()
        self.info_frame = customtkinter.CTkFrame(self, height=self.winfo_height()-130)
        self.info_frame.grid_columnconfigure(0, weight=1)
        self.info_frame.grid(row=1, column=1, padx=10, pady=(10, 0), sticky="nswe")
        self.nameLabel = customtkinter.CTkLabel(self.info_frame, text="", width=200)
        self.numLabel = customtkinter.CTkLabel(self.info_frame, text="", width=200)
        self.emailLabel = customtkinter.CTkLabel(self.info_frame, text="", width=200)
        self.nameLabel.grid(row=0, column=0, padx=10, pady=(50, 0), sticky="nswe")
        self.numLabel.grid(row=1, column=0, padx=10, pady=(10, 0), sticky="nswe")
        self.emailLabel.grid(row=2, column=0, padx=10, pady=(10, 0), sticky="nswe")

        self.scrollable_radiobutton_frame = customtkinter.CTkScrollableFrame(self, label_text="Contacts", height=self.winfo_height()-130)
        self.scrollable_radiobutton_frame.grid_columnconfigure(0, weight=1)
        self.radiobuttons = []
        for i, c in enumerate(self.con):
            radiobutton = customtkinter.CTkRadioButton(self.scrollable_radiobutton_frame, text=c.get("name"), variable=self.radio_var, value=c.get("cid"), command=self.radiocall)
            radiobutton.grid(row=i, column=0, padx=10, pady=(10, 0), sticky="w")
            self.radiobuttons.append(radiobutton)

        self.scrollable_radiobutton_frame.grid(row=1, column=0, padx=10, pady=(10, 0), sticky="nswe")

        if self.con:
            self.radiocall()


    def save_contacts(self):
        with open("contacts_save.pkl", "wb") as f:
            pickle.dump(self.con, f)

    def load_contacts(self):
        if os.path.exists("contacts_save.pkl"):
            try:
                with open("contacts_save.pkl", "rb") as f:
                    return pickle.load(f)
            except Exception as e:
                print(f"Error loading file: {e}")
                return []
        return[]

    def radiocall(self):
        for c in self.con:
            if c.get("cid") == self.radio_var.get():
                self.nameLabel.configure(text=c.get("name"))
                self.numLabel.configure(text=c.get("number"))
                self.emailLabel.configure(text=c.get("email"))
                break

    def deletContact(self):
        for i, c in enumerate(self.con):
            if c.get("cid") == self.radio_var.get():
                self.radiobuttons[i].destroy()
                self.radiobuttons.pop(i)
                self.con.remove(c)

                self.save_contacts()

                if not self.con:
                    self.nameLabel.configure(text="")
                    self.numLabel.configure(text="")
                    self.emailLabel.configure(text="")

                break
        # print(len(self.con), len(self.radiobuttons))
        self.update()
        self.info_frame.configure(height=self.winfo_height()-130)
        self.scrollable_radiobutton_frame.configure(height=self.winfo_height()-130)

    def editContact(self):
        for i, c in enumerate(self.con):
            if c.get("cid") == self.radio_var.get():
                cont = c
                n = i
                self.update()
                self.info_frame.configure(height=self.winfo_height()-130)
                self.scrollable_radiobutton_frame.configure(height=self.winfo_height()-130)

                self.edit_frame = customtkinter.CTkFrame(self, height=self.winfo_height()-130)
                self.edit_frame.grid_columnconfigure(0, weight=1)
                self.edit_frame.grid(row=1, column=1, padx=10, pady=(10, 0), sticky="nswe")

                self.nameEntry = customtkinter.CTkEntry(self.edit_frame, placeholder_text=c.get("name"), width=200)
                self.numEntry = customtkinter.CTkEntry(self.edit_frame, placeholder_text=c.get("number"), width=200)
                self.emailEntry = customtkinter.CTkEntry(self.edit_frame, placeholder_text=c.get("email"), width=200)
                self.edit = customtkinter.CTkButton(self.edit_frame, text="Edit", command=lambda: self.changeContact(cont, n))
                self.cancel = customtkinter.CTkButton(self.edit_frame, text="Cancel", command=self.edit_frame.destroy)
                self.errorLabel = customtkinter.CTkLabel(self.edit_frame, text="", text_color="#d36e61")

                self.nameEntry.grid(row=0, column=0, padx=10, pady=(50, 0), sticky="nswe", columnspan=2)
                self.numEntry.grid(row=1, column=0, padx=10, pady=(10, 0), sticky="nswe", columnspan=2)
                self.emailEntry.grid(row=2, column=0, padx=10, pady=(10, 0), sticky="nswe", columnspan=2)
                self.errorLabel.grid(row=3, column=0, padx=10, pady=(10, 0), sticky="nswe", columnspan=2)
                self.edit.grid(row=4, column=0, padx=10, pady=(10, 0), sticky="swe")
                self.cancel.grid(row=4, column=1, padx=10, pady=(10, 0), sticky="swe")
                break

    def changeContact(self, c, i):
        try:
            if self.nameEntry.get() == "" or self.numEntry.get() == "" or self.emailEntry.get() == "":
                self.errorLabel.configure(text="Empty Entry")
                return
            c.set("name", self.nameEntry.get())
            c.set("number", int(self.numEntry.get()))
            c.set("email", self.emailEntry.get())
            self.radiobuttons[i].configure(text=self.nameEntry.get())
            self.edit_frame.destroy()
            self.radiocall()

            self.save_contacts()

            self.update()
            self.info_frame.configure(height=self.winfo_height()-130)
            self.scrollable_radiobutton_frame.configure(height=self.winfo_height()-130)
        except ValueError:
            self.errorLabel.configure(text="Invaled Number")

    def newContact(self):
        self.update()
        self.info_frame.configure(height=self.winfo_height()-130)
        self.scrollable_radiobutton_frame.configure(height=self.winfo_height()-130)

        self.addnew_frame = customtkinter.CTkFrame(self, height=self.winfo_height()-130)
        self.addnew_frame.grid_columnconfigure(0, weight=1)
        self.addnew_frame.grid(row=1, column=1, padx=10, pady=(10, 0), sticky="nswe")
        self.nameEntry = customtkinter.CTkEntry(self.addnew_frame, placeholder_text="name", width=200)
        self.numEntry = customtkinter.CTkEntry(self.addnew_frame, placeholder_text="12345678980", width=200)
        self.emailEntry = customtkinter.CTkEntry(self.addnew_frame, placeholder_text="example@email.com", width=200)
        self.addbutton = customtkinter.CTkButton(self.addnew_frame, text="Add", command=self.addContact)
        self.cancel = customtkinter.CTkButton(self.addnew_frame, text="Cancel", command=self.addnew_frame.destroy)
        self.errorLabel = customtkinter.CTkLabel(self.addnew_frame, text="", text_color="#d36e61")

        self.nameEntry.grid(row=0, column=0, padx=10, pady=(50, 0), sticky="nswe", columnspan=2)
        self.numEntry.grid(row=1, column=0, padx=10, pady=(10, 0), sticky="nswe", columnspan=2)
        self.emailEntry.grid(row=2, column=0, padx=10, pady=(10, 0), sticky="nswe", columnspan=2)
        self.errorLabel.grid(row=3, column=0, padx=10, pady=(10, 0), sticky="nswe", columnspan=2)
        self.addbutton.grid(row=4, column=0, padx=10, pady=(10, 0), sticky="swe")
        self.cancel.grid(row=4, column=1, padx=10, pady=(10, 0), sticky="swe")

    def addContact(self):
        try:
            if self.nameEntry.get() == "" or self.numEntry.get() == "" or self.emailEntry.get() == "":
                self.errorLabel.configure(text="Empty Entry")
                return

            new_cid = max([c.get("cid") for c in self.con]) + 1 if self.con else 1
            self.con.append(
                Contacts(
                    cid=new_cid,
                    name=self.nameEntry.get(),
                    number=self.numEntry.get(),
                    email=self.emailEntry.get()
                )
            )
            radiobutton = customtkinter.CTkRadioButton(self.scrollable_radiobutton_frame, text=self.nameEntry.get(), variable=self.radio_var, value=new_cid, command=self.radiocall)
            self.radiobuttons.append(radiobutton)
            self.radiobuttons[-1].grid(row=len(self.radiobuttons)-1, column=0, padx=10, pady=(10, 0), sticky="w")

            self.save_contacts()

            self.addnew_frame.destroy()
            self.update()
            self.info_frame.configure(height=self.winfo_height()-130)
            self.scrollable_radiobutton_frame.configure(height=self.winfo_height()-130)
        except ValueError:
            self.errorLabel.configure(text="Invaled Number")


app = App()
app.mainloop()