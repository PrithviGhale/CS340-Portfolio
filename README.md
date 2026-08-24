# CS 340 Portfolio — Grazioso Salvare Rescue Dashboard

This is where you will find all my artifacts for CS 340 Project Two, which focuses on the Grazioso Salvare Rescue Dashboard. For this assignment, I have used Python, MongoDB, PyMongo, Dash/JupyterDash, Pandas, Plotly, and Dash Leaflet to create an interactive dashboard to identify potential dogs for specific search-and-rescue training.

## Portfolio Artifacts

- `ProjectTwoDashboard.ipynb` — final Project Two dashboard code
- `CRUD_Python_Module.py` — reusable MongoDB CRUD module used by the dashboard
- `Ghale_CS340_Project_Two_README.docx` — Project Two documentation and screenshots

## How do you write programs that are maintainable, readable, and adaptable?

In order to make my codes more maintainable, I tried to decouple responsibilities, use descriptive names, comment on the codes, and reuse code instead of duplicating code. In Project One, I have made the `AnimalShelter` CRUD Python module that contains the code for connecting to the database and performing operations related to the MongoDB database. On the other hand, in Project Two, I have utilized the same module to allow the dashboard to call the `read()` function instead of writing the code for connecting to the database in every callback function.

One major benefit that comes from this methodology is the concept of reusability. The CRUD module that I have developed can be used in any Python application that requires creating, reading, updating, and deleting animal records in the database. In the future, I might reuse or extend the same module for use in another dashboard, web application, administration program, or client program.

## How do you approach a problem as a computer scientist?

With respect to the Grazioso Salvare project, first I broke down the client's requirement into technical tasks. Specifically, the client needed identification of dogs for Water Rescue, Mountain or Wilderness Rescue, and Disaster or Individual Tracking. Thus, I created the MongoDB queries for breed, sex, and age requirement. After that, I linked the queries to Dash controls such that the data table, breed graph, and geolocation map would update according to the selection made by the user. Then, I tested all filters and Reset button to ensure the dashboard provided correct data based on the client's need.

Compared to many previous assignments, what distinguished this assignment from others was not just about writing code that met the programming requirements. Instead, this assignment required me to develop several components around the client's requirements. This includes thinking about the data in the database, reusable backend code, and the user interface among other things. For my future database assignments, this will be my approach, namely understanding the client's data requirement, defining data model and queries, separating database layer from user interface, creating solution in modules, and testing each requirement.

## What do computer scientists do, and why does it matter?

The work of computer scientists involves creating systems that sort and store data, automate processes, find solutions to problems, and make information more accessible to humans. The importance of this lies in the fact that with a well-designed system, one can transform any quantity of raw data into information which will allow the decision-making process to be quicker and more efficient.

With regards to Grazioso Salvare, the dashboard makes it easier for users to work with the Austin Animal Center database. A person does not have to search for dogs from a list of thousands of animals, but instead, can choose a certain category of the rescue mission and instantly see all matching dogs in an interactive table along with breed frequency and location of the chosen animal on a map.
