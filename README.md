# 🌍 Flask Planets API

A simple Flask REST API for **Listing**, **Adding**, **Editing**, and **Deleting** planets. Includes user **registration**, **login**, and **password recovery** via email.
This project uses **Flask**, **SQLAlchemy**, **JWT Authentication**, **Marshmallow for serialization**, and **Flask-Mail** for email integration.

---

## 🚀 Features

- ✅ CRUD operations on Planets
- 🔐 User Registration & JWT-based Login
- 🔁 Password reset via email
- 📧 Email integration with Flask-Mail
- 🧾 Token-based authentication
- 🗃 SQLite database for development

---

## 📦 Tech Stack

- Python 3.x
- Flask
- Flask-SQLAlchemy
- Marshmallow
- Flask-JWT-Extended
- Flask-Mail
- SQLite

---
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

3. **Install dependencies**  
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Flask app**  
   If your main file is `app.py`:
   ```bash
   flask run
   ```
   Or:
   ```bash
   python app.py
   ```

## Project Structure

```
your-repo/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
```

## Notes

- Do **not** commit your `venv` folder or environment variables.
- Add any additional dependencies to `requirements.txt` as your project grows.

- Other Resourses
    - pythonanywhere.com
    - digitalocean.com
    - gunicorn.org
    - nginx.com