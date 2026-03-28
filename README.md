# Hospital Appointment Booking System

## Implementation Stack
- Backend: Flask, SQLAlchemy
- Frontend: HTML/CSS/JS with Jinja2 Templates
- DB: SQLite (easily switchable to MySQL)

## Features Included
- **Hospital Search**: Search by name, location, and specialization
- **Rule-based Chatbot**: NLP-less symptom mapper
- **Booking Engine**: Validations against double-booking and doctor hours
- **Role Scoping**: Access differences between `USER` and `ADMIN`

## Setup Instructions

1. **Navigate to the root directory**:
   ```bash
   cd C:/Users/vasan/.gemini/antigravity/scratch/hospital_system
   ```

2. **Create a virtual environment (Recommended)**:
   ```bash
   python -m venv venv
   # Activate it:
   # Windows: venv\\Scripts\\activate
   # Mac/Linux: source venv/bin/activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Initialize Database**:
   ```bash
   python setup_db.py
   ```
   *(This script handles schema creation and populates initial hospitals/doctors)*

5. **Run the App**:
   ```bash
   python run.py
   ```
   
6. **Open in Browser**:
   Navigate to `http://localhost:5000`

## Accounts

- **Admin Account**: `admin@hospital.com` | pw: `admin123`
- **User Account**: `user@test.com` | pw: `user123`

## Moving to MySQL
To use MySQL, modify the `SQLALCHEMY_DATABASE_URI` inside `config.py` to point to a MySQL database using `mysql-connector` or `pymysql`. For example:
`SQLALCHEMY_DATABASE_URI = 'mysql+mysqlconnector://user:password@localhost/hospital_system'`
