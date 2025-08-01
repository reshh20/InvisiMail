from bs4 import BeautifulSoup

def analyze_html_file(file_path):
    # Open the HTML file
    with open(file_path, 'r', encoding='utf-8') as file:
        soup = BeautifulSoup(file, 'lxml')

    suspicious_elements = []

    # Go through each tag in the HTML
    for tag in soup.find_all(True):
        style = tag.get('style', '')
        tag_str = str(tag)

        # Check if the element is hidden using CSS
        if "display:none" in style or "visibility:hidden" in style:
            suspicious_elements.append({
                "element": tag_str,
                "reason": "CSS hiding (display/visibility)",
                "severity": "High"
            })

        # Check if font-size or opacity is used to hide
        elif "font-size:0" in style or "opacity:0" in style:
            suspicious_elements.append({
                "element": tag_str,
                "reason": "Invisible via font/opacity",
                "severity": "Medium"
            })

        # Check for tracking pixels (1x1 image)
        elif tag.name == "img" and ("1" in tag.get('width', '') or "1" in tag.get('height', '')):
            suspicious_elements.append({
                "element": tag_str,
                "reason": "Possible tracking pixel",
                "severity": "Medium"
            })

    return suspicious_elements
