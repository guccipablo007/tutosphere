from main import db
from datetime import datetime

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), index=True, unique=True)
    password_hash = db.Column(db.String(128))

    def __repr__(self):
        return '<User {}>'.format(self.username)

class Group(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(128), index=True, unique=True)
    level = db.Column(db.String(128))
    max_students = db.Column(db.Integer)
    students = db.relationship('Student', backref='group', lazy='dynamic')
    lessons = db.relationship('Lesson', backref='group', lazy='dynamic')

    def __repr__(self):
        return '<Group {}>'.format(self.name)

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(128), index=True)
    nickname = db.Column(db.String(128))
    group_id = db.Column(db.Integer, db.ForeignKey('group.id'))
    registration_date = db.Column(db.DateTime, default=datetime.utcnow)
    amount_paid = db.Column(db.Float)
    package_details = db.Column(db.String(128))
    contact_info = db.Column(db.String(128))
    avatar = db.Column(db.String(128))
    lessons_total = db.Column(db.Integer, default=10)
    lessons_used = db.Column(db.Integer, default=0)
    attendances = db.relationship('Attendance', backref='student', lazy='dynamic')
    grades = db.relationship('Grade', backref='student', lazy='dynamic')

    def __repr__(self):
        return '<Student {}>'.format(self.full_name)

class Lesson(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    group_id = db.Column(db.Integer, db.ForeignKey('group.id'))
    lesson_date = db.Column(db.DateTime, default=datetime.utcnow)
    topic = db.Column(db.String(128))
    skills_focused = db.Column(db.String(128))
    materials_used = db.Column(db.String(128))
    homework = db.Column(db.String(128))
    attendances = db.relationship('Attendance', backref='lesson', lazy='dynamic')
    grades = db.relationship('Grade', backref='lesson', lazy='dynamic')

    def __repr__(self):
        return '<Lesson {}>'.format(self.topic)

class Attendance(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    lesson_id = db.Column(db.Integer, db.ForeignKey('lesson.id'))
    student_id = db.Column(db.Integer, db.ForeignKey('student.id'))
    status = db.Column(db.String(64))
    remarks = db.Column(db.String(256))

    def __repr__(self):
        return '<Attendance {} {} {}>'.format(self.lesson.topic, self.student.full_name, self.status)

class Grade(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    lesson_id = db.Column(db.Integer, db.ForeignKey('lesson.id'))
    student_id = db.Column(db.Integer, db.ForeignKey('student.id'))
    grade = db.Column(db.String(64))
    points = db.Column(db.Integer)

    def __repr__(self):
        return '<Grade {} {} {}>'.format(self.lesson.topic, self.student.full_name, self.grade)
