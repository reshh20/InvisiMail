from detector.obfuscation_detector import analyze_html_file
from report.report_generator import generate_report

# Load and analyze the HTML file
file_path = "data/phishing/sample1.html"
results = analyze_html_file(file_path)

# Print results to the screen
print("Suspicious Elements Found:\n")
for item in results:
    print(item)

# Save results to report.json
generate_report(results)
