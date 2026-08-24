# CS 340 Portfolio — Grazioso Salvare Rescue Dashboard

This repository contains my CS 340 Project Two portfolio artifacts for the Grazioso Salvare Rescue Dashboard. The project uses Python, MongoDB, PyMongo, Dash/JupyterDash, Pandas, Plotly, and Dash Leaflet to provide an interactive dashboard for identifying dogs that may be suitable for different types of search-and-rescue training.

## Portfolio Artifacts

- `ProjectTwoDashboard.ipynb` — final Project Two dashboard code
- `CRUD_Python_Module.py` — reusable MongoDB CRUD module used by the dashboard
- `Ghale_CS340_Project_Two_README.docx` — Project Two documentation and screenshots

## How do you write programs that are maintainable, readable, and adaptable?

I try to keep programs maintainable by separating responsibilities, using clear names, adding useful comments, and reusing code instead of repeating it. In Project One, I created the `AnimalShelter` CRUD Python module to handle the MongoDB connection and database operations. In Project Two, I reused that module so the dashboard could call the `read()` method instead of putting MongoDB connection code directly inside every dashboard callback. This made the dashboard code easier to read and change because the database logic and interface logic remained separate.

One major advantage of this approach is reusability. The same CRUD module can support other Python applications that need to create, retrieve, update, or delete animal records without rebuilding the database layer. In the future, I could reuse or extend this module for another dashboard, a web application, an administrative tool, or another client application that needs access to the same MongoDB data.

## How do you approach a problem as a computer scientist?

For the Grazioso Salvare project, I started by breaking the client requirements into smaller technical tasks. The client needed to identify dogs for Water Rescue, Mountain or Wilderness Rescue, and Disaster or Individual Tracking, so I translated the required breed, sex, and age criteria into MongoDB queries. I then connected those queries to Dash controls so that the data table, breed chart, and geolocation map updated when the user selected a rescue type. I tested each filter and the Reset option to make sure the dashboard returned the expected data.

This project was different from many earlier assignments because I was not only writing code to satisfy a programming exercise; I was building multiple components around a client's requirements. I had to think about the database, reusable backend code, user interface, and how the pieces interacted. In future database projects, I would use the same strategy: understand the client's data needs, define the data model and queries, separate the database layer from the interface, build the solution in smaller parts, and test each requirement before combining everything.

## What do computer scientists do, and why does it matter?

Computer scientists design systems that organize data, automate tasks, solve problems, and make information easier for people to use. This matters because a well-designed system can turn a large amount of raw data into information that supports faster and better decisions.

For Grazioso Salvare, the dashboard helps users work more efficiently with Austin Animal Center records. Instead of manually searching through thousands of animal records, a user can select a rescue category and immediately see matching dogs in an interactive table, review the breed distribution, and view the location of a selected animal on a map. This type of software can reduce manual work, make the data easier to understand, and help the organization identify potential search-and-rescue candidates more efficiently.
