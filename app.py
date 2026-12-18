from flask import Flask, Response, render_template, request
import weasyprint

app = Flask(__name__)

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
    # base_url ensures WeasyPrint can resolve relative paths for local CSS/images
    pdf_bytes = weasyprint.HTML(string=html_str, base_url=request.host_url).write_pdf()
    
    return Response(
        pdf_bytes,
        mimetype="application/pdf",
        headers={"Content-Disposition": "inline; filename=complex_report.pdf"}
    )

@app.route("/download-pdf")
def download_pdf():
    html_str = render_template("pages.html")
    pdf_bytes = weasyprint.HTML(string=html_str, base_url=request.host_url).write_pdf()
    
    return Response(
        pdf_bytes,
        mimetype="application/pdf",
        headers={"Content-Disposition": "attachment; filename=complex_report.pdf"}
    )

if __name__ == "__main__":
    app.run(debug=True)
