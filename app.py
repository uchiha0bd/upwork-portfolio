from flask import Flask, request, jsonify, render_template
import os

# Determine the base directory of the application (where app.py is located)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Initialize Flask app
# Explicitly tell Flask where to find the 'templates' and 'static' folders
app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, 'templates'), # Look for HTML templates here
    static_folder=os.path.join(BASE_DIR, 'static')     # Look for static files (CSS, JS, img) here
)

# Route for the home page (index.html)
@app.route('/')
def index():
    return render_template('index.html')

# Routes for other HTML pages (if you want Flask to serve them directly)
@app.route('/portfolio-details.html')
def portfolio_details():
    return render_template('portfolio-details.html')

@app.route('/starter-page.html')
def starter_page():
    return render_template('starter-page.html')

# Run the Flask application
if __name__ == '__main__':
    # Flask's template_folder and static_folder setup (above) handles paths relative to BASE_DIR.
    # No need for os.chdir(script_dir) here anymore, it was causing confusion.
    app.run(debug=True) # debug=True is good for development, shows errors