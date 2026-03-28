from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app import db
from app.models import Appointment, Doctor, Hospital, User
from app.services.booking import check_time_conflict, validate_doctor_availability
from datetime import datetime

user_bp = Blueprint('user', __name__)

@user_bp.before_request
@login_required
def require_user():
    if not current_user.is_authenticated:
        return redirect(url_for('auth.login'))

@user_bp.route('/dashboard')
def dashboard():
    appointments = Appointment.query.filter_by(user_id=current_user.id).order_by(Appointment.time.desc()).all()
    hospital_count = Hospital.query.count()
    patient_count = User.query.filter_by(role='USER').count()
    return render_template('user/dashboard.html', appointments=appointments, hospital_count=hospital_count, patient_count=patient_count)

@user_bp.route('/book/<int:doctor_id>', methods=['GET', 'POST'])
def book_appointment(doctor_id):
    doctor = Doctor.query.get_or_404(doctor_id)
    
    if request.method == 'POST':
        time_str = request.form.get('time')
        try:
            proposed_time = datetime.strptime(time_str, '%Y-%m-%dT%H:%M')
            
            # 1. Check if past time
            if proposed_time < datetime.now():
                flash('Cannot book appointments in the past.', 'error')
                return redirect(url_for('user.book_appointment', doctor_id=doctor_id))
                
            # 2. Check Doctor Availability
            if not validate_doctor_availability(doctor, proposed_time):
                flash(f'Doctor is only available between {doctor.availability}.', 'error')
                return redirect(url_for('user.book_appointment', doctor_id=doctor_id))
                
            # 3. Check for double booking conflicts
            if check_time_conflict(doctor_id, proposed_time):
                flash('This time slot is already booked or too close to another appointment.', 'error')
                return redirect(url_for('user.book_appointment', doctor_id=doctor_id))
                
            # Valid appointment!
            appt = Appointment(user_id=current_user.id, doctor_id=doctor.id, time=proposed_time)
            db.session.add(appt)
            db.session.commit()
            flash('Appointment booked successfully!', 'success')
            return redirect(url_for('user.dashboard'))
            
        except ValueError:
            flash('Invalid date/time format.', 'error')
            
    return render_template('user/book_appointment.html', doctor=doctor)

@user_bp.route('/appointment/<int:appt_id>/cancel', methods=['POST'])
def cancel_appointment(appt_id):
    appt = Appointment.query.get_or_404(appt_id)
    if appt.user_id != current_user.id:
        flash('Unauthorized.', 'error')
        return redirect(url_for('user.dashboard'))
        
    appt.status = 'Cancelled'
    db.session.commit()
    flash('Appointment cancelled.', 'info')
    return redirect(url_for('user.dashboard'))
    
@user_bp.route('/appointment/<int:appt_id>/reschedule', methods=['POST'])
def reschedule_appointment(appt_id):
    appt = Appointment.query.get_or_404(appt_id)
    if appt.user_id != current_user.id:
        flash('Unauthorized.', 'error')
        return redirect(url_for('user.dashboard'))
        
    new_time_str = request.form.get('new_time')
    try:
        proposed_time = datetime.strptime(new_time_str, '%Y-%m-%dT%H:%M')
        
        if check_time_conflict(appt.doctor_id, proposed_time):
             flash('Conflict with another appointment.', 'error')
        else:
            appt.time = proposed_time
            appt.status = 'Rescheduled'
            db.session.commit()
            flash('Appointment rescheduled successfully.', 'success')
            
    except ValueError:
        flash('Invalid date/time.', 'error')
        
    return redirect(url_for('user.dashboard'))
