# Flask & WeasyPrint Multi-Page PDF Generator

A lightweight Flask web application that renders complex, multi-page HTML/CSS templates—featuring Flexbox, CSS Grid, running headers/footers, and auto-paginating tables—into downloadable PDF documents using **WeasyPrint**.

---

## Project Structure

```text
project_folder/
├── app.py
├── README.md
└── templates/
    └── pages.html
```

---

## Prerequisites

WeasyPrint requires Python 3.8+ along with system-level rendering libraries (Pango, Cairo, and GDK-PixBuf).

### System Dependencies

* **Ubuntu / Debian:**
  ```bash
  sudo apt-get update && sudo apt-get install -y python3-pip libpango-1.0-0 libharfbuzz0b libpangoft2-1.0-0
  ```
* **macOS (via Homebrew):**
  ```bash
  brew install pango
  ```
* **Windows:**
  Follow the official [WeasyPrint Windows installation guide](https://courtbouillon.org) to install the required GTK3 runtime libraries.

---

## Installation & Setup

1. **Clone or create the project directory** and navigate into it:
   ```bash
   cd project_folder
   ```

2. **Create and activate a virtual environment** (recommended):
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```

3. **Install Python dependencies:**
   ```bash
   pip install flask weasyprint
   ```

---

## Running the Application

1. Start the Flask development server:
   ```bash
   python app.py
   ```

2. Open your browser and visit `http://127.0.0`.

---

## Available Endpoints

| Route | Description |
| :--- | :--- |
| `/` | Home dashboard with navigation links to preview or export the report. |
| `/preview` | Renders the raw HTML template directly in the browser for fast CSS debugging. |
| `/generate-pdf` | Compiles the HTML into a PDF and opens it inline inside the browser's PDF viewer. |
| `/download-pdf` | Compiles the HTML and triggers an immediate file download (`complex_report.pdf`). |

---

## Key PDF & CSS Features Demonstrated

* **CSS `@page` Rules:** Configures A4 page sizing, custom margins, running top/bottom headers, and dynamic `Page X of Y` counters while suppressing them on the cover page via `@page :first`.
* **Modern Layouts:** Combines full-bleed **Flexbox** containers (cover page, KPI cards, two-column splits) with **CSS Grid** blocks.
* **Pagination Control:** Prevents awkward splits inside cards or rows using `break-inside: avoid` and forces clean section breaks with `page-break-before: always`.
* **Multi-Page Tables:** Uses `thead { display: table-header-group; }` to automatically repeat table column headers whenever a long table overflows onto a new page.
