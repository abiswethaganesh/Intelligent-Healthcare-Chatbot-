from flask import Blueprint, render_template, request, jsonify
from app.models import Hospital, Doctor
from app.services.chatbot import get_department_suggestion
from sqlalchemy import or_

main = Blueprint('main', __name__)

@main.route('/')
def index():
    return render_template('index.html')

@main.route('/search')
def search():
    query = request.args.get('q', '')
    if query:
        # Search by Hospital Name, Location, or Doctor Specialization
        hospitals = Hospital.query.join(Doctor, Hospital.id == Doctor.hospital_id, isouter=True)\
            .filter(
                or_(
                    Hospital.name.ilike(f'%{query}%'),
                    Hospital.location.ilike(f'%{query}%'),
                    Doctor.specialization.ilike(f'%{query}%')
                )
            ).distinct().all()
    else:
        hospitals = Hospital.query.all()
        
    return render_template('search_results.html', hospitals=hospitals, query=query)

@main.route('/hospital/<int:hospital_id>')
def hospital_detail(hospital_id):
    hospital = Hospital.query.get_or_404(hospital_id)
    return render_template('hospital_detail.html', hospital=hospital)

@main.route('/api/chatbot', methods=['POST'])
def chatbot_api():
    """API endpoint for chatbot logic."""
    data = request.get_json()
    if not data or 'message' not in data:
        return jsonify({'error': 'Invalid request'}), 400
        
    symptoms = data['message']
    department = get_department_suggestion(symptoms)
    
    # Fetch a quick stat to be helpful
    docs = Doctor.query.filter(Doctor.specialization.ilike(f'%{department}%')).count()
    
    response_msg = f"Based on your symptoms, I suggest consulting a <strong>{department}</strong>. We have {docs} doctors matching this specialization. Use the search bar to find them!"
    return jsonify({
        'reply': response_msg,
        'department': department
    })
