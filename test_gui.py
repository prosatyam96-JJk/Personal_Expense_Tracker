import customtkinter as ctk     #Imported Customtkinter library

ctk.set_appearance_mode("dark") #Sets default appeareance to dark


ctk.set_default_color_theme("blue")    #sets default color theme to blue

app = ctk.CTk()                #Created Main Applicatin Window

app.title("My First GUI")      #Title of Test Gui
app.geometry("1000x650")        #Default size of openning window 

heading = ctk.CTkLabel(
    app,
    text="Personal Expense Tracker",
    font=("Arial", 28, "bold")
)

heading.pack(pady=30)

app.mainloop()                 #Event Loop to keep Application Running