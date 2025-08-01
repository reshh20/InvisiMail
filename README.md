📧 InvisiMail – Hidden Email Threat Detector
InvisiMail is a beginner-friendly tool that scans HTML email files to detect hidden or suspicious content, such as invisible text, tracking pixels, and deceptive links. 
It helps users identify potential phishing threats buried deep in email code.

🚀 Features
- Detects:
  - Hidden text using `display:none`, `visibility:hidden`, `font-size:0`, etc.
  - Tracking pixels (`<img>` with 1x1 size)
  - Invisible or suspicious email content
- Simple drag-and-drop web interface using Streamlit
- Generates JSON report for every scanned file
- Designed for beginners learning cybersecurity and Python

🔧 Tech Stack
- Python – Core programming language  
- BeautifulSoup + lxml – For HTML parsing  
- Streamlit – To create a simple web UI  
- JSON – For saving scan reports

📂 Folder Structure
html_email_obfuscation_detector/
│
├── main.py # Runs detection and report creation
├── detector/
│ └── obfuscation_detector.py # HTML scanner logic
├── report/
│ └── report_generator.py # JSON report creator
├── ui/
│ └── streamlit_app.py # Streamlit-based drag-and-drop UI
├── data/
│ └── phishing/ # Sample test email files
├── report.json # Output report (generated)

▶️ How to Run
1.Install dependencies  
pip install -r requirements.txt
2.Run the app
streamlit run ui/streamlit_app.py
3.Upload HTML file → Get instant results + report saved as report.json

📥 Sample Test Files
You can test the app using preloaded files in the data/phishing/ folder:
-sample1.html – Contains hidden text
-tracking_pixel.html – Contains tracking image
-hidden_text.html` – Another example with invisible div/text
-normal_email.html – Safe email with no hidden content

💡 Future Features (Advanced Ideas)
-Highlight suspicious elements in the email view
-Multi-file upload and batch reporting
-Generate PDF report
-Clean version of the HTML email
-Detect mismatched links and phishing keywords
