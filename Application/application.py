# Here lies the code for the application
import customtkinter as ctk
from PIL import Image  # For loading images
from mqtt_sub import start_mqtt, get_temperature_data, get_humidity_data, get_loudness_data, get_light_data  # Import MQTT functions and variables
import time  # For polling MQTT data
import json
import threading
import itertools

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

def show_timer_popup():
    popup = ctk.CTkToplevel(root)
    popup.title("Timer Finished")
    popup.geometry("350x200")
    popup.configure(fg_color="white")
    popup.lift() #to make sure the popup is on top of the main window
    popup.grab_set()
    label = ctk.CTkLabel(popup, text="Focus session complete!", font=("Arial", 22, "bold"), text_color="green")
    label.pack(pady=30)

    def close_popup():
        popup.destroy()
        focus_timer()  # Return to the timer menu

    ok_button = ctk.CTkButton(popup, text="OK", command=close_popup, width=100)
    ok_button.pack(pady=10)

    animate_popup(popup)

def animate(label, popup, colors):
    try:
        label.configure(text_color=next(colors))
        popup.after(300, lambda: animate(label, popup, colors))
    except Exception:
        #This is a simple way to stop the animation if the popup is closed
        pass  

def animate_popup(popup):
    colors = itertools.cycle(["green", "blue", "orange", "red"])
    label = popup.winfo_children()[0]
    animate(label, popup, colors)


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
        show_timer_popup()  # Show the popup when the timer finishes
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

def display_loudness():
    """Display the latest loudness data and update it continuously."""
    clear_main_frame()
    highest_dB = 0
    label = ctk.CTkLabel(main_frame, text="Fetching Loudness...", font=("Helvetica", 25, "bold"), text_color="black")
    label.place(x=250, y=200)
    label_highest_dB = ctk.CTkLabel(main_frame, text="Fetching Highest Loudness...", font=("Helvetica", 25, "bold"), text_color="black")
    label_highest_dB.place(x=250, y=250)

    def update_loudness():
        nonlocal highest_dB
        """Fetch and update the loudness data on the label."""
        current_loudness = int(get_loudness_data())
        if highest_dB is None or current_loudness >= highest_dB:
            highest_dB = current_loudness
        if highest_dB is not None:
            if highest_dB <= 45:
                highest_loudness_level = "Quiet"
            elif highest_dB <=65:
                highest_loudness_level = "Noisy"
            else:
                highest_loudness_level = "Loud"

        if current_loudness is not None:
            if current_loudness <= 45:
                loudness_level = "Quiet"
            elif current_loudness <=65:
                loudness_level = "Noisy"
            else:
                loudness_level = "Loud"
            label.configure(text=f"Loudness: {current_loudness}dB ({loudness_level})")
            label_highest_dB.configure(text=f"Highest loudness recorded this session: {highest_dB} ({highest_loudness_level})")
        else:
            label.configure(text="Loudness data not available.")
            label_highest_dB.configure(text="Loudness data not available.")
        root.after(1000, update_loudness)  # Schedule the next update after 1 second

    update_loudness()  # Start the continuous update loop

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


#Task manager code
#Json Loading, Writing, Deleting

TASKS_FILE = "tasks.json"

def save_task():
    data = {
        "active":tasks,
        "completed":completed_tasks
    }
    with open(TASKS_FILE, "w") as f:
        json.dump(data,f,indent = 4)

def load_tasks():
    global tasks, completed_tasks
    with open(TASKS_FILE, "r") as f:
            data = json.load(f)
            tasks = data.get("active", [])
            completed_tasks = data.get("completed", [])


def add_task(task_text, task_entry, error_label, task_list_frame):
    task_text = task_text.strip()
    if not task_text: #if the input bar is empty 
        error_label.configure(text="Please enter a task")
    elif len(task_text) > 150: #if the input in larger that 150 Issue: #3.2
        error_label.configure(text="Task must be 150 characters or less")
    elif task_text in tasks:
        error_label.configure(text="Task has already been added")
    else:
        tasks.append(task_text)
        task_entry.delete(0, "end")  
        error_label.configure(text="") #clear the input
        save_task()
        refresh_task_list(task_list_frame)

def delete_task(task, task_list_frame):
    if task in tasks:
        tasks.remove(task)
    elif task in completed_tasks:
        completed_tasks.remove(task)
    save_task()
    refresh_task_list(task_list_frame)

def mark_completed(task, task_list_frame):
    tasks.remove(task)
    completed_tasks.append(task)
    save_task()
    refresh_task_list(task_list_frame)

def refresh_task_list(task_list_frame):
    for widget in task_list_frame.winfo_children():
        widget.destroy()
    
    #Labels for the two columns
    active_label = ctk.CTkLabel(task_list_frame, text="Active Tasks", font=("Arial", 16, "bold"), text_color="black")
    active_label.grid(row=0, column=0, padx=(40, 20), pady=(0, 10), sticky="w")  # More left padding

    completed_label = ctk.CTkLabel(task_list_frame, text="Completed Tasks", font=("Arial", 16, "bold"), text_color="black")
    completed_label.grid(row=0, column=2, padx=(40, 20), pady=(0, 10), sticky="w")

    for i, task in enumerate(tasks):
        task_label = ctk.CTkLabel(task_list_frame, text=task, text_color="black", anchor="w")
        task_label.grid(row=i+1, column=0, padx=(40, 10), pady=5, sticky="w")

        button_frame = ctk.CTkFrame(task_list_frame, fg_color="transparent")
        button_frame.grid(row=i+1, column=1, sticky="w", padx=5)

        complete_button = ctk.CTkButton(button_frame, text="Complete", width=70, command=lambda t=task: mark_completed(t, task_list_frame), fg_color="green")
        complete_button.pack(side="left", padx=2)

        delete_button = ctk.CTkButton(button_frame, text="Delete", width=70, command=lambda t=task: delete_task(t, task_list_frame), fg_color="#802121")
        delete_button.pack(side="left", padx=2)

    for j, task in enumerate(completed_tasks):
        completed_task_label = ctk.CTkLabel(task_list_frame, text=task, text_color="gray", anchor="w")
        completed_task_label.grid(row=j+1, column=2, padx=(40, 10), pady=5, sticky="w")

        delete_button = ctk.CTkButton(task_list_frame, text="Delete", width=70, command=lambda t=task: delete_task(t, task_list_frame), fg_color="#802121")
        delete_button.grid(row=j+1, column=3, sticky="w", padx=5)



def task_manager():
    load_tasks()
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

    loudnessBt = ctk.CTkButton(main_frame, text="Loudness", command=display_loudness, width=250, height=100, corner_radius=10)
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