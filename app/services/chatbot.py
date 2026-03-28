def get_department_suggestion(symptoms):
    """
    Rule-based chatbot logic.
    Inputs a symptom string and outputs a suggested department.
    """
    symptoms = symptoms.lower()
    
    rules = {
        'fever': 'General Physician',
        'cold': 'General Physician',
        'flu': 'General Physician',
        'chest pain': 'Cardiologist',
        'heart': 'Cardiologist',
        'skin': 'Dermatologist',
        'rash': 'Dermatologist',
        'acne': 'Dermatologist',
        'stomach': 'Gastroenterologist',
        'digestion': 'Gastroenterologist',
        'bone': 'Orthopedist',
        'joint': 'Orthopedist',
        'fracture': 'Orthopedist',
        'nerve': 'Neurologist',
        'headache': 'Neurologist',
        'brain': 'Neurologist',
        'eye': 'Ophthalmologist',
        'vision': 'Ophthalmologist',
        'tooth': 'Dentist',
        'teeth': 'Dentist'
    }
    
    for symptom, department in rules.items():
        if symptom in symptoms:
            return department
            
    return 'General Physician' # fallback
