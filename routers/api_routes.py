from flask import Blueprint, request, jsonify
import os
from extractors.pdf_extractor import extract_text_from_pdf
from extractors.classifier import classify_and_extract
import re
import json

api = Blueprint("api", __name__)

UPLOAD_DIR = "storage"

FILE_MAPPING = {
    "resumeFile": "resume.txt",
    "tenthMarksheet": "tenth_marksheet.txt",
    "twelfthMarksheet": "twelfth_marksheet.txt",
    "graduationMarksheet": "graduation_marksheet.txt",
}

@api.route("/apply-form", methods=["POST"])
def apply_form():
    try:
        payload = json.loads(request.form["payload"])

        print(payload)

        for field_name, output_filename in FILE_MAPPING.items():
            file=request.files.get(field_name)

            print(field_name, file)

            if file is None:
                continue

            temp_filepath=os.path.join(UPLOAD_DIR,file.filename)
            file.save(temp_filepath)

            text=classify_and_extract(temp_filepath)

            output_filepath = os.path.join(UPLOAD_DIR, output_filename)

            with open(output_filepath, "w", encoding="utf-8") as f:
                f.write(text)

            os.remove(temp_filepath)

        return jsonify(
            {
                "message": "files extracted",
                "payload": payload
            }
        ), 200

    except Exception as e:
        return jsonify({"error": str(e)})        

