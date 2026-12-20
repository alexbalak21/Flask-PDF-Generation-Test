import os
from flask import Flask, Response, render_template, request, send_file
import weasyprint

app = Flask(__name__)

# Define the output folder relative to your app's root directory
PDF_FOLDER = os.path.join(app.root_path, "pdfs")
os.makedirs(PDF_FOLDER, exist_ok=True)  # Creates the /pdfs folder if it doesn't exist

@app.route("/")
def index():
    return """
    <h2>WeasyPrint Complex PDF Generator</h2>
    <ul>
        <li><a href="/preview" target="_blank">Preview Raw HTML in Browser</a></li>
        <li><a href="/generate-pdf" target="_blank">Generate &amp; View Multi-Page PDF</a></li>
        <li><a href="/download-pdf">Download PDF File</a></li>
    </ul>
    """

@app.route("/preview")
def preview_html():
    return render_template("pages.html")

@app.route("/generate-pdf")
def generate_pdf():
    html_str = render_template("pages.html")
    pdf_bytes = weasyprint.HTML(string=html_str, base_url=request.host_url).write_pdf()
    
    return Response(
        pdf_bytes,
        mimetype="application/pdf",
        headers={"Content-Disposition": "inline; filename=complex_report.pdf"}
    )

@app.route("/download-pdf")
def download_pdf():
    html_str = render_template("pages.html")
    filename = "complex_report.pdf"
    file_path = os.path.join(PDF_FOLDER, filename)
    
    # Passing a file path to write_pdf() saves it directly to disk
    weasyprint.HTML(string=html_str, base_url=request.host_url).write_pdf(file_path)
    
    # Serve the newly saved file as a downloadable attachment
    return send_file(
        file_path,
        mimetype="application/pdf",
        as_attachment=True,
        download_name=filename
    )

if __name__ == "__main__":
    app.run(debug=True)
