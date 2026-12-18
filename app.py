from flask import Flask, Response

app = Flask(__name__)

@app.route("/")
def hello_world():
    return """
    <h1>Flask runs on the Server</h1>
    <p><a href="/test-pdf">Click here to test WeasyPrint PDF generation</a></p>
    """

@app.route("/test-pdf")
def test_pdf():
    try:
        import weasyprint
        
        # Render a simple HTML string to PDF bytes in memory
        html_content = "<h1>Success!</h1><p>WeasyPrint is installed and working properly.</p>"
        pdf_bytes = weasyprint.HTML(string=html_content).write_pdf()
        
        return Response(
            pdf_bytes,
            mimetype="application/pdf",
            headers={"Content-Disposition": "inline; filename=test.pdf"}
        )
    except ImportError:
        return "<h2>Error: WeasyPrint is NOT installed.</h2><p>Run <code>pip install weasyprint</code>.</p>", 500
    except Exception as e:
        # Catches missing OS-level dependencies (like Pango, Cairo, or GObject)
        return f"<h2>Error: WeasyPrint is installed, but failed to run:</h2><pre>{e}</pre>", 500

if __name__ == "__main__":
    app.run(debug=True)
