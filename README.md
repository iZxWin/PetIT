# Pet-IT

## Name
Pet-It

## Description
Our product is aimed to help students study to the best they can giving them extremely valuable information about the surroundings where they study, all while allowing them to set study timers, set up their tasks to do. The student can recieve information such as the room's temperature, humidity or noise levels so that they can regulate their environment to study more efficiently.  

## Badges
On some READMEs, you may see small images that convey metadata, such as whether or not all the tests are passing for the project. You can use Shields to add some to your README. Many services also have instructions for adding a badge.

## Visuals
Depending on what you are making, it can be a good idea to include screenshots or even a video (you'll frequently see GIFs rather than actual videos). Tools like ttygif can help, but check out Asciinema for a more sophisticated method.

## Installation

- Requirements

- Python 3.10+ (for the application)
- pip (Python package manager)
- Arduino IDE (for uploading code to the Wio Terminal)
- Wio Terminal (or a compatible device)
- Internet connection (for MQTT and WiFi features)

-- Mqtt setup

- Use the website https://mosquitto.org/download/ to help you install mosquitto based on your system

- Now create a plain text file on your Desktop folder and name it to "mosquitto.conf"

- Paste this text onto the file and the save it

  listener 1883 0.0.0.0
  allow_anonymous true

- Once you have installed mosquitto using the link onto your system run this with the respective file paths on to your windows powershell or respective system terminal (mosquitto.exe should be found under Program Files then inside a folder mosquitto)

  "C:\Your path for mosquitto.exe" -v -c "C:\Your path for mosquitto.conf.txt"


-- Python Application Setup

1. Clone the repository:
   git clone https://git.chalmers.se/courses/dit113/2025/group-23/pet-it.git

2. Install Python dependencies:
   pip install customtkinter paho-
   
3. Get THE IP of the current system that you are running the code with (this can usually be found by running "ipconfig" on your command line on your system). And paste it onto the variable "mqtt_broker" under the mqtt_sub.py file

4. Run the application.py file:

-- Device (Wio Terminal) Setup

1. Open `Device/PetIt.ino` in the Arduino IDE
2. Install the required Arduino libraries:
   - TFT_eSPI
   - Grove_Temperature_And_Humidity_Sensor
   - rpcWiFi
   - PubSubClient
3. Connect your Wio Terminal


-- Your Pet-IT system should be ready to use!

## Usage

Once you have completed the installation and setup steps, you can use Pet-IT to monitor your study environment and manage your tasks. Here’s how to use the main features:

1. Start the Application

Open a terminal in the `Application` folder and run:

  python application.py

This will launch the Pet-IT graphical interface.

2. Main Menu

You will see three main options:
- Sensors: View real-time data from your environment.
- Focus Timer: Set a study timer for 15, 30, or 60 minutes.
- Task Manager: Add, complete, and delete your study tasks.

3. Viewing Sensor Data

Click Sensors to access:
- Temperature: Shows the current room temperature.
- Humidity: Displays the current humidity percentage.
- Light Intensity: Indicates if the room is dim, normal, or bright.
- Loudness: Shows the current noise level and the highest recorded during your session.

Sensor values update frequently.

4. Using the Focus Timer

Click Focus Timer to:
- Choose a timer (15, 30, or 60 minutes).
- Start, pause, resume, or cancel your session.
- The timer will display the remaining time and notify you when the session ends.

5. Managing Tasks

Click Task Manager to:
- Add new tasks (up to 150 characters).
- Mark tasks as complete or delete them.
- View active and completed tasks in separate columns.

All tasks are saved automatically and loaded the next time you start the app.

Example session:

1. Start the app:  
   `python application.py`
2. Click Sensors to check if your environment is optimal for studying.
3. Set a Focus Timer for 30 minutes.
4. Add your study goals in the Task Manager and mark them as you complete them.

Now you can enjoy a more productive and informed study session with Pet-IT!

## Support
We are committed to ensuring your experience with Pet-It is smooth and productive. If you encounter any issues or have questions:

- Product Support:  
  Please contact our support team at [support@pet-it.com] for personalized assistance.

- Documentation:  
  Refer to the official [Wio Terminal documentation](https://wiki.seeedstudio.com/Wio-Terminal-Getting-Started/) (This is incase the customer is having issues with your sensors)

- Community:  
  You can also reach out to our user community or check the FAQ section on our website.

- Raising an Issue:
  You can also alternatively raise an issue on our website which is then immediatly forwarded to our staff. (Monday - Friday) (9am - 8pm)

We value your feedback and are here to help you get the most out of Pet-It! 

## Roadmap
If you have ideas for releases in the future, it is a good idea to list them in the README.

## Contributing
State if you are open to contributions and what your requirements are for accepting them.

For people who want to make changes to your project, it's helpful to have some documentation on how to get started. Perhaps there is a script that they should run or some environment variables that they need to set. Make these steps explicit. These instructions could also be useful to your future self.

You can also document commands to lint the code or run tests. These steps help to ensure high code quality and reduce the likelihood that the changes inadvertently break something. Having instructions for running tests is especially helpful if it requires external setup, such as starting a Selenium server for testing in a browser.

## Authors and acknowledgment
Show your appreciation to those who have contributed to the project.

1. Amil Misra - Developer
2. Miguel Rotunno - Developer
3. Omar Moussa - Developer and scrum master
4. Shohil Balaji - Developer
5. Leonard Blomdhal - Developer

Acknowledgments:

We would like to express our sincere gratitude to the people and tools that supported the development of this project:

Prof. Chih-Hong Cheng for his guidance, insightful lectures, and continuous support throughout the course.

Julia and Karl, our teaching assistants, for their patience, detailed feedback, and hands-on help during lab sessions and office hours.

The developers and maintainers of CustomTkinter, which greatly improved our user interface design.

The Arduino IDE team and community for providing a robust and accessible platform for hardware programming.

The team behind the Wio Terminal, whose documentation and examples were invaluable.

ChatGPT by OpenAI, for assisting us in code explanations, debugging, and providing project planning suggestions throughout the development process.

This project wouldn't have been possible without the collective effort of educators, open-source contributors, and AI tools. Thank you!

## License
For open source projects, say how it is licensed.

## Project status
If you have run out of energy or time for your project, put a note at the top of the README saying that development has slowed down or stopped completely. Someone may choose to fork your project or volunteer to step in as a maintainer or owner, allowing your project to keep going. You can also make an explicit request for maintainers.
