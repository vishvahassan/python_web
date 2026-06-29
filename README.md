# Python Practice Platform

A comprehensive web application designed for college students to practice Python programming with interactive coding exercises, progress tracking, and gamification features.

## Features

### 🎯 Core Features
- **Interactive Code Editor**: Syntax-highlighted Python editor with CodeMirror
- **Exercise Database**: Curated Python exercises with varying difficulty levels
- **Real-time Code Execution**: Run Python code directly in the browser
- **Progress Tracking**: Monitor completion rates and learning progress
- **User Authentication**: Secure login and registration system
- **Leaderboard**: Compete with fellow students

### 🎮 Gamification
- **Achievement System**: Unlock badges for completing exercises
- **Points System**: Earn points for each completed exercise
- **Progress Visualization**: Track your learning journey
- **Competitive Rankings**: See how you rank among peers

### 📚 Educational Content
- **Multiple Difficulty Levels**: Easy, Medium, Hard exercises
- **Categorized Topics**: Basics, Functions, Data Structures, Algorithms
- **Hints and Solutions**: Get help when you're stuck
- **Starter Code**: Begin with provided templates

## Technology Stack

- **Backend**: Flask (Python web framework)
- **Database**: SQLite with SQLAlchemy ORM
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Code Editor**: CodeMirror with Python syntax highlighting
- **Authentication**: Flask-Login for session management

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Setup Instructions

1. **Clone or download the project**
   ```bash
   cd "python website"
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Access the application**
   - Open your web browser
   - Navigate to `http://localhost:5000`
   - Register a new account or use existing credentials

## Usage

### Getting Started
1. **Register**: Create a new account with username, email, and password
2. **Login**: Access your personalized dashboard
3. **Browse Exercises**: Filter by difficulty and category
4. **Start Coding**: Click on an exercise to begin
5. **Run Code**: Test your solutions in real-time
6. **Submit**: Submit your code for evaluation
7. **Track Progress**: Monitor your completion rate and achievements

### Exercise Workflow
1. Read the problem description carefully
2. Use the provided starter code as a template
3. Write your solution in the code editor
4. Click "Run Code" to test your solution
5. Click "Submit" to evaluate against test cases
6. View results and improve your solution if needed

### Features Overview
- **Dashboard**: View your progress and recent activity
- **Exercise List**: Browse and filter available exercises
- **Code Editor**: Write Python code with syntax highlighting
- **Output Panel**: See execution results and error messages
- **Leaderboard**: Compare your progress with other students
- **Achievements**: Unlock badges for milestones

## Project Structure

```
python website/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── templates/            # HTML templates
│   ├── base.html         # Base template
│   ├── index.html        # Home page
│   ├── login.html        # Login page
│   ├── register.html     # Registration page
│   ├── dashboard.html    # User dashboard
│   ├── exercises.html    # Exercise list
│   ├── exercise_detail.html # Individual exercise
│   └── leaderboard.html  # Leaderboard
├── static/               # Static assets
│   ├── css/
│   │   └── style.css     # Custom styles
│   └── js/
│       └── main.js       # JavaScript functionality
└── python_practice.db    # SQLite database (created automatically)
```

## Database Schema

### Users Table
- `id`: Primary key
- `username`: Unique username
- `email`: User email address
- `password_hash`: Hashed password
- `created_at`: Account creation timestamp
- `is_student`: Boolean flag for user type

### Exercises Table
- `id`: Primary key
- `title`: Exercise title
- `description`: Problem description
- `starter_code`: Initial code template
- `test_cases`: JSON string of test cases
- `difficulty`: Easy/Medium/Hard
- `category`: Exercise category
- `hint`: Optional hint text
- `solution`: Optional solution code

### Submissions Table
- `id`: Primary key
- `user_id`: Foreign key to users
- `exercise_id`: Foreign key to exercises
- `code`: Submitted code
- `passed_tests`: Number of tests passed
- `total_tests`: Total number of tests
- `is_correct`: Boolean success flag
- `submitted_at`: Submission timestamp

### Progress Table
- `id`: Primary key
- `user_id`: Foreign key to users
- `exercise_id`: Foreign key to exercises
- `completed`: Boolean completion flag
- `completed_at`: Completion timestamp
- `attempts`: Number of attempts
- `best_score`: Best score achieved

## Customization

### Adding New Exercises
1. Access the Flask shell or database directly
2. Create new Exercise objects with required fields
3. Save to database using SQLAlchemy

### Modifying UI
- Edit templates in the `templates/` directory
- Modify styles in `static/css/style.css`
- Add JavaScript functionality in `static/js/main.js`

### Database Management
- The SQLite database is created automatically
- Use Flask shell for database operations
- Backup database file for data preservation

## Security Considerations

- Passwords are hashed using Werkzeug
- User sessions are managed securely with Flask-Login
- SQL injection protection through SQLAlchemy ORM
- CSRF protection available through Flask-WTF

## Future Enhancements

### Planned Features
- **Advanced Code Editor**: More IDE-like features
- **Multi-language Support**: Support for other programming languages
- **Video Tutorials**: Integrated learning videos
- **Discussion Forum**: Student collaboration features
- **Mobile App**: Native mobile application
- **API Integration**: RESTful API for external tools

### Technical Improvements
- **Database Migration**: Upgrade to PostgreSQL
- **Caching**: Implement Redis for better performance
- **Docker**: Containerization for easy deployment
- **Testing**: Comprehensive test suite
- **CI/CD**: Automated deployment pipeline

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

For questions, issues, or contributions, please contact the development team or create an issue in the project repository.

---

**Happy Coding!** 🐍✨
