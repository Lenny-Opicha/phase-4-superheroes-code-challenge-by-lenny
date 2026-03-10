# Pizza API Challenge

Overview
This is a Flask-based REST API for managing restaurants, pizzas, and restaurant-specific pizza prices. 
It uses SQLite, SQLAlchemy, and Flask-Migrate for database management.

 Setup Instructions

1. Create and activate a virtual environment:
   ```bash
  source venv/bin/activate
  
2. Install dependancies
pip install -r requirements.txt

3. Initialize the database
export FLASK_APP=app.py   # Linux/macOS
set FLASK_APP=app.py      # Windows
flask db upgrade

4.Seed the database
python seed.py

5. Run the server
python app.py

