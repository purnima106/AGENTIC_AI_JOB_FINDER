#this will be the first step as everything starts with resume

from flask import Blueprint, request, jsonify
from agents.resume_parser_agent import ResumeParserAgent


resume_bp = Blueprint('resume', __name__)

@resume_bp.route("/upload-resume", methods=["POST"])
def upload_resume():
    file = request.files.get("resume")


    if not file:
        return jsonify({"error": "No file uploaded"}), 400

    agent = ResumeParserAgent()
    parsed_resume = agent.parse(file)

    return jsonify(parsed_resume)


    