# Flight Management System (DBMS Project)

**Student:** Besher Alsamsam (22107373)
**Course:** CMPE344 - Database Management Systems  
**Term:** Fall 2025  

## ✈️ Project Overview
This project is a full-stack **Flight Management System** designed to handle airline operations, including managing airports, aircraft, flights, passengers, and bookings. It features a normalized PostgreSQL database hosted on the cloud (Supabase) and a desktop GUI built with Python.

## 🛠️ Technologies Used
* **Database:** PostgreSQL (Supabase Cloud)
* **Language:** SQL (PL/SQL for Triggers/Procedures)
* **Frontend:** Python (Tkinter)
* **Driver:** psycopg2
* **Environment Management:** python-dotenv

## 📂 Features
* **Secure Login:** Role-based access (Admin vs. Employee).
* **CRUD Operations:** Full management of Flights, Passengers, and Bookings.
* **Automation (Triggers):**
    * `prevent_negative_price`: Automatically blocks invalid booking prices.
    * `capitalize_passenger_name`: Formats names upon insertion.
    * `log_new_flight`: Auto-sets default flight status.
* **Advanced Logic (Procedures/Functions):**
    * Stored Procedures for updating statuses and emails.
    * Functions for calculating revenue and seat capacity.

## 🚀 How to Run the Application

### Prerequisites
1.  **Python 3.x** installed.
2.  **Install Dependencies:**
    This project uses `psycopg2` for database connections and `python-dotenv` for security. Install them using the provided requirements file:
    ```bash
    pip install -r requirements.txt
    ```

### Setup Steps
1.  **Clone this repository:**
    ```bash
    git clone [https://github.com/your-username/Flight-Management-System.git](https://github.com/your-username/Flight-Management-System.git)
    ```
2.  **Navigate to the source folder:**
    ```bash
    cd src
    ```
3.  **Configure Security:**
    * Create a `.env` file in the `src` folder (optional) or update the `DB_PASS` variable in `main.py` with the credentials provided in the submission report.
4.  **Run the application:**
    ```bash
    python main.py
    ```

## 📸 Screenshots

### 1. Application Dashboard
The central hub for managing Flights, Passengers, and Bookings.
![Main Dashboard](screenshots/App.png)

### 2. Secure Login
Role-based authentication ensures only authorized users can access the system.
![Login Screen](screenshots/Login.png)

### 3. Database Design (ER Diagram)
The system is normalized to 3NF, featuring 6 interconnected entities.
![ER Diagram](screenshots/ER%20Diagram.png)

### 4. Cloud Database Schema
Hosted on Supabase, ensuring scalability and accessibility.
![Supabase Schema](screenshots/supabase-schema.png)

### 5. Advanced PL/SQL Implementation
Includes Custom Functions, Stored Procedures, and Triggers.
![SQL Code Structure](screenshots/Code-files-from-supabase.png)

## ⚠️ Note on Security
Database credentials in the source code have been sanitized for security. To run this project locally, please ensure you have the correct database password.