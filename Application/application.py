# Here lies the code for the application
import customtkinter as ctk
from Application.mqtt_sub import start_mqtt, temperature_data, humidity_data  # Import MQTT functions and variables
import time  # For polling MQTT data

WIDTH = 800
HEIGHT = 500

root = ctk.CTk()
root.geometry(f"{WIDTH}x{HEIGHT}")
root.configure(fg_color="papayawhip")
root.title("Pet-IT")
main_frame = ctk.CTkFrame(root, fg_color="papayawhip")
main_frame.pack(fill="both", expand=True)

timer_running = False
time_left = 0
timer_display = None
timer_id = None

def pause_timer():
    global timer_running, timer_id
    if timer_running:
        if timer_id is not None:
            root.after_cancel(timer_id)  
            timer_running = False   

def resume_timer():
    global timer_running, timer_id
    if not timer_running and time_left > 0:
        timer_running = True
        update_timer() 

def clear_main_frame():
    for widget in main_frame.winfo_children():
        widget.destroy()

def update_timer():
    global time_left, timer_display, timer_id, timer_running

    if timer_display is None:  
        return

    minutes = time_left // 60
    seconds = time_left % 60
    timer_display.configure(text=f"{minutes:02}:{seconds:02}")
    print(f"Time left:  {minutes:02}:{seconds:02}", end="\r")

    if time_left > 0 and timer_running:
        time_left -= 1
        timer_id = root.after(1000, update_timer) 
    elif time_left == 0:
        timer_display.configure(text="00:00")
        print("\nTimer finished")
        timer_running = False 

def start_timer(duration):
    global time_left, timer_display, timer_id, timer_running

    
    if timer_id is not None:
        root.after_cancel(timer_id)
    
    time_left = duration * 60
    timer_running = True 
    clear_main_frame()
    
    label = ctk.CTkLabel(main_frame, text="Focus Timer", font=("Helvetica", 25, "bold"), text_color="black")
    label.place(x=330, y=50)

    timer_display = ctk.CTkLabel(main_frame, text=f"{duration}:00", font=("Arial", 70, "bold"), text_color="black")
    timer_display.place(x=317, y=170)

    cancel_button = ctk.CTkButton(main_frame, text="Cancel", command=cancel_timer, width=130)
    cancel_button.place(x=130, y=300)
    
    pause_button = ctk.CTkButton(main_frame, text="Pause", command=pause_timer, width=130)
    pause_button.place(x=350, y=300)
    
    resume_button = ctk.CTkButton(main_frame, text="Resume", command=resume_timer, width=130)
    resume_button.place(x=560, y=300)

    update_timer()  

def cancel_timer():
    global timer_id, timer_running
    if timer_id is not None:
        root.after_cancel(timer_id)  
        timer_id = None
    timer_running = False
    main_menu() 

def focus_timer():
    clear_main_frame()

    label = ctk.CTkLabel(main_frame, text="Focus Timer Configuration", font=("Arial", 25, "bold"), text_color="black")
    label.place(x=275, y=50)

    timer_15 = ctk.CTkButton(main_frame, text="15 Min", command=lambda: start_timer(15), width=130, height=100)
    timer_15.configure(fg_color="royalblue3", hover_color="royalblue4", text_color="black", font=("Arial", 20, "bold"))
    timer_15.place(x=130, y=200)

    timer_30 = ctk.CTkButton(main_frame, text="30 Min", command=lambda: start_timer(30), width=130, height=100)
    timer_30.configure(fg_color="royalblue3", hover_color="royalblue4", text_color="black", font=("Arial", 20, "bold"))
    timer_30.place(x=360, y=200)

    timer_60 = ctk.CTkButton(main_frame, text="60 Min", command=lambda: start_timer(60), width=130, height=100)
    timer_60.configure(fg_color="royalblue3", hover_color="royalblue4", text_color="black", font=("Arial", 20, "bold"))
    timer_60.place(x=570, y=200)

    back_button = ctk.CTkButton(main_frame, text="Back", command=main_menu, width=150)
    back_button.place(x=350, y=400)

def display_temperature():
    clear_main_frame()
    label = ctk.CTkLabel(main_frame, text="Fetching Temperature...", font=("Helvetica", 25, "bold"), text_color="black")
    label.place(x=250, y=200)
    root.update()

    # Poll for temperature data
    for _ in range(10):  # Retry for 10 seconds
        if temperature_data is not None:
            label.configure(text=f"Temperature: {temperature_data}°C")
            return
        time.sleep(1)
    
    label.configure(text="Failed to fetch temperature.")

def display_humidity():
    clear_main_frame()
    label = ctk.CTkLabel(main_frame, text="Fetching Humidity...", font=("Helvetica", 25, "bold"), text_color="black")
    label.place(x=250, y=200)
    root.update()
    # Poll for humidity data
    for _ in range(10):  # Retry for 10 seconds
        if humidity_data is not None:
            label.configure(text=f"Humidity: {humidity_data}%")
            return
        time.sleep(1)
    
    label.configure(text="Failed to fetch humidity.")


def temperature_button():
    temperatureBt = ctk.CTkButton(main_frame, text="Temperature", command=display_temperature, width=300, height=100, corner_radius=10)
    temperatureBt.configure(fg_color="royalblue3", hover_color="royalblue4", text_color="black", font=("Arial", 20, "bold"))
    temperatureBt.place(x=280, y=100)

def humidity_button():
    humidityBt = ctk.CTkButton(main_frame, text="Humidity", command=display_humidity, width=300, height=100, corner_radius=10)
    humidityBt.configure(fg_color="royalblue3", hover_color="royalblue4", text_color="black", font=("Arial", 20, "bold"))
    humidityBt.place(x=280, y=230)
    
def focus_timer_button():
    focusBt = ctk.CTkButton(main_frame, text="Focus Timer", command=focus_timer, width=300, height=100, corner_radius=10)
    focusBt.configure(fg_color="royalblue3", hover_color="royalblue4", text_color="black", font=("Arial", 20, "bold"))
    focusBt.place(x=280, y=360)
    
def main_menu():
    clear_main_frame()
    
    title_label = ctk.CTkLabel(main_frame, text="Pet-IT", font=("Helvetica", 35, "bold"), text_color="black")
    title_label.place(x=383, y=40)
    temperature_button()
    humidity_button()
    focus_timer_button()

def main():
    start_mqtt()  # Start the MQTT client
    main_menu()
    root.mainloop()

if __name__ == "__main__":
    main()