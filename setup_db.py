from app import create_app, db
from app.models import User, Hospital, Doctor

app = create_app()

with app.app_context():
    # Create all tables
    db.create_all()
    
    # Add an admin user if not exists
    if not User.query.filter_by(email='admin@hospital.com').first():
        admin = User(name='Admin Manager', email='admin@hospital.com', role='ADMIN')
        admin.set_password('admin123')
        db.session.add(admin)
        
    # Add a normal user
    if not User.query.filter_by(email='user@test.com').first():
        user = User(name='Test User', email='user@test.com', role='USER')
        user.set_password('user123')
        db.session.add(user)
        
    # Add dummy hospitals
    if Hospital.query.count() == 0:
        h1 = Hospital(name='City Central Hospital', location='Downtown')
        h2 = Hospital(name='LifeCare Medical Center', location='Uptown')
        db.session.add_all([h1, h2])
        db.session.commit()
        
        # Add dummy doctors
        d1 = Doctor(name='Dr. Smith', specialization='Cardiologist', hospital_id=h1.id, availability='09:00-16:00')
        d2 = Doctor(name='Dr. Adams', specialization='General Physician', hospital_id=h1.id, availability='08:00-18:00')
        d3 = Doctor(name='Dr. Lee', specialization='Dermatologist', hospital_id=h2.id, availability='10:00-15:00')
        d4 = Doctor(name='Dr. Garcia', specialization='Neurologist', hospital_id=h2.id, availability='09:00-17:00')
        db.session.add_all([d1, d2, d3, d4])
        
    db.session.commit()
    print("Database synced and pseudo-data populated successfully!")
    print("Admin: admin@hospital.com / admin123")
    print("User : user@test.com / user123")
