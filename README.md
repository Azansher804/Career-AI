# CareerAI - Career Guidance System for Students in Pakistan

## Project Purpose
CareerAI is a beginner-friendly career guidance system that helps students in Pakistan choose between Computer Science, Medical, or exploring both pathways. The system guides students through an assessment and recommends careers and universities.

## Project Structure
```
CareerAI/
├── app.py              # Main Streamlit application
├── database.py         # SQLite database module
├── career_logic.py     # Career recommendation logic
├── university_data.py  # Sample Pakistani university data
├── requirements.txt    # Project dependencies
├── .gitignore          # Files to exclude from version control
└── assets/
    └── style.css       # CSS styles (optional, for future UI)
```

## File Details

### app.py
**Purpose**: Main Streamlit application entry point  
**Concepts**: Import modules, function calls, Streamlit basics, page configuration  
**How it works**: 
- Initializes the SQLite database on startup
- Sets up Streamlit page configuration (title, icon, layout)
- Displays a welcome page with instructions
- Provides feedback on database initialization

### database.py
**Purpose**: SQLite database module for user management and assessment results  
**Concepts**: SQLite3, secure password hashing with hashlib, database operations  
**Functions**:
- `init_db()`: Create tables for users and assessment results
- `hash_password(password)`: Hash password using SHA-256 with salt
- `register_user(username, password, email)`: Register new user (hashes password)
- `authenticate_user(username, password)`: Verify user login
- `save_result(user_id, career_interest, scores)`: Save assessment results
- `get_user_results(user_id)`: Retrieve previous assessment results

### career_logic.py
**Purpose**: Analyze assessment answers and return career recommendations  
**Concepts**: Modular functions, dictionaries, conditional logic  
**Functions**:
- `analyze_answers(answers)`: Analyze user's assessment answers
- `get_career_recommendations(analysis)`: Get career recommendations based on analysis
- `generate_feedback(analysis)`: Generate personalized feedback message

### university_data.py
**Purpose**: Sample dataset of Pakistani universities, their cities and programs  
**Concepts**: Lists of dictionaries, constants, data markers  
**Data Includes**:
- 8 major Pakistani universities (University of Punjab, Karachi University, etc.)
- University cities (Lahore, Karachi, Islamabad, Kohat)
- Programs offered (Computer Science, Medicine, Engineering, etc.)
- **IMPORTANT**: Data requires verification - see VERIFICATION_NOTES

### requirements.txt
**Purpose**: Project dependencies list  
**Concepts**: Package management, pip install  
**Dependencies**:
- streamlit >= 1.28.0 (core dependency)
- sqlite3, hashlib, os are built-in Python modules (no install needed)

### .gitignore
**Purpose**: Exclude unnecessary files from version control  
**Concepts**: Git configuration, excluding caches and databases  
**Excludes**:
- Local database files (careerai.db)
- Python cache (__pycache__, .pyc)
- Streamlit secrets and config
- Environment variables (.env)
- IDE-specific files (.vscode, *.code-workspace)

### assets/style.css
**Purpose**: CSS styles for the Streamlit application  
**Concepts**: CSS basics, future UI styling  
**Note**: Currently empty, for future UI development

## Installation Instructions (Windows)

1. **Install Python**: Download and install Python 3.9+ from https://python.org
   - Check "Add Python to PATH" during installation

2. **Clone or download this project**: Save the CareerAI folder to your computer

3. **Open terminal/command prompt**: Navigate to the project folder
   ```
   cd D:\AI Projects\CareerAI
   ```

4. **Install dependencies**:
   ```
   pip install -r requirements.txt
   ```
   Then run $env:GROQ_API_KEY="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" in the terminal to get api key

5. **Run the application**:
   ```
   streamlit run app.py
   ```

6. **Access the app**: Open your web browser and go to http://localhost:8501

## How to Use

1. **Register**: Create an account with username and password
2. **Login**: Use your credentials to access the system
3. **Take Assessment**: Answer questions about your interests and preferences
4. **Get Recommendations**: Receive career and university suggestions
5. **View Results**: Check your previous assessment history

## Python Concepts Used
- **SQLite**: Lightweight database, built into Python
- **Hashing**: Secure password storage with SHA-256
- **Streamlit**: Rapid web app development
- **Dictionary**: Data structure for storing results
- **Lists**: Collections of universities, careers, programs
- **Functions**: Modular, reusable code blocks
- **Conditional Logic**: Decision-making based on user answers

## Notes for Future Development
- Another AI agent can expand the UI using Streamlit components
- Career logic can be enhanced with weighted scoring algorithms
- University data can be expanded with more institutions and programs
- Additional features: result visualization, comparison tools, etc.