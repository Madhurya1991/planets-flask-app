# 🌍 Flask Planets API

## Overview

A simple Flask REST API for **Listing**, **Adding**, **Editing**, and **Deleting** planets. Includes user **registration**, **login**, and **password recovery** via email.
This project uses **Flask**, **SQLAlchemy**, **JWT Authentication**, **Marshmallow for serialization**, and **Flask-Mail** for email integration.
The project is containerized with Docker and orchestrated using Docker Compose, making it easy to build, run, and test in isolated environments.


## 🚀 Features

- ✅ CRUD operations on Planets
- 🔐 User Registration & JWT-based Login
- 🔁 Password reset via email
- 📧 Email integration with Flask-Mail
- 🧾 Token-based authentication
- 🗃 SQLite database for development


## 📦 Tech Stack

- Python 3.x
- Flask
- Flask-SQLAlchemy
- Marshmallow
- Flask-JWT-Extended
- Flask-Mail
- SQLite
- Docker & Docker Compose (optional but recommended)


## Setup Instructions

1. **Clone the repository**  
   ```bash
   git clone https://github.com/Madhurya1991/planets-flask-app.git
   cd planets-flask-app
   ```

2. **Set up a virtual environment**  
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Set environment variables in .env file**
    ```bash
    JWT_SECRET_KEY=your_jwt_secret
    MAIL_SERVER=smtp.example.com
    MAIL_PORT=587
    MAIL_USERNAME=your_email@example.com
    MAIL_PASSWORD=your_password
    MAIL_USE_TLS=True
    MAIL_USE_SSL=False
    ```


4. **Install dependencies**  
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the Flask app**  
   main file is `app.py`:
   ```bash
   flask run
   ```
   Or:
   ```bash
   python app.py
   ```
   The API will be accessible at http://localhost:5050

   And for tests
   ```
   pytest tests/
   ```

## Project Structure

```
your-repo/
├── app/
│ ├── app.py # Main Flask app and models
│ ├── start.sh # Startup script for Docker container
├── tests/
│ └── test_planets.py # Pytest unit tests
├── requirements.txt
├── README.md
├── .gitignore
├── .env
├── Dockerfile  # Docker image build
├── docker-compose.yaml # Docker compose config
```

## Notes
- The app uses SQLite as the database
- JWT is used for authentication on protected endpoints
- Email notifications use Flask-Mail
- Database management commands are available as Flask CLI commands: db_create, db_drop, db_seed
- Do **not** commit your `venv` folder or environment variables.
- Add any additional dependencies to `requirements.txt` as your project grows.

- Other Resourses
    - pythonanywhere.com
    - digitalocean.com
    - gunicorn.org
    - nginx.com