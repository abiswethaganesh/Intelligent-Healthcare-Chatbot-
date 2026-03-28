from app.models import Appointment
from datetime import datetime, timedelta

def check_time_conflict(doctor_id, proposed_time, duration_minutes=30):
    """
    Check if the specific doctor is already booked for the proposed time.
    Prevents double booking by checking an interval.
    """
    start_time = proposed_time - timedelta(minutes=duration_minutes - 1)
    end_time = proposed_time + timedelta(minutes=duration_minutes - 1)
    
    # Check for overlapping appointments
    conflicting_appt = Appointment.query.filter(
        Appointment.doctor_id == doctor_id,
        Appointment.status != 'Cancelled',
        Appointment.time >= start_time,
        Appointment.time <= end_time
    ).first()
    
    return conflicting_appt is not None

def validate_doctor_availability(doctor, proposed_time):
    """
    Checks if proposed_time falls within doctor availability.
    Assuming availability is 'HH:MM-HH:MM'
    """
    try:
        avail_start_str, avail_end_str = doctor.availability.split('-')
        avail_start = datetime.strptime(avail_start_str, '%H:%M').time()
        avail_end = datetime.strptime(avail_end_str, '%H:%M').time()
        appt_time = proposed_time.time()
        
        return avail_start <= appt_time <= avail_end
    except Exception:
        # If format is wrong, approve just in case
        return True
