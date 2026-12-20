import os
from flask import Flask, Response, render_template, request, send_file, url_for
import weasyprint

app = Flask(__name__)

PDF_FOLDER = os.path.join(app.root_path, "pdfs")
os.makedirs(PDF_FOLDER, exist_ok=True)

@app.route("/")
def index():
    # url_for() automatically resolves to /flask/preview, /flask/generate-pdf, etc.
    return f"""
    <h2>WeasyPrint Complex PDF Generator</h2>
    <ul>
        <li><a href="{url_for('preview_html')}" target="_blank">Preview Raw HTML in Browser</a></li>
        <li><a href="{url_for('generate_pdf')}" target="_blank">Generate &amp; View Multi-Page PDF</a></li>
        <li><a href="{url_for('download_pdf')}">Download PDF File</a></li>
    </ul>
    """

@app.route("/debug")
def debug():
    return "<br>".join(str(r) for r in app.url_map.iter_rules())


@app.route("/preview")
def preview_html():
    return render_template("pages.html")

@app.route("/generate-pdf")
def generate_pdf():
    html_str = render_template("pages.html")
    pdf_bytes = weasyprint.HTML(string=html_str, base_url=request.url_root).write_pdf()
    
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
    
    weasyprint.HTML(string=html_str, base_url=request.url_root).write_pdf(file_path)
    
    return send_file(
        file_path,
        mimetype="application/pdf",
        as_attachment=True,
        download_name=filename
    )

if __name__ == "__main__":
    app.run(debug=True)
