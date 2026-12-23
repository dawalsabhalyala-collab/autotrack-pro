# AutoTrack Pro — Automated Data & Registration Tracker

**Live User Registration Page:** [https://autotrack-pro.onrender.com](https://autotrack-pro.onrender.com)  
**Live Admin Console:** [https://onrender.com](https://onrender.com) *(Demo Login: `admin` / `admin123`)*

---

## Overview
**AutoTrack Pro** is a full-stack web application built to eliminate manual data-entry errors during college tech events, hackathons, and startup programs. It automatically prevents duplicate registrations, generates unique serial IDs (`REG-2026-XXX`), issues downloadable VIP Digital Entry Passes (PNG), and provides a real-time Admin Console with 1-click Excel/CSV export.

## Key Features
* **Zero Manual Errors:** Automatically blocks duplicate registrations using Email and Phone validation.
* **Instant VIP Digital Event Pass:** Generates a unique Registration ID with an instant downloadable **PNG Entry Pass** using HTML5 Canvas.
* **Admin Console & Live Analytics:** Secure admin login featuring live KPI cards (Total Registrations, Checked-In, Pending Arrival, Startup Founders), category filters, and real-time search.
* **1-Click Spreadsheet Export:** Downloads clean, structured participant records directly in `.csv` (Excel-ready) format.

## Tech Stack
* **Backend:** Python, Flask, Gunicorn
* **Database:** SQLite
* **Frontend:** HTML5, Modern CSS3, Vanilla JavaScript, HTML5 Canvas
* **Deployment:** GitHub & Render Cloud

## How to Run Locally
1. Clone the repository:
   ```bash
   git clone https://github.com
   cd autotrack-pro
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   python app.py
   ```
4. Open `http://127.0.0.1:5000` in your browser.

## Developer
**Dawalsab A Halyala**  
B.Sc. in Computer Science — Hubballi, Karnataka  
* **LinkedIn:** [https://linkedin.com](www.linkedin.com/in/dawalsab-halyala-cs)
* **GitHub:** [https://github.com](https://github.com/dawalsabhalyala-collab)
