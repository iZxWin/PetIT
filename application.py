# Here lies the code for the application
# Here lies the code for the application
import customtkinter as ctk

WIDTH = 1000
HEIGHT = 700

root = ctk.CTk()
root.geometry(f"{WIDTH}x{HEIGHT}")
root.configure(fg_color="papayawhip")
root.title("Pet-IT")

def temperatureButton():
    
    temperatureBt = ctk.CTkButton(root, text="Temperature", command=lambda: print("Button clicked!"),width=300, height=100, corner_radius=10)
    temperatureBt.configure(fg_color="royalblue3", hover_color="royalblue4", text_color="black", font=("Arial", 20, "bold"))
    temperatureBt.grid(row=0, column=1, padx=380, pady=70)
    
temperatureButton()

root.mainloop()
