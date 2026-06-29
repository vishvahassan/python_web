#!/usr/bin/env python3
"""
Python Practice Platform - Startup Script
Run this script to start the Flask application
"""

import os
import sys
from app import app, db

def create_tables():
    """Create database tables if they don't exist"""
    with app.app_context():
        db.create_all()
        print("✅ Database tables created/verified")

def add_sample_data():
    """Add sample exercises if none exist"""
    from app import Exercise
    from datetime import datetime
    
    with app.app_context():
        if Exercise.query.count() == 0:
            sample_exercises = [
                {
                    'title': 'Hello World',
                    'description': 'Print "Hello, World!" to the console. This is your first Python program!',
                    'starter_code': 'print("Hello, World!")',
                    'test_cases': '[{"input": "", "expected": "Hello, World!"}]',
                    'difficulty': 'easy',
                    'category': 'basics',
                    'hint': 'Use the print() function to output text to the console.',
                    'solution': 'print("Hello, World!")'
                },
                {
                    'title': 'Sum of Two Numbers',
                    'description': 'Write a function called add_numbers that takes two parameters (a and b) and returns their sum.',
                    'starter_code': 'def add_numbers(a, b):\n    # Your code here\n    pass\n\n# Test your function\nprint(add_numbers(5, 3))',
                    'test_cases': '[{"input": "add_numbers(2, 3)", "expected": 5}, {"input": "add_numbers(-1, 1)", "expected": 0}, {"input": "add_numbers(10, 20)", "expected": 30}]',
                    'difficulty': 'easy',
                    'category': 'functions',
                    'hint': 'Use the + operator to add two numbers together.',
                    'solution': 'def add_numbers(a, b):\n    return a + b'
                },
                {
                    'title': 'Find Maximum',
                    'description': 'Write a function called find_max that takes a list of numbers and returns the largest number in the list.',
                    'starter_code': 'def find_max(numbers):\n    # Your code here\n    pass\n\n# Test your function\nprint(find_max([1, 5, 3, 9, 2]))',
                    'test_cases': '[{"input": "find_max([1, 5, 3, 9, 2])", "expected": 9}, {"input": "find_max([-1, -5, -3])", "expected": -1}, {"input": "find_max([42])", "expected": 42}]',
                    'difficulty': 'medium',
                    'category': 'functions',
                    'hint': 'You can iterate through the list and keep track of the largest number found so far.',
                    'solution': 'def find_max(numbers):\n    if not numbers:\n        return None\n    max_num = numbers[0]\n    for num in numbers:\n        if num > max_num:\n            max_num = num\n    return max_num'
                },
                {
                    'title': 'Count Vowels',
                    'description': 'Write a function called count_vowels that takes a string and returns the number of vowels (a, e, i, o, u) in the string.',
                    'starter_code': 'def count_vowels(text):\n    # Your code here\n    pass\n\n# Test your function\nprint(count_vowels("Hello World"))',
                    'test_cases': '[{"input": "count_vowels(\'Hello World\')", "expected": 3}, {"input": "count_vowels(\'Python\')", "expected": 1}, {"input": "count_vowels(\'aeiou\')", "expected": 5}]',
                    'difficulty': 'medium',
                    'category': 'functions',
                    'hint': 'Convert the string to lowercase and check each character.',
                    'solution': 'def count_vowels(text):\n    vowels = "aeiou"\n    count = 0\n    for char in text.lower():\n        if char in vowels:\n            count += 1\n    return count'
                },
                {
                    'title': 'Reverse String',
                    'description': 'Write a function called reverse_string that takes a string and returns the string with its characters reversed.',
                    'starter_code': 'def reverse_string(text):\n    # Your code here\n    pass\n\n# Test your function\nprint(reverse_string("Python"))',
                    'test_cases': '[{"input": "reverse_string(\'Python\')", "expected": "nohtyP"}, {"input": "reverse_string(\'Hello\')", "expected": "olleH"}, {"input": "reverse_string(\'12345\')", "expected": "54321"}]',
                    'difficulty': 'easy',
                    'category': 'functions',
                    'hint': 'You can use string slicing with a step of -1.',
                    'solution': 'def reverse_string(text):\n    return text[::-1]'
                },
                {
                    'title': 'Fibonacci Sequence',
                    'description': 'Write a function called fibonacci that takes a number n and returns the nth number in the Fibonacci sequence.',
                    'starter_code': 'def fibonacci(n):\n    # Your code here\n    pass\n\n# Test your function\nprint(fibonacci(10))',
                    'test_cases': '[{"input": "fibonacci(0)", "expected": 0}, {"input": "fibonacci(1)", "expected": 1}, {"input": "fibonacci(10)", "expected": 55}]',
                    'difficulty': 'hard',
                    'category': 'algorithms',
                    'hint': 'Use recursion or iteration. The Fibonacci sequence starts with 0, 1, and each subsequent number is the sum of the previous two.',
                    'solution': 'def fibonacci(n):\n    if n <= 1:\n        return n\n    a, b = 0, 1\n    for _ in range(2, n + 1):\n        a, b = b, a + b\n    return b'
                }
            ]
            
            for exercise_data in sample_exercises:
                exercise = Exercise(**exercise_data)
                db.session.add(exercise)
            
            db.session.commit()
            print(f"✅ Added {len(sample_exercises)} sample exercises")

def main():
    """Main function to start the application"""
    print("🐍 Python Practice Platform")
    print("=" * 40)
    
    # Create database tables
    create_tables()
    
    # Add sample data
    add_sample_data()
    
    print("\n🚀 Starting Flask application...")
    print("📍 Application will be available at: http://localhost:5000")
    print("⏹️  Press Ctrl+C to stop the server")
    print("=" * 40)
    
    # Start the Flask development server
    try:
        app.run(
            host='0.0.0.0',
            port=5000,
            debug=True,
            use_reloader=True
        )
    except KeyboardInterrupt:
        print("\n👋 Server stopped. Goodbye!")
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
