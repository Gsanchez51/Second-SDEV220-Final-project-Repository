Fight Management System

Summary

The Fight Management System is a Django-based web application designed for Indy Boxing & Grappling to organize and manage in-house boxing events, fighters, and matchups.

The application provides a centralized interface for managing fighter information, scheduling events, arranging matchups, and recording fight results.

 Features

- **Fighter Directory:** View registered active fighters and their information.
- **Fighter Profiles:** View individual fighter profiles, fight history, and calculated records.
- **Event Management:** Create, view, and edit fight events.
- **Matchup Management:** Arrange fights between registered fighters.
- **Result Tracking:** Record and update fight results, including wins, losses, draws, and no contests.
- **Staff Permissions:** Restrict administrative actions to authorized staff accounts.
- **Event Status:** Track events as planned, completed, or cancelled.

 Technologies Used

- Python
- Django
- SQLite
- HTML
- CSS
- Bootstrap

 Installation and Setup


### 1. Download the Project

Locate the empty folder location you wish to set up the document in

Open Command Prompt in administrator mode and use Example:  cd /d C:\"your file location"
to go to your folder

Then clone the GitHub repository:

git clone https://github.com/Gsanchez51/Second-SDEV220-Final-project-Repository.git

Navigate into the downloaded project folder:

cd Second-SDEV220-Final-project-Repository


### 2. Create a Virtual Environment

Create a new Python virtual environment:

python -m venv .venv


NOTE: On some devices, if Python isn't working or isn't present, try using the 
py version located below; otherwise, skip it

py -m venv .venv


Activate it on Windows:

.venv\Scripts\activate


### 3. Install Dependencies

Install the required Python packages:

pip install -r requirements.txt


### 4. Set Up the Database

Apply the included database migrations:

python manage.py migrate

This creates a new local SQLite database with the tables required by the application.


### 5. Create a Staff Account

Create an administrator account:

python manage.py createsuperuser

Follow the prompts to create a username and password.

Staff accounts can access the application's management features. 


### 6. Start the Development Server

Run the Django development server:

python manage.py runserver

Open the application in a web browser:

locate the local address given to you in the terminal copy and paste to browser
it should be located under Starting development server at "_______"
To access the admin section use /admin after the address

## Using the Application

1. Log in using your account.
2. Create fighters and events from the navigation bar
3. After creating go to Fight Events to view individual event details and schedule matchups.
4. Use the Fighter Directory to view registered active fighters.
5. Open individual fighter profiles to review their fight history and records.


Only the admin is able to make new profiles through the /admin location he is also able to edit 
all features of the site through the admin dash and main site


Staff users have additional permissions to:

- Register new fighters.
- Create and edit fight events.
- Add matchups to events.
- Update fight results.

Registered Users can view the site's content but not edit it

Non-registered users are unable to view anything and are locked to the login page
