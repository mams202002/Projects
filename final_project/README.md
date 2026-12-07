# Health Progression Tracker (Final Project CS50W Capstone)
## Video Demo : https://youtu.be/xC1qwE5HrNQ

**Project Goal:** A personal health application for authenticated users to log, track, and visualize their weight over time using a full-stack Django and Chart.js implementation. And a section to add preferences about sports.

## 1. Project Overview
The Health Progression Tracker allow authenticated users to log and visualize their weight. The application's dashboard provides immediate and valuable feedback by rendering an interactive graph of the user's weight history and calculating their current Body Mass Index (BMI).

The application is built on a reliable Django (Python) backend for data persistence and a modern frontend utilizing Tailwind CSS for a responsive design and Chart.js for dynamic visualization.

## 2. Distinctiveness and Complexity
This project demonstrates comprehensive mastery of full-stack web development principles, with a focus on secure data management, relational data modeling, and data transformation for visualization.

Core Complexities:
#### A. Data Visualization Pipeline & Transformation: The core technical challenge involves transforming raw database objects into a format usable by a complex third-party library.

A custom Python function (get_chart_data_for_user) handles data filtering (by user), chronological sorting, and the crucial step of converting the Django queryset into two structured lists (dates/labels and weights/data points).

This structured data is then serialized to JSON and passed to the frontend for direct use by Chart.js.

#### B. Relational Data Management and Constraints: The application uses two related models:

CustomUser: Extends Django's AbstractUser to include personalized fields like height, date_of_birth, and various personal interests.

WeightEntry: Linked to the user via a ForeignKey and enforced with a unique_together constraint to prevent a user from logging weight twice on the same day, ensuring data integrity.



#### C. Calculated Metrics and Full-Stack Logic: The backend logic is responsible for more than just saving data; it provides analysis:

The system calculates the Body Mass Index (BMI) using the user's height and their last logged weight, providing a categorized health status (e.g., "Healthy weight" or "Obese") that is displayed directly on the dashboard.

## 3. Files and Content

* models.py ----> Defines the two core database models: CustomUser and WeightEntry (including the unique_together constraint).
* views.py---->Contains all application logic, including authentication handlers, data logging, entry deletion, profile update functions, and the get_chart_data_for_user function.
* urls.py---->Defines the URL routing for the application, mapping paths to the corresponding functions in views.py.
* forms.py---->Defines the forms (WeightEntryForm, UserUpdateForm, etc.) used for user data input and profile modifications.
* templates/dashboard.html--->The main user interface. It contains the logic for rendering the Chart.js graph, displaying BMI, and holding the entry forms.
* static/js/chart.js---->Contains the client-side JavaScript logic for initializing and configuring the Chart.js graph.
* static/js/bmi_preview.js---->Contains the client-side JavaScript logic for calculating and displaying the Live BMI Preview.

## 4. How to Run
## How to run your application.
1.  **Clone the Repository:**
    ```bash
    git clone https://github.com/me50/mams202002.git
    cd final_project
    ```

2.  **Setup Virtual Environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate
    ```

3.  **Database Migration:**
    ```bash
    python manage.py makemigrations
    python manage.py migrate
    ```

4.  **Run the Server:**
    ```bash
    python manage.py runserver
    ```

5.  **Access the Application:** Open your web browser and navigate to `http://127.0.0.1:8000/`. You can then register a new user or log in.

## CONCLUSION

I'm really proud of this project; it significantly helped me deepen my understanding of JavaScript (Chart.js and Live BMI Preview) and complex Django data handling.

* Live BMI Preview (Client-Side JavaScript): This feature provides instant feedback and demonstrates enhanced frontend interactivity by calculating and displaying the health category before server submission.

* Secure Data Management: All forms utilize Django's built-in CSRF protection, and data views are protected with the @login_required decorator.

* Data Integrity: The application explicitly enforces a unique entry per day constraint, which is critical for accurate time-series tracking.
