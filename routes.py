from flask import Blueprint, jsonify, request
from models import db, User, Student, Teacher, Event, Activity
from datetime import datetime, timedelta
import random

api = Blueprint('api', __name__)

# Authentication endpoint
@api.route('/api/auth/login', methods=['POST'])
def login():
    """Handle admin login"""
    data = request.json
    email = data.get('email')
    password = data.get('password')
    
    # Simple authentication (in production, use hashed passwords and database)
    if email == 'admin@local' and password == 'admin123':
        return jsonify({
            'success': True,
            'message': 'Login successful',
            'user': {
                'email': email,
                'role': 'admin',
                'name': 'Admin User'
            }
        }), 200
    else:
        return jsonify({
            'success': False,
            'message': 'Invalid email or password'
        }), 401

@api.route('/api/auth/logout', methods=['POST'])
def logout():
    """Handle logout"""
    return jsonify({
        'success': True,
        'message': 'Logged out successfully'
    }), 200

# Dashboard Statistics
@api.route('/api/stats', methods=['GET'])
def get_stats():
    total_students = Student.query.count()
    total_teachers = Teacher.query.count()
    active_events = Event.query.filter_by(status='active').count()
    
    # Calculate average attendance
    students = Student.query.all()
    avg_attendance = sum([s.attendance for s in students]) / len(students) if students else 0
    
    return jsonify({
        'total_students': total_students,
        'total_teachers': total_teachers,
        'active_events': active_events,
        'avg_attendance': round(avg_attendance, 1)
    })

# Recent Activities
@api.route('/api/activities/recent', methods=['GET'])
def get_recent_activities():
    activities = Activity.query.order_by(Activity.timestamp.desc()).limit(10).all()
    return jsonify([activity.to_dict() for activity in activities])

# User Management
@api.route('/api/users', methods=['GET'])
def get_users():
    users = User.query.all()
    return jsonify([user.to_dict() for user in users])

@api.route('/api/users', methods=['POST'])
def create_user():
    data = request.json
    
    new_user = User(
        name=data['name'],
        email=data['email'],
        role=data['role'],
        status=data.get('status', 'active')
    )
    
    db.session.add(new_user)
    db.session.commit()
    
    # Log activity
    activity = Activity(user_id=new_user.id, action=f"User {new_user.name} created")
    db.session.add(activity)
    db.session.commit()
    
    return jsonify(new_user.to_dict()), 201

@api.route('/api/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    user = User.query.get_or_404(user_id)
    data = request.json
    
    user.name = data.get('name', user.name)
    user.email = data.get('email', user.email)
    user.role = data.get('role', user.role)
    user.status = data.get('status', user.status)
    
    db.session.commit()
    
    return jsonify(user.to_dict())

@api.route('/api/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    user = User.query.get_or_404(user_id)
    db.session.delete(user)
    db.session.commit()
    
    return jsonify({'message': 'User deleted successfully'})

# Student Management
@api.route('/api/students', methods=['GET'])
def get_students():
    students = Student.query.all()
    return jsonify([student.to_dict() for student in students])

@api.route('/api/students/<int:student_id>', methods=['GET'])
def get_student(student_id):
    student = Student.query.get_or_404(student_id)
    return jsonify(student.to_dict())

# Teacher Management
@api.route('/api/teachers', methods=['GET'])
def get_teachers():
    teachers = Teacher.query.all()
    return jsonify([teacher.to_dict() for teacher in teachers])

@api.route('/api/teachers/<int:teacher_id>', methods=['GET'])
def get_teacher(teacher_id):
    teacher = Teacher.query.get_or_404(teacher_id)
    return jsonify(teacher.to_dict())

# Event Management
@api.route('/api/events', methods=['GET'])
def get_events():
    events = Event.query.all()
    return jsonify([event.to_dict() for event in events])

@api.route('/api/events', methods=['POST'])
def create_event():
    data = request.json
    
    new_event = Event(
        title=data['title'],
        description=data.get('description', ''),
        event_type=data.get('event_type', 'general'),
        start_date=datetime.fromisoformat(data['start_date']),
        end_date=datetime.fromisoformat(data['end_date']) if data.get('end_date') else None,
        status=data.get('status', 'active')
    )
    
    db.session.add(new_event)
    db.session.commit()
    
    return jsonify(new_event.to_dict()), 201

# System Health
@api.route('/api/system/health', methods=['GET'])
def system_health():
    return jsonify({
        'server_status': 'online',
        'uptime': '99.9%',
        'database_performance': 'optimal',
        'response_time': '45ms',
        'storage_used': 75,
        'storage_total': 100,
        'active_sessions': random.randint(300, 400)
    })




# ... your existing routes ...

# ADD THESE NEW ROUTES AT THE END:
@api.route('/api/announcements', methods=['GET'])
def get_announcements():
    """Get all announcements"""
    from models import Announcement  # Import here
    announcements = Announcement.query.order_by(Announcement.created_at.desc()).all()
    return jsonify([announcement.to_dict() for announcement in announcements])

@api.route('/api/announcements', methods=['POST'])
def create_announcement():
    """Create new announcement"""
    from models import Announcement, Activity  # Import here
    
    data = request.json
    
    # Create announcement
    new_announcement = Announcement(
        title=data['title'],
        message=data['message'],
        target_audience=data['target_audience'],
        priority=data.get('priority', 'normal'),
        created_by=1  # Admin user ID (you can make this dynamic)
    )
    
    db.session.add(new_announcement)
    db.session.commit()
    
    # Also create activity log
    activity = Activity(
        user_id=1,
        action=f"Sent announcement: {data['title']} to {data['target_audience']}",
        status='completed'
    )
    db.session.add(activity)
    db.session.commit()
    
    return jsonify(new_announcement.to_dict()), 201

@api.route('/api/announcements/<int:announcement_id>', methods=['DELETE'])
def delete_announcement(announcement_id):
    """Delete announcement"""
    from models import Announcement
    announcement = Announcement.query.get_or_404(announcement_id)
    db.session.delete(announcement)
    db.session.commit()
    
    return jsonify({'message': 'Announcement deleted successfully'})

@api.route('/api/announcements/<int:announcement_id>/archive', methods=['PUT'])
def archive_announcement(announcement_id):
    """Archive announcement"""
    from models import Announcement
    announcement = Announcement.query.get_or_404(announcement_id)
    announcement.status = 'archived'
    db.session.commit()
    
    return jsonify(announcement.to_dict())



# Add these routes to backend/routes.py

# Timetable endpoints
@api.route('/api/timetable', methods=['GET'])
def get_timetable():
    """Get all timetable entries"""
    from models import Timetable
    timetables = Timetable.query.all()
    return jsonify([t.to_dict() for t in timetables])

@api.route('/api/timetable', methods=['POST'])
def create_timetable_entry():
    """Create new timetable entry"""
    from models import Timetable
    from datetime import datetime
    
    data = request.json
    
    new_entry = Timetable(
        class_name=data['class_name'],
        day=data['day'],
        start_time=datetime.strptime(data['start_time'], '%H:%M').time(),
        end_time=datetime.strptime(data['end_time'], '%H:%M').time(),
        subject=data['subject'],
        teacher_id=data.get('teacher_id'),
        room_number=data.get('room_number')
    )
    
    db.session.add(new_entry)
    db.session.commit()
    
    return jsonify(new_entry.to_dict()), 201

# Virtual class endpoints
@api.route('/api/virtual-classes', methods=['GET'])
def get_virtual_classes():
    """Get all virtual classes"""
    from models import VirtualClass
    classes = VirtualClass.query.order_by(VirtualClass.scheduled_time.desc()).all()
    return jsonify([c.to_dict() for c in classes])

@api.route('/api/virtual-classes', methods=['POST'])
def create_virtual_class():
    """Create new virtual class/meeting"""
    from models import VirtualClass
    from datetime import datetime
    
    data = request.json
    
    # Generate meeting link (in production, use actual Zoom/Teams API)
    meeting_id = f"{random.randint(100, 999)}-{random.randint(100, 999)}-{random.randint(100, 999)}"
    meeting_link = f"https://zoom.us/j/{meeting_id.replace('-', '')}"
    
    new_class = VirtualClass(
        title=data['title'],
        meeting_link=meeting_link,
        meeting_id=meeting_id,
        meeting_password=data.get('password', f"{random.randint(100000, 999999)}"),
        platform=data.get('platform', 'zoom'),
        teacher_id=data.get('teacher_id', 1),
        scheduled_time=datetime.fromisoformat(data['scheduled_time']),
        duration=data.get('duration', 60)
    )
    
    db.session.add(new_class)
    db.session.commit()
    
    return jsonify(new_class.to_dict()), 201
