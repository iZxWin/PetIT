# Pet-IT



## Getting started

To make it easy for you to get started with GitLab, here's a list of recommended next steps.

Already a pro? Just edit this README.md and make it your own. Want to make it easy? [Use the template at the bottom](#editing-this-readme)!

## Add your files

- [ ] [Create](https://docs.gitlab.com/ee/user/project/repository/web_editor.html#create-a-file) or [upload](https://docs.gitlab.com/ee/user/project/repository/web_editor.html#upload-a-file) files
- [ ] [Add files using the command line](https://docs.gitlab.com/topics/git/add_files/#add-files-to-a-git-repository) or push an existing Git repository with the following command:

```
cd existing_repo
git remote add origin https://git.chalmers.se/courses/dit113/2025/group-23/pet-it.git
git branch -M main
git push -uf origin main
```

## Integrate with your tools

- [ ] [Set up project integrations](https://git.chalmers.se/courses/dit113/2025/group-23/pet-it/-/settings/integrations)

## Collaborate with your team

- [ ] [Invite team members and collaborators](https://docs.gitlab.com/ee/user/project/members/)
- [ ] [Create a new merge request](https://docs.gitlab.com/ee/user/project/merge_requests/creating_merge_requests.html)
- [ ] [Automatically close issues from merge requests](https://docs.gitlab.com/ee/user/project/issues/managing_issues.html#closing-issues-automatically)
- [ ] [Enable merge request approvals](https://docs.gitlab.com/ee/user/project/merge_requests/approvals/)
- [ ] [Set auto-merge](https://docs.gitlab.com/user/project/merge_requests/auto_merge/)

## Test and Deploy

Use the built-in continuous integration in GitLab.

- [ ] [Get started with GitLab CI/CD](https://docs.gitlab.com/ee/ci/quick_start/)
- [ ] [Analyze your code for known vulnerabilities with Static Application Security Testing (SAST)](https://docs.gitlab.com/ee/user/application_security/sast/)
- [ ] [Deploy to Kubernetes, Amazon EC2, or Amazon ECS using Auto Deploy](https://docs.gitlab.com/ee/topics/autodevops/requirements.html)
- [ ] [Use pull-based deployments for improved Kubernetes management](https://docs.gitlab.com/ee/user/clusters/agent/)
- [ ] [Set up protected environments](https://docs.gitlab.com/ee/ci/environments/protected_environments.html)

***

# Editing this README

When you're ready to make this README your own, just edit this file and use the handy template below (or feel free to structure it however you want - this is just a starting point!). Thanks to [makeareadme.com](https://www.makeareadme.com/) for this template.

## Suggestions for a good README

Every project is different, so consider which of these sections apply to yours. The sections used in the template are suggestions for most open source projects. Also keep in mind that while a README can be too long and detailed, too long is better than too short. If you think your README is too long, consider utilizing another form of documentation rather than cutting out information.

## Name
Pet-It

## Description
Our product is aimed to help students study to the best they can giving them extremely valuable information about the surroundings where they study, all while allowing them to set study timers, set up their tasks to do. The student can recieve information such as the room's temperature, humidity or noise levels so that they can regulate their environment to study more efficiently.  

## Badges
On some READMEs, you may see small images that convey metadata, such as whether or not all the tests are passing for the project. You can use Shields to add some to your README. Many services also have instructions for adding a badge.

## Visuals
Depending on what you are making, it can be a good idea to include screenshots or even a video (you'll frequently see GIFs rather than actual videos). Tools like ttygif can help, but check out Asciinema for a more sophisticated method.

## Installation

### Requirements

- Python 3.10+ (for the application)
- pip (Python package manager)
- Arduino IDE (for uploading code to the Wio Terminal)
- Wio Terminal (or a compatible device)
- Internet connection (for MQTT and WiFi features)

-- Python Application Setup

1. Clone the repository:
   git clone https://git.chalmers.se/courses/dit113/2025/group-23/pet-it.git

2. Install Python dependencies:
   pip install customtkinter paho-mqtt

3. Run the application.py file:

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
Use examples liberally, and show the expected output if you can. It's helpful to have inline the smallest example of usage that you can demonstrate, while providing links to more sophisticated examples if they are too long to reasonably include in the README.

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
