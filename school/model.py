from app import db
from datetime import datetime
from flask_login import UserMixin

class User(db.Model,UserMixin):
    __tablename__='user'

    pid=db.Column(db.Integer, primary_key=True)
    username=db.Column(db.String(80), unique=True, nullable=False)
    password=db.Column(db.String(120), nullable=False)
    role=db.Column(db.String(20)) #admin teacher, parent student
    is_active= db.Column(db.Boolean, default=True)
    
    def __repr__(self):
        return f'<Person {self.username}>'

    def get_id(self):
        return str(self.pid)

class Student(db.Model):
    __tablename__='student'

    student_id=db.Column(db.Integer, primary_key=True)
    admission_no=db.Column(db.String(20), unique=True)
    photo=db.Column(db.String(200))
    dob=db.Column(db.Date)# done
    date_admitted=db.Column(db.Date, default=datetime.now)
    parent_phone=db.Column(db.String(20)) # done
    parent_name=db.Column(db.String(100)) # done
    full_name=db.Column(db.String(100)) # done
    gender=db.Column(db.String(20)) # done
    class_id=db.Column(db.Integer, db.ForeignKey('classroom.class_id'))
    classroom=db.relationship('ClassRoom', backref='student')


    def __repr__(self):
        return f'<Student {self.full_name}>'
    def __repr__(self):
        return f'<student_id {self.student_id}>'
    
class Teacher(db.Model):
    __tablename__='teacher'

    teacher_id=db.Column(db.Integer, primary_key=True)
    class_id=db.Column(db.Integer, db.ForeignKey('classroom.class_id'))
 

    staff_id=db.Column(db.String(80), unique=True )
    full_name=db.Column(db.String(100))
    phone=db.Column(db.String(20))
    qualification=db.Column(db.String(120))
    salary=db.Column(db.Float)
    classroom=db.relationship('ClassRoom', backref='teacher')



    def __repr__(self):
        return f'<Teacher {self.name}>'

    
class ClassRoom(db.Model):
    __tablename__='classroom'

    class_id=db.Column(db.Integer, primary_key=True)
    class_name=db.Column(db.String(80),  nullable=False)
   
    
    def __repr__(self):
        return f'<ClassRoom {self.class_name}> ,{self.class_id}'
    
class Subject(db.Model):
    __tablename__='subject'

    subject_id=db.Column(db.Integer, primary_key=True)
    name=db.Column(db.String(80) )
    


    def __repr__(self):
        return f'<Subject {self.name}> {self.abbrname}'

    
class Grade(db.Model):
    __tablename__='grade'

    grade_id=db.Column(db.Integer, primary_key=True)
    grade=db.Column(db.String(80), unique=True, nullable=False)
    min_mark=db.Column(db.Integer)
    max_mark=db.Column(db.Integer)
    interpretation=db.Column(db.String(80), nullable=False)


    def __repr__(self):
        return f'<Subject {self.grade}>'

    
class Result(db.Model):
    __tablename__='result'

    pid=db.Column(db.Integer, primary_key=True)
    grade=db.Column(db.String(10), nullable=False)
    marks=db.Column(db.Integer, nullable=False)
    
    def __repr__(self):
        return f'<Result {self.pid}>'
    
    
class Exam(db.Model):
    __tablename__='exam'

    exam_id=db.Column(db.Integer, primary_key=True)
    name=db.Column(db.String(80), unique=True, nullable=False)
    term=db.Column(db.String(80))
    year=db.Column(db.String(80))
    date=db.Column(db.Date, nullable=False)

    def __repr__(self):
        return f'<Exam {self.name}>'


    
    
class Fee(db.Model):
    __tablename__='fee'

    fee_id=db.Column(db.Integer, primary_key=True)
    amount=db.Column(db.Float, nullable=False)
    date=db.Column(db.Date, nullable=False)

    def __repr__(self):
        return f'<Fee {self.fee_id}>'
   
    
class FeeStructure(db.Model):
    __tablename__='fee_structure'

    fee_structure_id=db.Column(db.Integer, primary_key=True)
    amount_paid=db.Column(db.Float, nullable=False)
    balance=db.Column(db.Float, nullable=False)
    date_paid=db.Column(db.Date, nullable=False)
    receipt_number=db.Column(db.String(80))
    def __repr__(self):
        return f'<FeeStructure {self.fee_structure_id}>'
  
    
    
class Attendance(db.Model):
    __tablename__='attendance'

    attendance_id=db.Column(db.Integer, primary_key=True)
    date=db.Column(db.Date, nullable=False)
    status=db.Column(db.String(20), nullable=False)

    def __repr__(self):
        return f'<Attendance {self.attendance_id}>'
    
    
    
