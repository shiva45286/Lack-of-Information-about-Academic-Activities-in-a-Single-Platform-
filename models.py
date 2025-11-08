from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    role = db.Column(db.String(20), nullable=False)  # 'student', 'teacher', 'admin'
    status = db.Column(db.String(20), default='active')  # 'active', 'inactive'
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    last_active = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'role': self.role,
            'status': self.status,
            'created_at': self.created_at.isoformat(),
            'last_active': self.last_active.isoformat()
        }


class Student(db.Model):
    __tablename__ = 'students'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    student_id = db.Column(db.String(20), unique=True, nullable=False)
    academic_performance = db.Column(db.Float, default=0.0)
    attendance = db.Column(db.Float, default=0.0)
    
    user = db.relationship('User', backref='student_profile')
    
    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'student_id': self.student_id,
            'name': self.user.name if self.user else '',
            'academic_performance': self.academic_performance,
            'attendance': self.attendance,
            'last_active': self.user.last_active.isoformat() if self.user else ''
        }


class Teacher(db.Model):
    __tablename__ = 'teachers'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    teacher_id = db.Column(db.String(20), unique=True, nullable=False)
    department = db.Column(db.String(100))
    classes_count = db.Column(db.Integer, default=0)
    
    user = db.relationship('User', backref='teacher_profile')
    
    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'teacher_id': self.teacher_id,
            'name': self.user.name if self.user else '',
            'department': self.department,
            'classes_count': self.classes_count,
            'last_active': self.user.last_active.isoformat() if self.user else ''
        }


class Event(db.Model):
    __tablename__ = 'events'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    event_type = db.Column(db.String(50))  # 'workshop', 'seminar', 'exam', etc.
    start_date = db.Column(db.DateTime, nullable=False)
    end_date = db.Column(db.DateTime)
    status = db.Column(db.String(20), default='active')  # 'active', 'completed', 'cancelled'
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'event_type': self.event_type,
            'start_date': self.start_date.isoformat(),
            'end_date': self.end_date.isoformat() if self.end_date else None,
            'status': self.status,
            'created_at': self.created_at.isoformat()
        }


class Activity(db.Model):
    __tablename__ = 'activities'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    action = db.Column(db.String(200), nullable=False)
    status = db.Column(db.String(20), default='completed')
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
    user = db.relationship('User', backref='activities')
    
    def to_dict(self):
        return {
            'id': self.id,
            'user_name': self.user.name if self.user else 'Unknown',
            'user_role': self.user.role if self.user else '',
            'action': self.action,
            'status': self.status,
            'timestamp': self.timestamp.isoformat()
        }




# Add this new model to backend/models.py

class Announcement(db.Model):
    __tablename__ = 'announcements'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    message = db.Column(db.Text, nullable=False)
    target_audience = db.Column(db.String(20), nullable=False)  # 'all', 'students', 'teachers'
    priority = db.Column(db.String(20), default='normal')  # 'normal', 'high', 'urgent'
    created_by = db.Column(db.Integer, db.ForeignKey('users.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), default='active')  # 'active', 'archived'
    
    creator = db.relationship('User', backref='announcements')
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'message': self.message,
            'target_audience': self.target_audience,
            'priority': self.priority,
            'created_by': self.creator.name if self.creator else 'Admin',
            'created_at': self.created_at.isoformat(),
            'status': self.status
        }



# Add to the END of your existing models.py file

class Attendance(db.Model):
    __tablename__ = 'attendance'
    
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)
    date = db.Column(db.Date, nullable=False)
    status = db.Column(db.String(20), default='present')  # 'present', 'absent', 'late'
    marked_by = db.Column(db.Integer, db.ForeignKey('users.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    student = db.relationship('Student', backref='attendance_records')
    marker = db.relationship('User', backref='marked_attendance')
    
    def to_dict(self):
        return {
            'id': self.id,
            'student_id': self.student_id,
            'student_name': self.student.user.name if self.student and self.student.user else '',
            'date': self.date.isoformat(),
            'status': self.status,
            'marked_by': self.marker.name if self.marker else 'System',
            'created_at': self.created_at.isoformat()
        }


class Grade(db.Model):
    __tablename__ = 'grades'
    
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)
    subject = db.Column(db.String(100), nullable=False)
    exam_type = db.Column(db.String(50))  # 'midterm', 'final', 'quiz', 'assignment'
    score = db.Column(db.Float, nullable=False)
    max_score = db.Column(db.Float, default=100.0)
    grade_letter = db.Column(db.String(2))  # 'A+', 'A', 'B+', etc.
    teacher_id = db.Column(db.Integer, db.ForeignKey('teachers.id'))
    exam_date = db.Column(db.Date)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    student = db.relationship('Student', backref='grades')
    teacher = db.relationship('Teacher', backref='grades_given')
    
    def calculate_letter_grade(self):
        percentage = (self.score / self.max_score) * 100
        if percentage >= 90: return 'A+'
        elif percentage >= 85: return 'A'
        elif percentage >= 80: return 'B+'
        elif percentage >= 75: return 'B'
        elif percentage >= 70: return 'C+'
        elif percentage >= 65: return 'C'
        elif percentage >= 60: return 'D'
        else: return 'F'
    
    def to_dict(self):
        return {
            'id': self.id,
            'student_id': self.student_id,
            'student_name': self.student.user.name if self.student and self.student.user else '',
            'subject': self.subject,
            'exam_type': self.exam_type,
            'score': self.score,
            'max_score': self.max_score,
            'percentage': round((self.score / self.max_score) * 100, 2),
            'grade_letter': self.grade_letter or self.calculate_letter_grade(),
            'teacher_name': self.teacher.user.name if self.teacher and self.teacher.user else '',
            'exam_date': self.exam_date.isoformat() if self.exam_date else None,
            'created_at': self.created_at.isoformat()
        }


class Assignment(db.Model):
    __tablename__ = 'assignments'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    subject = db.Column(db.String(100))
    teacher_id = db.Column(db.Integer, db.ForeignKey('teachers.id'), nullable=False)
    due_date = db.Column(db.DateTime, nullable=False)
    total_points = db.Column(db.Float, default=100.0)
    status = db.Column(db.String(20), default='active')  # 'active', 'closed'
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    teacher = db.relationship('Teacher', backref='assignments')
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'subject': self.subject,
            'teacher_name': self.teacher.user.name if self.teacher and self.teacher.user else '',
            'due_date': self.due_date.isoformat(),
            'total_points': self.total_points,
            'status': self.status,
            'created_at': self.created_at.isoformat()
        }


class AssignmentSubmission(db.Model):
    __tablename__ = 'assignment_submissions'
    
    id = db.Column(db.Integer, primary_key=True)
    assignment_id = db.Column(db.Integer, db.ForeignKey('assignments.id'), nullable=False)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)
    submission_text = db.Column(db.Text)
    file_url = db.Column(db.String(500))
    score = db.Column(db.Float)
    feedback = db.Column(db.Text)
    submitted_at = db.Column(db.DateTime, default=datetime.utcnow)
    graded_at = db.Column(db.DateTime)
    status = db.Column(db.String(20), default='submitted')  # 'submitted', 'graded', 'late'
    
    assignment = db.relationship('Assignment', backref='submissions')
    student = db.relationship('Student', backref='submissions')
    
    def to_dict(self):
        return {
            'id': self.id,
            'assignment_id': self.assignment_id,
            'assignment_title': self.assignment.title if self.assignment else '',
            'student_id': self.student_id,
            'student_name': self.student.user.name if self.student and self.student.user else '',
            'submission_text': self.submission_text,
            'file_url': self.file_url,
            'score': self.score,
            'feedback': self.feedback,
            'submitted_at': self.submitted_at.isoformat(),
            'graded_at': self.graded_at.isoformat() if self.graded_at else None,
            'status': self.status
        }


class Message(db.Model):
    __tablename__ = 'messages'
    
    id = db.Column(db.Integer, primary_key=True)
    sender_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    receiver_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    message = db.Column(db.Text, nullable=False)
    is_read = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    sender = db.relationship('User', foreign_keys=[sender_id], backref='sent_messages')
    receiver = db.relationship('User', foreign_keys=[receiver_id], backref='received_messages')
    
    def to_dict(self):
        return {
            'id': self.id,
            'sender_id': self.sender_id,
            'sender_name': self.sender.name if self.sender else '',
            'receiver_id': self.receiver_id,
            'receiver_name': self.receiver.name if self.receiver else '',
            'message': self.message,
            'is_read': self.is_read,
            'created_at': self.created_at.isoformat()
        }


# Add these models to backend/models.py

class Timetable(db.Model):
    __tablename__ = 'timetables'
    
    id = db.Column(db.Integer, primary_key=True)
    class_name = db.Column(db.String(100), nullable=False)
    day = db.Column(db.String(20), nullable=False)  # Monday, Tuesday, etc.
    start_time = db.Column(db.Time, nullable=False)
    end_time = db.Column(db.Time, nullable=False)
    subject = db.Column(db.String(100), nullable=False)
    teacher_id = db.Column(db.Integer, db.ForeignKey('teachers.id'))
    room_number = db.Column(db.String(50))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    teacher = db.relationship('Teacher', backref='timetable_slots')
    
    def to_dict(self):
        return {
            'id': self.id,
            'class_name': self.class_name,
            'day': self.day,
            'start_time': self.start_time.strftime('%H:%M'),
            'end_time': self.end_time.strftime('%H:%M'),
            'subject': self.subject,
            'teacher_name': self.teacher.user.name if self.teacher and self.teacher.user else '',
            'room_number': self.room_number,
            'created_at': self.created_at.isoformat()
        }


class VirtualClass(db.Model):
    __tablename__ = 'virtual_classes'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    meeting_link = db.Column(db.String(500))
    meeting_id = db.Column(db.String(100))
    meeting_password = db.Column(db.String(100))
    platform = db.Column(db.String(50), default='zoom')  # 'zoom', 'teams', 'meet'
    teacher_id = db.Column(db.Integer, db.ForeignKey('teachers.id'))
    scheduled_time = db.Column(db.DateTime, nullable=False)
    duration = db.Column(db.Integer, default=60)  # minutes
    recording_url = db.Column(db.String(500))
    status = db.Column(db.String(20), default='scheduled')  # 'scheduled', 'ongoing', 'completed'
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    teacher = db.relationship('Teacher', backref='virtual_classes')
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'meeting_link': self.meeting_link,
            'meeting_id': self.meeting_id,
            'platform': self.platform,
            'teacher_name': self.teacher.user.name if self.teacher and self.teacher.user else '',
            'scheduled_time': self.scheduled_time.isoformat(),
            'duration': self.duration,
            'status': self.status,
            'created_at': self.created_at.isoformat()
        }
