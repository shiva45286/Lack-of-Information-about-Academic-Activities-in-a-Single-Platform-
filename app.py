from flask import Flask, send_from_directory, jsonify, request, redirect, url_for
from flask_cors import CORS
from models import db
from routes import api
import os

app = Flask(__name__, 
            template_folder='../',
            static_folder='../static')

# Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'your-secret-key-here-change-in-production'

# Initialize extensions
CORS(app)
db.init_app(app)

# Register blueprints
app.register_blueprint(api)

# Routes for serving HTML pages
@app.route('/')
def index():
    """Redirect root to login page"""
    return send_from_directory('..', 'login.html')

@app.route('/login')
def login_page():
    """Serve login page"""
    return send_from_directory('..', 'login.html')

@app.route('/admin')
def admin_dashboard():
    """Serve admin dashboard"""
    return send_from_directory('..', 'admin_dashboard.html')

@app.route('/student')
def student_dashboard():
    """Serve student dashboard"""
    return send_from_directory('..', 'dashboard_student.html')

@app.route('/teacher')
def teacher_dashboard():
    """Serve teacher dashboard"""
    return send_from_directory('..', 'dashboard_teacher.html')

# Initialize database and create sample data
def init_sample_data():
    """Create comprehensive sample data for demonstration"""
    from models import User, Student, Teacher, Event, Activity
    from datetime import datetime, timedelta
    
    # Check if data already exists
    if User.query.count() > 0:
        print("✓ Sample data already exists.")
        return
    
    print("Initializing comprehensive sample data...")
    
    # Create admin user
    admin_user = User(name='Admin User', email='admin@local', password='admin123', role='admin')
    db.session.add(admin_user)
    
    # Create comprehensive user dataset
    users_data = [
        # Students
        {'name': 'John Smith', 'email': 'john.smith@college.edu', 'password': 'student123', 'role': 'student'},
        {'name': 'Sarah Johnson', 'email': 'sarah.johnson@college.edu', 'password': 'student123', 'role': 'student'},
        {'name': 'Michael Chen', 'email': 'michael.chen@college.edu', 'password': 'student123', 'role': 'student'},
        {'name': 'Emma Davis', 'email': 'emma.davis@college.edu', 'password': 'student123', 'role': 'student'},
        {'name': 'James Wilson', 'email': 'james.wilson@college.edu', 'password': 'student123', 'role': 'student'},
        {'name': 'Olivia Martinez', 'email': 'olivia.martinez@college.edu', 'password': 'student123', 'role': 'student'},
        {'name': 'William Taylor', 'email': 'william.taylor@college.edu', 'password': 'student123', 'role': 'student'},
        {'name': 'Sophia Anderson', 'email': 'sophia.anderson@college.edu', 'password': 'student123', 'role': 'student'},
        {'name': 'Liam Thomas', 'email': 'liam.thomas@college.edu', 'password': 'student123', 'role': 'student'},
        {'name': 'Ava Jackson', 'email': 'ava.jackson@college.edu', 'password': 'student123', 'role': 'student'},
        {'name': 'Noah White', 'email': 'noah.white@college.edu', 'password': 'student123', 'role': 'student'},
        {'name': 'Isabella Harris', 'email': 'isabella.harris@college.edu', 'password': 'student123', 'role': 'student'},
        {'name': 'Ethan Martin', 'email': 'ethan.martin@college.edu', 'password': 'student123', 'role': 'student'},
        {'name': 'Mia Thompson', 'email': 'mia.thompson@college.edu', 'password': 'student123', 'role': 'student'},
        {'name': 'Lucas Garcia', 'email': 'lucas.garcia@college.edu', 'password': 'student123', 'role': 'student'},
        
        # Teachers
        {'name': 'Dr. Robert Brown', 'email': 'robert.brown@college.edu', 'password': 'teacher123', 'role': 'teacher'},
        {'name': 'Dr. Jennifer Lee', 'email': 'jennifer.lee@college.edu', 'password': 'teacher123', 'role': 'teacher'},
        {'name': 'Prof. David Garcia', 'email': 'david.garcia@college.edu', 'password': 'teacher123', 'role': 'teacher'},
        {'name': 'Dr. Lisa Rodriguez', 'email': 'lisa.rodriguez@college.edu', 'password': 'teacher123', 'role': 'teacher'},
        {'name': 'Prof. Thomas Moore', 'email': 'thomas.moore@college.edu', 'password': 'teacher123', 'role': 'teacher'},
        {'name': 'Dr. Emily Clark', 'email': 'emily.clark@college.edu', 'password': 'teacher123', 'role': 'teacher'},
        {'name': 'Prof. Daniel Lewis', 'email': 'daniel.lewis@college.edu', 'password': 'teacher123', 'role': 'teacher'},
    ]
    
    users = []
    for user_data in users_data:
        user = User(**user_data)
        db.session.add(user)
        users.append(user)
    
    db.session.commit()
    
    # Get all users for reference
    all_users = User.query.all()
    
    # Create comprehensive student dataset (15 students)
    students_data = [
        {'user_id': all_users[1].id, 'student_id': 'ST-001', 'academic_performance': 88.3, 'attendance': 94.5},
        {'user_id': all_users[2].id, 'student_id': 'ST-002', 'academic_performance': 91.2, 'attendance': 95.8},
        {'user_id': all_users[3].id, 'student_id': 'ST-003', 'academic_performance': 78.9, 'attendance': 87.5},
        {'user_id': all_users[4].id, 'student_id': 'ST-004', 'academic_performance': 85.7, 'attendance': 92.3},
        {'user_id': all_users[5].id, 'student_id': 'ST-005', 'academic_performance': 94.5, 'attendance': 98.2},
        {'user_id': all_users[6].id, 'student_id': 'ST-006', 'academic_performance': 82.3, 'attendance': 90.7},
        {'user_id': all_users[7].id, 'student_id': 'ST-007', 'academic_performance': 89.6, 'attendance': 93.4},
        {'user_id': all_users[8].id, 'student_id': 'ST-008', 'academic_performance': 76.8, 'attendance': 85.9},
        {'user_id': all_users[9].id, 'student_id': 'ST-009', 'academic_performance': 90.4, 'attendance': 96.1},
        {'user_id': all_users[10].id, 'student_id': 'ST-010', 'academic_performance': 87.1, 'attendance': 91.8},
        {'user_id': all_users[11].id, 'student_id': 'ST-011', 'academic_performance': 93.8, 'attendance': 97.5},
        {'user_id': all_users[12].id, 'student_id': 'ST-012', 'academic_performance': 81.5, 'attendance': 88.6},
        {'user_id': all_users[13].id, 'student_id': 'ST-013', 'academic_performance': 95.2, 'attendance': 99.1},
        {'user_id': all_users[14].id, 'student_id': 'ST-014', 'academic_performance': 84.9, 'attendance': 92.8},
        {'user_id': all_users[15].id, 'student_id': 'ST-015', 'academic_performance': 92.7, 'attendance': 96.9},
    ]
    
    for student_data in students_data:
        student = Student(**student_data)
        db.session.add(student)
    
    # Create comprehensive teacher dataset (7 teachers)
    teachers_data = [
        {'user_id': all_users[16].id, 'teacher_id': 'TC-001', 'department': 'Computer Science', 'classes_count': 5},
        {'user_id': all_users[17].id, 'teacher_id': 'TC-002', 'department': 'Mathematics', 'classes_count': 4},
        {'user_id': all_users[18].id, 'teacher_id': 'TC-003', 'department': 'Physics', 'classes_count': 3},
        {'user_id': all_users[19].id, 'teacher_id': 'TC-004', 'department': 'Chemistry', 'classes_count': 4},
        {'user_id': all_users[20].id, 'teacher_id': 'TC-005', 'department': 'English Literature', 'classes_count': 6},
        {'user_id': all_users[21].id, 'teacher_id': 'TC-006', 'department': 'Data Science', 'classes_count': 3},
        {'user_id': all_users[22].id, 'teacher_id': 'TC-007', 'department': 'Business Management', 'classes_count': 5},
    ]
    
    for teacher_data in teachers_data:
        teacher = Teacher(**teacher_data)
        db.session.add(teacher)
    
    # Create diverse sample events (12 events)
    events_data = [
        {'title': 'Machine Learning Workshop', 'description': 'Introduction to ML algorithms', 'event_type': 'workshop', 'start_date': datetime(2025, 11, 15, 10, 0), 'end_date': datetime(2025, 11, 15, 16, 0)},
        {'title': 'Annual Tech Symposium', 'description': 'Industry leaders discuss future of technology', 'event_type': 'seminar', 'start_date': datetime(2025, 11, 20, 9, 0), 'end_date': datetime(2025, 11, 20, 17, 0)},
        {'title': 'Mid-Term Examinations', 'description': 'Mid-semester assessments', 'event_type': 'exam', 'start_date': datetime(2025, 11, 25, 9, 0), 'end_date': datetime(2025, 11, 29, 17, 0)},
        {'title': 'Cultural Festival 2025', 'description': 'Annual college cultural celebration', 'event_type': 'cultural', 'start_date': datetime(2025, 12, 5, 10, 0), 'end_date': datetime(2025, 12, 7, 18, 0)},
        {'title': 'Hackathon 48hrs', 'description': '48-hour coding competition', 'event_type': 'workshop', 'start_date': datetime(2025, 12, 10, 18, 0), 'end_date': datetime(2025, 12, 12, 18, 0)},
        {'title': 'Career Fair 2025', 'description': 'Meet top recruiters and companies', 'event_type': 'seminar', 'start_date': datetime(2025, 12, 15, 10, 0), 'end_date': datetime(2025, 12, 15, 16, 0)},
        {'title': 'Sports Day', 'description': 'Inter-department sports competition', 'event_type': 'sports', 'start_date': datetime(2025, 12, 18, 8, 0), 'end_date': datetime(2025, 12, 18, 17, 0)},
        {'title': 'AI & Ethics Seminar', 'description': 'Discussion on ethical AI development', 'event_type': 'seminar', 'start_date': datetime(2025, 11, 22, 14, 0), 'end_date': datetime(2025, 11, 22, 16, 0)},
        {'title': 'Data Science Bootcamp', 'description': 'Intensive 3-day bootcamp', 'event_type': 'workshop', 'start_date': datetime(2025, 11, 28, 9, 0), 'end_date': datetime(2025, 11, 30, 17, 0)},
        {'title': 'Final Year Project Expo', 'description': 'Showcase of student projects', 'event_type': 'cultural', 'start_date': datetime(2025, 12, 20, 10, 0), 'end_date': datetime(2025, 12, 20, 18, 0)},
        {'title': 'Guest Lecture: Cloud Computing', 'description': 'Industry expert on AWS & Azure', 'event_type': 'seminar', 'start_date': datetime(2025, 11, 18, 15, 0), 'end_date': datetime(2025, 11, 18, 17, 0)},
        {'title': 'Cricket Tournament', 'description': 'Inter-college cricket championship', 'event_type': 'sports', 'start_date': datetime(2025, 12, 22, 9, 0), 'end_date': datetime(2025, 12, 24, 18, 0)},
    ]
    
    for event_data in events_data:
        event = Event(**event_data)
        db.session.add(event)
    
    # Create sample activities with variety (15 activities)
    activities_data = [
        {'user_id': 1, 'action': 'Logged into admin dashboard', 'status': 'completed'},
        {'user_id': 16, 'action': 'Updated course materials for CS101', 'status': 'completed'},
        {'user_id': 2, 'action': 'Submitted assignment for Mathematics', 'status': 'completed'},
        {'user_id': 17, 'action': 'Graded midterm exams', 'status': 'completed'},
        {'user_id': 3, 'action': 'Registered for Machine Learning Workshop', 'status': 'completed'},
        {'user_id': 18, 'action': 'Uploaded study materials - Python Programming', 'status': 'completed'},
        {'user_id': 4, 'action': 'Participated in coding competition', 'status': 'completed'},
        {'user_id': 19, 'action': 'Scheduled parent-teacher meeting', 'status': 'pending'},
        {'user_id': 5, 'action': 'Downloaded semester syllabus', 'status': 'completed'},
        {'user_id': 6, 'action': 'Submitted fee payment', 'status': 'completed'},
        {'user_id': 1, 'action': 'Created new user accounts (5)', 'status': 'completed'},
        {'user_id': 20, 'action': 'Published announcement - Holiday Notice', 'status': 'completed'},
        {'user_id': 7, 'action': 'Updated profile information', 'status': 'completed'},
        {'user_id': 8, 'action': 'Enrolled in Data Science course', 'status': 'completed'},
        {'user_id': 9, 'action': 'Attended AI Ethics seminar', 'status': 'completed'},
    ]
    
    for activity_data in activities_data:
        activity = Activity(**activity_data)
        db.session.add(activity)
    
    db.session.commit()
    
    print("✅ Comprehensive sample data initialized successfully!")
    print(f"📊 Total Users: {User.query.count()}")
    print(f"👨‍🎓 Total Students: {Student.query.count()}")
    print(f"👨‍🏫 Total Teachers: {Teacher.query.count()}")
    print(f"📅 Total Events: {Event.query.count()}")
    print(f"📋 Total Activities: {Activity.query.count()}")

# Create tables on startup
with app.app_context():
    db.create_all()
    print("✅ Database tables created!")
    init_sample_data()

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
