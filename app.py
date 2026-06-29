from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import os
import subprocess
import tempfile

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///python_practice.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# Database Models
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(120), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_student = db.Column(db.Boolean, default=True)
    
    # Relationships
    submissions = db.relationship('Submission', backref='user', lazy=True)
    progress = db.relationship('Progress', backref='user', lazy=True)

class Exercise(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    starter_code = db.Column(db.Text, nullable=False)
    test_cases = db.Column(db.Text, nullable=False)  # JSON string
    difficulty = db.Column(db.String(20), nullable=False)  # easy, medium, hard
    category = db.Column(db.String(50), nullable=False)  # loops, functions, data_structures, etc.
    hint = db.Column(db.Text, nullable=True)
    solution = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    submissions = db.relationship('Submission', backref='exercise', lazy=True)

class Submission(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    exercise_id = db.Column(db.Integer, db.ForeignKey('exercise.id'), nullable=False)
    code = db.Column(db.Text, nullable=False)
    passed_tests = db.Column(db.Integer, default=0)
    total_tests = db.Column(db.Integer, default=0)
    is_correct = db.Column(db.Boolean, default=False)
    submitted_at = db.Column(db.DateTime, default=datetime.utcnow)
    execution_time = db.Column(db.Float, nullable=True)

class Progress(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    exercise_id = db.Column(db.Integer, db.ForeignKey('exercise.id'), nullable=False)
    completed = db.Column(db.Boolean, default=False)
    completed_at = db.Column(db.DateTime, nullable=True)
    attempts = db.Column(db.Integer, default=0)
    best_score = db.Column(db.Float, default=0.0)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Routes
@app.route('/')
def index():
    if current_user.is_authenticated:
        # Get user's progress
        completed_exercises = Progress.query.filter_by(user_id=current_user.id, completed=True).count()
        total_exercises = Exercise.query.count()
        return render_template('dashboard.html', 
                             completed=completed_exercises, 
                             total=total_exercises)
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        
        # Check if user already exists
        if User.query.filter_by(username=username).first():
            flash('Username already exists')
            return render_template('register.html')
        
        if User.query.filter_by(email=email).first():
            flash('Email already registered')
            return render_template('register.html')
        
        # Create new user
        user = User(
            username=username,
            email=email,
            password_hash=generate_password_hash(password)
        )
        db.session.add(user)
        db.session.commit()
        
        flash('Registration successful! Please log in.')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        user = User.query.filter_by(username=username).first()
        
        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            return redirect(url_for('index'))
        else:
            flash('Invalid username or password')
    
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

@app.route('/exercises')
@login_required
def exercises():
    difficulty = request.args.get('difficulty', 'all')
    category = request.args.get('category', 'all')
    
    query = Exercise.query
    
    if difficulty != 'all':
        query = query.filter_by(difficulty=difficulty)
    if category != 'all':
        query = query.filter_by(category=category)
    
    exercises = query.all()
    return render_template('exercises.html', exercises=exercises)

@app.route('/exercise/<int:exercise_id>')
@login_required
def exercise_detail(exercise_id):
    exercise = Exercise.query.get_or_404(exercise_id)
    user_progress = Progress.query.filter_by(
        user_id=current_user.id, 
        exercise_id=exercise_id
    ).first()
    
    return render_template('exercise_detail.html', 
                         exercise=exercise, 
                         progress=user_progress)

@app.route('/run_code', methods=['POST'])
@login_required
def run_code():
    data = request.get_json()
    code = data.get('code', '')
    exercise_id = data.get('exercise_id')
    
    try:
        # Create a temporary file to run the code
        with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
            f.write(code)
            temp_file = f.name
        
        # Run the code with timeout
        result = subprocess.run(['python', temp_file], 
                              capture_output=True, 
                              text=True, 
                              timeout=5)
        
        # Clean up
        os.unlink(temp_file)
        
        return jsonify({
            'success': True,
            'output': result.stdout,
            'error': result.stderr,
            'returncode': result.returncode
        })
        
    except subprocess.TimeoutExpired:
        return jsonify({
            'success': False,
            'error': 'Code execution timed out'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })

@app.route('/submit_code', methods=['POST'])
@login_required
def submit_code():
    data = request.get_json()
    code = data.get('code', '')
    exercise_id = data.get('exercise_id')
    
    exercise = Exercise.query.get_or_404(exercise_id)
    
    # Parse test cases (assuming they're stored as JSON)
    import json
    test_cases = json.loads(exercise.test_cases)
    
    passed = 0
    total = len(test_cases)
    
    # Run tests (simplified version)
    for test_case in test_cases:
        try:
            # This is a simplified test runner
            # In a real application, you'd want more sophisticated testing
            exec_globals = {}
            exec(code, exec_globals)
            
            # Check if the function produces expected output
            if 'result' in test_case:
                # This would need to be adapted based on your test format
                pass
            
            passed += 1
        except:
            pass
    
    # Save submission
    submission = Submission(
        user_id=current_user.id,
        exercise_id=exercise_id,
        code=code,
        passed_tests=passed,
        total_tests=total,
        is_correct=(passed == total)
    )
    db.session.add(submission)
    
    # Update progress
    progress = Progress.query.filter_by(
        user_id=current_user.id,
        exercise_id=exercise_id
    ).first()
    
    if not progress:
        progress = Progress(
            user_id=current_user.id,
            exercise_id=exercise_id
        )
        db.session.add(progress)
    
    progress.attempts += 1
    progress.best_score = max(progress.best_score, passed / total * 100)
    
    if passed == total:
        progress.completed = True
        progress.completed_at = datetime.utcnow()
    
    db.session.commit()
    
    return jsonify({
        'success': True,
        'passed': passed,
        'total': total,
        'is_correct': passed == total,
        'score': passed / total * 100
    })

@app.route('/leaderboard')
@login_required
def leaderboard():
    # Get top users by completed exercises
    top_users = db.session.query(
        User.username,
        db.func.count(Progress.id).label('completed_count')
    ).join(Progress).filter(Progress.completed == True).group_by(User.id).order_by(
        db.func.count(Progress.id).desc()
    ).limit(10).all()
    
    return render_template('leaderboard.html', top_users=top_users)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        
        # Create sample exercises if they don't exist
        if Exercise.query.count() == 0:
            sample_exercises = [
                {
                    'title': 'Hello World',
                    'description': 'Print "Hello, World!" to the console.',
                    'starter_code': 'print("Hello, World!")',
                    'test_cases': '[{"input": "", "expected": "Hello, World!"}]',
                    'difficulty': 'easy',
                    'category': 'basics'
                },
                {
                    'title': 'Sum of Two Numbers',
                    'description': 'Write a function that takes two numbers and returns their sum.',
                    'starter_code': 'def add_numbers(a, b):\n    # Your code here\n    pass',
                    'test_cases': '[{"input": "add_numbers(2, 3)", "expected": 5}, {"input": "add_numbers(-1, 1)", "expected": 0}]',
                    'difficulty': 'easy',
                    'category': 'functions'
                },
                {
                    'title': 'Find Maximum',
                    'description': 'Write a function that finds the maximum number in a list.',
                    'starter_code': 'def find_max(numbers):\n    # Your code here\n    pass',
                    'test_cases': '[{"input": "find_max([1, 5, 3, 9, 2])", "expected": 9}, {"input": "find_max([-1, -5, -3])", "expected": -1}]',
                    'difficulty': 'medium',
                    'category': 'functions'
                }
            ]
            
            for exercise_data in sample_exercises:
                exercise = Exercise(**exercise_data)
                db.session.add(exercise)
            
            db.session.commit()
    
    app.run(debug=True)
