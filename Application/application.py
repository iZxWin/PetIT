# Here lies the code for the application
import customtkinter as ctk
from PIL import Image  # For loading images
from mqtt_sub import start_mqtt, get_temperature_data, get_humidity_data, get_light_data  # Import MQTT functions and variables
import time  # For polling MQTT data

WIDTH = 800
HEIGHT = 600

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

#The task manager's global variables
tasks = []  
completed_tasks = []  #Implement this later

# Code for the focus session timer functionality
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

    label = ctk.CTkLabel(main_frame, text="Focus Timer", font=("Arial", 25, "bold"), text_color="black")
    label.place(x=350, y=50)

    focus_timer_icon_15()
    focus_timer_icon_30()
    focus_timer_icon_60()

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


# Code for the temperature and humidity display functionality
def display_temperature():
    """Display the latest temperature data and update it continuously."""
    clear_main_frame()
    label = ctk.CTkLabel(main_frame, text="Fetching Temperature...", font=("Helvetica", 25, "bold"), text_color="black")
    label.place(x=250, y=200)

    def update_temperature():
        """Fetch and update the temperature data on the label."""
        current_temp = get_temperature_data()
        if current_temp is not None:
            label.configure(text=f"Temperature: {current_temp}°C")
        else:
            label.configure(text="Temperature data not available.")
        root.after(1000, update_temperature)  # Schedule the next update after 1 second

    update_temperature()  # Start the continuous update loop

    # Back button to return to the main menu
    back_button = ctk.CTkButton(main_frame, text="Back", command=main_menu, width=150)
    back_button.place(x=330, y=400)

def display_humidity():
    """Display the latest humidity data and update it continuously."""
    clear_main_frame()
    label = ctk.CTkLabel(main_frame, text="Fetching Humidity...", font=("Helvetica", 25, "bold"), text_color="black")
    label.place(x=250, y=200)

    def update_humidity():
        """Fetch and update the humidity data on the label."""
        current_humidity = get_humidity_data()
        if current_humidity is not None:
            label.configure(text=f"Humidity {current_humidity}%")
        else:
            label.configure(text="Humidity data not available.")
        root.after(1000, update_humidity)  # Schedule the next update after 1 second

    update_humidity()  # Start the continuous update loop

    # Back button to return to the main menu
    back_button = ctk.CTkButton(main_frame, text="Back", command=main_menu, width=150)
    back_button.place(x=330, y=400)

def display_light():
    """Display the latest light intensity data and update it continuously."""
    clear_main_frame()
    label = ctk.CTkLabel(main_frame, text="Fetching Light Intensity...", 
                        font=("Helvetica", 25, "bold"), text_color="black")
    label.place(x=250, y=200)

    def update_light():
        """Fetch and update the light intensity data on the label."""
        current_light = get_light_data()
        if current_light is not None:
            light_value = int(current_light)  
            if light_value < 300:
                light_status = "(Low)"
            elif 300 <= light_value < 700:
                light_status = "(Normal)"                
            else:
               light_status = "(High)"
            label.configure(text=f"Light Intensity: {light_value} {light_status}")
        else:
            label.configure(text="Light intensity data not available.")
        root.after(1000, update_light)  # Schedule the next update after 1 second

    update_light()  # Start the continuous update loop

    # Back button to return to the main menu
    back_button = ctk.CTkButton(main_frame, text="Back", command=main_menu, width=150)
    back_button.place(x=330, y=400)

#buttons for the main menu
def sensors_button():
    sensorBt = ctk.CTkButton(main_frame, text="Sensor", command=sensors_menu, width=300, height=100, corner_radius=10)
    sensorBt.configure(fg_color="royalblue3", hover_color="royalblue4", text_color="black", font=("Arial", 20, "bold"))
    sensorBt.place(x=280, y=120)
    
def focus_timer_button():
    focusBt = ctk.CTkButton(main_frame, text="Focus Timer", command=focus_timer, width=300, height=100, corner_radius=10)
    focusBt.configure(fg_color="royalblue3", hover_color="royalblue4", text_color="black", font=("Arial", 20, "bold"))
    focusBt.place(x=280, y=280)

def task_manager_button():
    task_manager_button = ctk.CTkButton(main_frame, text="Task Manager", command=task_manager, width=300, height=100, corner_radius=10)
    task_manager_button.configure(fg_color="royalblue3", hover_color="royalblue4", text_color="black", font=("Arial", 20, "bold"))
    task_manager_button.place(x=280, y=440)
    

def add_task(task_text, task_entry, error_label, task_list_frame):
    task_text = task_text.strip()
    if not task_text: #if the input bar is empty 
        error_label.configure(text="Please enter a task.")
    elif len(task_text) > 150: #if the input in larger that 150 Issue: #3.2
        error_label.configure(text="Task must be 150 characters or less.")
    else:
        tasks.append(task_text)
        task_entry.delete(0, "end")  
        error_label.configure(text="") #clear the input
        refresh_task_list(task_list_frame)

def delete_task(task, task_list_frame):
    tasks.remove(task)
    refresh_task_list(task_list_frame)

def mark_completed(task, task_list_frame):
    tasks.remove(task)
    completed_tasks.append(task)
    refresh_task_list(task_list_frame)

def refresh_task_list(task_list_frame):
    for widget in task_list_frame.winfo_children():  
        widget.destroy()

    for task in tasks:  
        task_label = ctk.CTkLabel(task_list_frame, text=task, text_color="black", anchor="w")  #display them again
        task_label.grid(row=tasks.index(task), column=0, padx=5, pady=5, sticky="w")

        delete_button = ctk.CTkButton(task_list_frame, text="Delete", width=100, command=lambda t=task: delete_task(t, task_list_frame), fg_color="#802121")  #creating the delete button with specifications
        delete_button.grid(row=tasks.index(task), column=1, padx=5)

def task_manager():
    clear_main_frame()

    # Header
    title = ctk.CTkLabel(main_frame, text="Task Manager", font=("Helvetica", 25, "bold"), text_color="black")
    title.place(x=330, y=30)

    # Input
    task_entry = ctk.CTkEntry(main_frame, placeholder_text="Enter task (max 150 chars)", width=400)
    task_entry.place(x=200, y=80)

    error_label = ctk.CTkLabel(main_frame, text="", text_color="red")
    error_label.place(x=200, y=115)

    add_button = ctk.CTkButton(main_frame, text="+", width=50, command=lambda: add_task(task_entry.get(), task_entry, error_label, task_list_frame))
    add_button.place(x=620, y=80)

    # Task List
    task_list_frame = ctk.CTkFrame(main_frame, fg_color="white", width=600, height=300)
    task_list_frame.place(x=100, y=150)

    refresh_task_list(task_list_frame)

    # Back Button
    back_button = ctk.CTkButton(main_frame, text="Back", command=main_menu, width=150)
    back_button.place(x=330, y=470)

def sensors_menu():
    clear_main_frame()
    
    title_label = ctk.CTkLabel(main_frame, text="Sensors", font=("Helvetica", 25, "bold"), text_color="black")
    title_label.place(x=340, y=40)

    # Icons for each sensor
    temperature_icon()
    light_intensity_icon()
    humidity_icon()
    loudness_icon()

    temperatureBt = ctk.CTkButton(main_frame, text="Temperature", command=display_temperature, width=250, height=100, corner_radius=10)
    temperatureBt.configure(fg_color="royalblue3", hover_color="royalblue4", text_color="black", font=("Arial", 20, "bold"))
    temperatureBt.place(x=130, y=150)

    humidityBt = ctk.CTkButton(main_frame, text="Humidity", command=display_humidity, width=250, height=100, corner_radius=10)
    humidityBt.configure(fg_color="royalblue3", hover_color="royalblue4", text_color="black", font=("Arial", 20, "bold"))
    humidityBt.place(x=130, y=280)

    light_IntensityBt = ctk.CTkButton(main_frame, text="Light Intensity", command=display_light, width=250, height=100, corner_radius=10)
    light_IntensityBt.configure(fg_color="royalblue3", hover_color="royalblue4", text_color="black", font=("Arial", 20, "bold"))
    light_IntensityBt.place(x=410, y=150)

    loudnessBt = ctk.CTkButton(main_frame, text="Loudness", command=display_humidity, width=250, height=100, corner_radius=10)
    loudnessBt.configure(fg_color="royalblue3", hover_color="royalblue4", text_color="black", font=("Arial", 20, "bold"))
    loudnessBt.place(x=410, y=280)

    back_button = ctk.CTkButton(main_frame, text="Back", command=main_menu, width=150)
    back_button.place(x=325, y=550)

def temperature_icon():
    thermometer_img = Image.open("visuals/thermometer.png")
    thermometer_ctk_img = ctk.CTkImage(light_image=thermometer_img, dark_image=thermometer_img, size=(50, 50))
    temperature_icon_label = ctk.CTkLabel(main_frame, text="", image=thermometer_ctk_img)
    temperature_icon_label.place(x=50, y=170)

def humidity_icon():
    humidity_img = Image.open("visuals/humidity.png")
    humidity_ctk_img = ctk.CTkImage(light_image=humidity_img, dark_image=humidity_img, size=(50, 50))
    humidity_icon_label = ctk.CTkLabel(main_frame, text="", image=humidity_ctk_img)
    humidity_icon_label.place(x=45, y=300)

def loudness_icon():
    loudness_img = Image.open("visuals/megaphone.png")
    loudness_ctk_img = ctk.CTkImage(light_image=loudness_img, dark_image=loudness_img, size=(50, 50))
    loudness_icon_label = ctk.CTkLabel(main_frame, text="", image=loudness_ctk_img)
    loudness_icon_label.place(x=700, y=300)
    
def light_intensity_icon():
    light_intensity_img = Image.open("visuals/lamp.png")
    light_intensity_ctk_img = ctk.CTkImage(light_image=light_intensity_img, dark_image=light_intensity_img, size=(50, 50))
    light_intensity_icon_label = ctk.CTkLabel(main_frame, text="", image=light_intensity_ctk_img)
    light_intensity_icon_label.place(x=700, y=170)

def sensor_icon():
    sensor_img = Image.open("visuals/sensor.png")
    sensor_ctk_img = ctk.CTkImage(light_image=sensor_img, dark_image=sensor_img, size=(50, 50))
    sensor_icon_label = ctk.CTkLabel(main_frame, text="", image=sensor_ctk_img)
    sensor_icon_label.place(x=200, y=150)

def focus_timer_icon():
    focus_timer_img = Image.open("visuals/target.png")
    focus_timer_ctk_img = ctk.CTkImage(light_image=focus_timer_img, dark_image=focus_timer_img, size=(50, 50))
    focus_timer_icon_label = ctk.CTkLabel(main_frame, text="", image=focus_timer_ctk_img)
    focus_timer_icon_label.place(x=200, y=310)

def task_manager_icon():
    task_manager_img = Image.open("visuals/project.png")
    task_manager_ctk_img = ctk.CTkImage(light_image=task_manager_img, dark_image=task_manager_img, size=(50, 50))
    task_manager_icon_label = ctk.CTkLabel(main_frame, text="", image=task_manager_ctk_img)
    task_manager_icon_label.place(x=200, y=470)

def focus_timer_icon_60():
    focus_timer_img = Image.open("visuals/60.png")
    focus_timer_ctk_img = ctk.CTkImage(light_image=focus_timer_img, dark_image=focus_timer_img, size=(50, 50))
    focus_timer_icon_label = ctk.CTkLabel(main_frame, text="", image=focus_timer_ctk_img)
    focus_timer_icon_label.place(x=600, y=130)

def focus_timer_icon_30():
    focus_timer_img = Image.open("visuals/30.png")
    focus_timer_ctk_img = ctk.CTkImage(light_image=focus_timer_img, dark_image=focus_timer_img, size=(50, 50))
    focus_timer_icon_label = ctk.CTkLabel(main_frame, text="", image=focus_timer_ctk_img)
    focus_timer_icon_label.place(x=405, y=130)

def focus_timer_icon_15():
    focus_timer_img = Image.open("visuals/15.png")
    focus_timer_ctk_img = ctk.CTkImage(light_image=focus_timer_img, dark_image=focus_timer_img, size=(50, 50))
    focus_timer_icon_label = ctk.CTkLabel(main_frame, text="", image=focus_timer_ctk_img)
    focus_timer_icon_label.place(x=170, y=130)

def main_menu():
    clear_main_frame()
    
    title_label = ctk.CTkLabel(main_frame, text="Pet-IT", font=("Helvetica", 35, "bold"), text_color="black")
    title_label.place(x=383, y=40)

    sensor_icon()
    focus_timer_icon()
    task_manager_icon()

    sensors_button()
    focus_timer_button()
    task_manager_button()


def main():
    start_mqtt()  # Start the MQTT client
    main_menu()
    root.mainloop()

if __name__ == "__main__":
    main()