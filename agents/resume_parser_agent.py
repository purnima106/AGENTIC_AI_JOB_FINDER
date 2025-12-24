#this si the first agent
#this is where the agentic thinking actually starts

from services.pdf_service import extract_text_from_pdf

class ResumeParserAgent:
    def __init__(self):
        pass

    def parse(self, file):
        text = extract_text_from_pdf(file)
        
        return {
            "raw_text": text[:2000],
            "status": "parsed successfully"
            }

            
