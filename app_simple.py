from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from datetime import datetime
import os
import subprocess
import tempfile
import json

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'

# Simple in-memory storage (for demo purposes)
users = {}
exercises = [
    {
        'id': 1,
        'title': 'Hello World',
        'description': 'Print "Hello, World!" to the console. This is your first Python program!',
        'starter_code': 'print("Hello, World!")',
        'test_cases': [{"input": "", "expected": "Hello, World!"}],
        'difficulty': 'easy',
        'category': 'basics',
        'hint': 'Use the print() function to output text to the console.',
        'solution': 'print("Hello, World!")'
    },
    {
        'id': 2,
        'title': 'Sum of Two Numbers',
        'description': 'Write a function called add_numbers that takes two parameters (a and b) and returns their sum.',
        'starter_code': 'def add_numbers(a, b):\n    # Your code here\n    pass\n\n# Test your function\nprint(add_numbers(5, 3))',
        'test_cases': [
            {"input": "add_numbers(2, 3)", "expected": 5}, 
            {"input": "add_numbers(-1, 1)", "expected": 0}, 
            {"input": "add_numbers(10, 20)", "expected": 30}
        ],
        'difficulty': 'easy',
        'category': 'functions',
        'hint': 'Use the + operator to add two numbers together.',
        'solution': 'def add_numbers(a, b):\n    return a + b'
    },
    {
        'id': 3,
        'title': 'Find Maximum',
        'description': 'Write a function called find_max that takes a list of numbers and returns the largest number in the list.',
        'starter_code': 'def find_max(numbers):\n    # Your code here\n    pass\n\n# Test your function\nprint(find_max([1, 5, 3, 9, 2]))',
        'test_cases': [
            {"input": "find_max([1, 5, 3, 9, 2])", "expected": 9}, 
            {"input": "find_max([-1, -5, -3])", "expected": -1}, 
            {"input": "find_max([42])", "expected": 42}
        ],
        'difficulty': 'medium',
        'category': 'functions',
        'hint': 'You can iterate through the list and keep track of the largest number found so far.',
        'solution': 'def find_max(numbers):\n    if not numbers:\n        return None\n    max_num = numbers[0]\n    for num in numbers:\n        if num > max_num:\n            max_num = num\n    return max_num'
    }
]

current_user = None
user_progress = {}

# Routes
@app.route('/')
def index():
    if current_user:
        completed = len([p for p in user_progress.get(current_user['username'], {}).values() if p.get('completed', False)])
        total = len(exercises)
        return render_template('dashboard.html', 
                             completed=completed, 
                             total=total)
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        
        if username in users:
            flash('Username already exists')
            return render_template('register.html')
        
        users[username] = {
            'username': username,
            'email': email,
            'password': password,  # In real app, hash this
            'created_at': datetime.now()
        }
        
        flash('Registration successful! Please log in.')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    global current_user
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        if username in users and users[username]['password'] == password:
            current_user = users[username]
            return redirect(url_for('index'))
        else:
            flash('Invalid username or password')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    global current_user
    current_user = None
    return redirect(url_for('index'))

@app.route('/exercises')
def exercises_list():
    if not current_user:
        return redirect(url_for('login'))
    
    difficulty = request.args.get('difficulty', 'all')
    category = request.args.get('category', 'all')
    
    filtered_exercises = exercises
    if difficulty != 'all':
        filtered_exercises = [e for e in filtered_exercises if e['difficulty'] == difficulty]
    if category != 'all':
        filtered_exercises = [e for e in filtered_exercises if e['category'] == category]
    
    return render_template('exercises.html', exercises=filtered_exercises)

@app.route('/exercise/<int:exercise_id>')
def exercise_detail(exercise_id):
    if not current_user:
        return redirect(url_for('login'))
    
    exercise = next((e for e in exercises if e['id'] == exercise_id), None)
    if not exercise:
        flash('Exercise not found')
        return redirect(url_for('exercises_list'))
    
    progress = user_progress.get(current_user['username'], {}).get(exercise_id, {})
    return render_template('exercise_detail.html', exercise=exercise, progress=progress)

@app.route('/run_code', methods=['POST'])
def run_code():
    data = request.get_json()
    code = data.get('code', '')
    
    try:
        with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
            f.write(code)
            temp_file = f.name
        
        result = subprocess.run(['python3', temp_file], 
                              capture_output=True, 
                              text=True, 
                              timeout=5)
        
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
def submit_code():
    if not current_user:
        return jsonify({'success': False, 'error': 'Not logged in'})
    
    data = request.get_json()
    code = data.get('code', '')
    exercise_id = data.get('exercise_id')
    
    exercise = next((e for e in exercises if e['id'] == exercise_id), None)
    if not exercise:
        return jsonify({'success': False, 'error': 'Exercise not found'})
    
    # Simple test runner (in a real app, you'd have more sophisticated testing)
    passed = 0
    total = len(exercise['test_cases'])
    
    try:
        # Execute the code and check basic functionality
        exec_globals = {}
        exec(code, exec_globals)
        passed = total  # Simplified for demo
        
    except Exception as e:
        pass
    
    # Update progress
    if current_user['username'] not in user_progress:
        user_progress[current_user['username']] = {}
    
    if exercise_id not in user_progress[current_user['username']]:
        user_progress[current_user['username']][exercise_id] = {
            'attempts': 0,
            'best_score': 0,
            'completed': False
        }
    
    progress = user_progress[current_user['username']][exercise_id]
    progress['attempts'] += 1
    progress['best_score'] = max(progress['best_score'], passed / total * 100)
    
    if passed == total:
        progress['completed'] = True
        progress['completed_at'] = datetime.now()
    
    return jsonify({
        'success': True,
        'passed': passed,
        'total': total,
        'is_correct': passed == total,
        'score': passed / total * 100
    })

@app.route('/leaderboard')
def leaderboard():
    if not current_user:
        return redirect(url_for('login'))
    
    # Calculate scores for leaderboard
    leaderboard_data = []
    for username, progress_data in user_progress.items():
        completed_count = len([p for p in progress_data.values() if p.get('completed', False)])
        leaderboard_data.append({
            'username': username,
            'completed_count': completed_count
        })
    
    # Sort by completed exercises
    leaderboard_data.sort(key=lambda x: x['completed_count'], reverse=True)
    
    return render_template('leaderboard.html', top_users=leaderboard_data[:10])

# Template context processor to make current_user available in templates
@app.context_processor
def inject_user():
    return dict(current_user=current_user)

if __name__ == '__main__':
    print("🐍 Python Practice Platform")
    print("=" * 40)
    print("✅ Starting Flask application...")
    print("📍 Application will be available at: http://localhost:8000")
    print("⏹️  Press Ctrl+C to stop the server")
    print("=" * 40)
    
    app.run(debug=True, host='0.0.0.0', port=8000)
