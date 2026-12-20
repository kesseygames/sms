from datetime import datetime
from flask import abort, render_template,request,flash,redirect, url_for
from model import User, Student, Teacher, Subject, Result,User,Grade, Exam, Fee,FeeStructure, Attendance,ClassRoom
from flask_login import login_user,logout_user,login_required

def register_route(app,db,bcrypt):
    @app.before_request
    def before_request():
        if request.endpoint in ['administration', 'studentmanagement', 'allStudent', 'addST', 'deletestudent', 'editstudent',
                                'tee', 'deleteTeacher', 'editTeacher', 'addTee', 'classSection', 'getClass', 'deleteClass']:
            if not hasattr(request, 'user') or not request.user.is_authenticated:
                return redirect(url_for('login'))           
    
    @app.route('/',methods=['GET','POST'])
    def home():
       
        return render_template('landing.html')
  
    @app.route('/landing',methods=['GET','POST'])
    def landing():
       
        return render_template('landing.html')
       


    # Login
    @app.route('/login',methods=['GET','POST'])
    def login():
        if request.method =='GET':
            return render_template('login.html')
        elif request.method=='POST':
            username= request.form.get('user')
            password= request.form.get('password')


            user=User.query.filter(User.username== username).first()

            if user and bcrypt.check_password_hash(user.password,password):
                login_user(user)
                
                return redirect(url_for('administration'))
            else:
                flash('Invalid username or password')
                return render_template('login.html') 
        
        
            

    # signUp
    @app.route('/signup',methods=['GET','POST'])
    def signup():
        if request.method=='GET':
            return render_template('signup.html')
        elif request.method=='POST':
            username= request.form.get('user')
            password= request.form.get('password')
            comfirmpassword= request.form.get('comfirmpassword')

            if password != comfirmpassword:
                  flash("Password don't match")
                  return render_template('signup.html')

            elif len(password)<6:
                  flash("Password is too short")
                  return render_template('signup.html')

            else:
                             
                hash_password= bcrypt.generate_password_hash(password)
                people=User(username=username,password=hash_password)
                
                db.session.add(people)
                db.session.commit()
          
            return redirect(url_for('login'))
        
  
  
#   subject and Grade
    @app.route('/subject&grade', methods=['GET', 'POST'])
    def subjectgrade():
        allSubject = Subject.query.all()
        allgrade = Grade.query.all()

        if request.method == 'GET':
            return render_template('subject&grade.html',
                                    allSubject=allSubject, allgrade=allgrade)

        form_type = request.form.get('form_type')

        if form_type == 'subject':
            full_name = request.form.get('full_name')
            
            if full_name:
                subject = Subject(name=full_name,)
                db.session.add(subject)
                db.session.commit()

        elif form_type == 'grade':
            grade_name = request.form.get('grade')
            min_mark = request.form.get('min_mark')
            max_mark = request.form.get('max_mark')
            interpretation = request.form.get('interpretation')

            if grade_name and min_mark and max_mark and interpretation:
                grade = Grade(
                    grade=grade_name,
                    min_mark=min_mark,
                    max_mark=max_mark,
                    interpretation=interpretation
                )
                db.session.add(grade)
                db.session.commit()

        allSubject = Subject.query.all()
        allgrade = Grade.query.all()
        return render_template('subject&grade.html', allSubject=allSubject, allgrade=allgrade)

    @app.route('/subject&grade/deleteSubject/<pid>', methods=['POST'])
    def deleteSubject(pid):
        subject = Subject.query.filter_by(subject_id=pid).first()
        if subject:
            db.session.delete(subject)
            db.session.commit()
        return redirect(url_for('subjectgrade'))

    @app.route('/subject&grade/deleteGrade/<pid>', methods=['POST'])
    def deleteGrade(pid):
        grade = Grade.query.filter_by(grade_id=pid).first()
        if grade:
            db.session.delete(grade)
            db.session.commit()
        return redirect(url_for('subjectgrade'))






    @app.route('/administration',methods=['GET'])
    @login_required
    def administration():
            students=Student.query.all()
            male_students=Student.query.filter(
                  db.func.lower(Student.gender) == 'male'
            ).count()
            female_students=Student.query.filter(
                  db.func.lower(Student.gender) == 'female'
            ).count()
            total_exams=Exam.query.count()
            total_teachers=Teacher.query.count()
            total_students=Student.query.count()
            total_income=db.session.query(
                  db.func.coalesce(db.func.sum(FeeStructure.amount_paid), 0)
            ).scalar()
            return render_template(
                  'administration.html',
                  students=students,
                  male_students=male_students,
                  female_students=female_students,
                  total_exams=total_exams,
                  total_teachers=total_teachers,
                  total_students=total_students,
                  total_income=total_income
            )





# studentmanagement
    @app.route('/studentmanagement',methods=['GET'])
    @login_required
    def studentmanagement():
           students=Student.query.all()
           allClassRoom=ClassRoom.query.all()
           return render_template('allStudent.html', students=students, allClassRoom=allClassRoom)
                   
    @app.route('/allstudent',methods=['GET'])
    @login_required
    def allStudent():
            students=Student.query.all()
            allClassRoom=ClassRoom.query.all()
            return render_template('allStudent.html',students=students,allClassRoom=allClassRoom)
                   
             

    @app.route('/addST',methods=['GET','POST'])
    @login_required
    def addST():
            allClassRoom=ClassRoom.query.all()

            if request.method=="GET":
                      return render_template('addST.html',allClassRoom=allClassRoom )

            admission_no=request.form.get('admission', '').strip()
            dob_value=request.form.get('dob', '').strip()
            name=request.form.get('name', '').strip()
            parentName=request.form.get('parentName', '').strip()
            parentphone=request.form.get('pNumber', '').strip()
            gender=request.form.get('gender', '').strip()
            class_id=request.form.get('class_id', type=int)

            if not all((admission_no, dob_value, name, parentName, parentphone, gender)):
                flash('Please fill in all required fields.')
                return render_template('addST.html', allClassRoom=allClassRoom)

            try:
                dob=datetime.strptime(dob_value, '%Y-%m-%d').date()
            except ValueError:
                flash('Enter a valid date of birth.')
                return render_template('addST.html', allClassRoom=allClassRoom)

            if class_id is None or db.session.get(ClassRoom, class_id) is None:
                flash('Select a valid class.')
                return render_template('addST.html', allClassRoom=allClassRoom)

            student=Student(
                  admission_no=admission_no,
                  dob=dob,
                  parent_name=parentName,
                  parent_phone=parentphone,
                  class_id=class_id,
                  gender=gender,
                  full_name=name
            )
            db.session.add(student)
            db.session.commit()

            return redirect(url_for('allStudent'))
                   

    @app.route('/allstudent/deleteStudent/<int:pid>',methods=['POST'])
    @login_required
    def deletestudent(pid):
            
                    students=Student.query.filter_by(student_id=pid).first()
                    if students is None:
                          abort(404)
        
                     
                  
                    db.session.delete(students)
                    db.session.commit()
                         
                    return  redirect(url_for('allStudent'))
                    
                
    @app.route('/editStudent/<int:pid>',methods=['GET','POST'])
    @login_required
    def editstudent(pid):

                students=Student.query.get_or_404(pid)
                if request.method=='POST':
                    students.admission_no=request.form.get('admission')
                    students.dob=request.form.get('dob')
                    students.full_name=request.form.get('name')
                    students.parentName=request.form.get('parentName')
                    students.parentphone=request.form.get('pNumber')                  
                    students.gender= request.form.get('gender')
                    students.class_id=request.form.get('class_id')

                    db.session.commit()
                # /print(request.form)
                    return redirect(url_for('allStudent'))
                elif request.method=='GET':
                      allClassRoom=ClassRoom.query.all()
                      students=Student.query.all()

                      return render_template('editStudent.html',students=students,allClassRoom=allClassRoom) 
                            
                    
               
                             
                return  redirect(url_for('allStudent'))
                        
        

# Teacher routes
    @app.route('/tee',methods=['GET'])
    @login_required
    def tee():
            if request.method== "GET":
                  teachers=Teacher.query.all()
                  return render_template('tee.html',teachers=teachers)
    
    
                       
    @app.route('/tee/deleteTeacher/<int:pid>',methods=['POST'])
    @login_required
    def deleteTeacher(pid):
            
                    people=Teacher.query.filter_by(teacher_id=pid).first()
                    if people is None:
                          abort(404)
        
                     
                  
                    db.session.delete(people)
                    db.session.commit()
                    return redirect(url_for('tee'))
                    
  
  
  
    @app.route('/editTeacher/<int:pid>',methods=['GET','POST'])
    @login_required
    def editTeacher(pid):

        teacher=Teacher.query.get_or_404(pid)
        if request.method=='GET':
            allClassRoom=ClassRoom.query.all()
            
            return render_template('editTeacher.html',allClassRoom=allClassRoom,teacher=teacher)
        elif request.method=='POST':
            teacher.full_name=request.form.get('name')
            teacher.staff_id=request.form.get('staff_id')
            teacher. phone=request.form.get('phoneNumber')
            teacher.salary=request.form.get('salary')
            teacher.subject=request.form.get('subject')
            teacher.qualification=request.form.get('qualification')
            teacher.class_id=request.form.get('class_id')
            
            
            if teacher:
                  
                  db.session.commit()
                    
                  return redirect('/tee')
            else:
                  flash('please fill all input')
                  return render_template('tee.html' )

            return render_template('tee.html' )           
   
   
    @app.route('/addTee',methods=['GET','POST'])
    @login_required
    def addTee():

        if request.method=='GET':
            allClassRoom=ClassRoom.query.all()
            
            return render_template('addTee.html',allClassRoom=allClassRoom )
        elif request.method=='POST':
            full_name=request.form.get('name')
            staff_id=request.form.get('staff_id')
            phone=request.form.get('phoneNumber')
            salary=request.form.get('salary')
            subject=request.form.get('subject')
            qualification=request.form.get('qualification')
            class_id=request.form.get('class_id')
            
            teacher=Teacher(full_name=full_name,staff_id=staff_id,phone=phone,salary=salary,
                            qualification=qualification,class_id=class_id)

            if teacher:
                  db.session.add(teacher)
                  db.session.commit()
                  people=Teacher.query.all()      
                  return redirect('/tee')
            else:
                  flash('please fill all input')
                  return render_template('tee.html' )

            return render_template('tee.html' )           

        
  
  
  
  


#    class & section
    @app.route('/classSection', methods=['GET', 'POST'])
    @login_required
    def classSection():

        if request.method=="POST":
            class_name=request.form.get('class_name')
            allClassRoom=ClassRoom(class_name=class_name)

        
            if allClassRoom:
                        db.session.add(allClassRoom)
                        db.session.commit()
                
                        return redirect (url_for('classSection'))
            else:
                        flash('please fill all input')
                        return render_template('classSection.html' )
                            
        
        elif request.method == 'GET':
            allClassRoom=ClassRoom.query.all()
            return render_template('classSection.html', allClassRoom=allClassRoom )
   
   
    @app.route('/getClass', methods=['GET', 'POST'])
    @login_required
    def getClass():
        allClassRoom=ClassRoom.query.all()
        students=Student.query.all()
        selected_class_id=None

        if request.method=='POST':
              selected_class_id=request.form.get('class_id1', type=int)
              if selected_class_id is None:
                    abort(400, description='Select a valid class.')
              students=Student.query.filter_by(class_id=selected_class_id).all()

        return render_template(
              'allStudent.html',
              allClassRoom=allClassRoom,
              students=students,
              selected_class_id=selected_class_id
        )

      

       
            
        
        


    @app.route('/classSection/deleteClass/<pid>', methods=['POST'])
    @login_required
    def deleteClass(pid):
        ClassRoomdetele = ClassRoom.query.filter_by(class_id=pid).first()
        if ClassRoom:
            db.session.delete(ClassRoomdetele)
            db.session.commit()
               
            
        return redirect(url_for('classSection'))


   
   
   

        
    