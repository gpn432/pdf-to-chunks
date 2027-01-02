from flask import render_template, request
from function.chunk_function import process_document


# Home route
def index():
    return render_template("home.html")


# Upload route
def upload():

    uploaded_file = request.files["file"]

    # Send file to chunk_function.py
    original_text, results = process_document(uploaded_file)

    # Return results to home.html
    return render_template(
        "home.html",
        original_text=original_text,
        results=results
    )