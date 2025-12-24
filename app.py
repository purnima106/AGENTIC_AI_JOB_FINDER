# App entry point (Flask / FastAPI)
from flask import Flask, request, jsonify

from controllers.resume_controller import resume_bp

app = Flask(__name__)
app.register_blueprint(resume_bp)

@app.route('/')
def index():
    return jsonify({"message": "Welcome to the Resume Parser API"}), 200

if __name__ == '__main__':
    app.run(debug=True)

