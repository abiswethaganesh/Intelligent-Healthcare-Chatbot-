from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app import db
from app.models import Appointment, Doctor, Hospital, User

admin_bp = Blueprint('admin', __name__)

@admin_bp.before_request
@login_required
def require_admin():
    if not current_user.is_admin():
        flash('Admin access required.', 'error')
        return redirect(url_for('main.index'))

@admin_bp.route('/dashboard')
def dashboard():
    doctors = Doctor.query.all()
    appointments = Appointment.query.order_by(Appointment.time.desc()).all()
    hospitals = Hospital.query.all()
    hospital_count = Hospital.query.count()
    patient_count = User.query.filter_by(role='USER').count()
    return render_template('admin/dashboard.html', doctors=doctors, appointments=appointments, hospitals=hospitals, hospital_count=hospital_count, patient_count=patient_count)

@admin_bp.route('/appointment/<int:appt_id>/status', methods=['POST'])
def update_status(appt_id):
    appt = Appointment.query.get_or_404(appt_id)
    new_status = request.form.get('status')
    if new_status in ['Scheduled', 'Rescheduled', 'Cancelled']:
        appt.status = new_status
        db.session.commit()
        flash('Status updated.', 'success')
    return redirect(url_for('admin.dashboard'))
    
@admin_bp.route('/doctor/add', methods=['POST'])
def add_doctor():
    name = request.form.get('name')
    specialization = request.form.get('specialization')
    hospital_id = request.form.get('hospital_id')
    availability = request.form.get('availability', '09:00-17:00')
    
    if name and specialization and hospital_id:
        doc = Doctor(name=name, specialization=specialization, hospital_id=hospital_id, availability=availability)
        db.session.add(doc)
        db.session.commit()
        flash('Doctor added successfully.', 'success')
    return redirect(url_for('admin.dashboard'))

@admin_bp.route('/hospital/add', methods=['POST'])
def add_hospital():
    name = request.form.get('name')
    location = request.form.get('location')
    
    if name and location:
        hospital = Hospital(name=name, location=location)
        db.session.add(hospital)
        db.session.commit()
        flash('Hospital added successfully.', 'success')
    else:
        flash('Please provide both name and location for the hospital.', 'error')
    return redirect(url_for('admin.dashboard'))
