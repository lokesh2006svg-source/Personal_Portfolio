import os
import re

# 1. Delete resume.html
if os.path.exists("resume.html"):
    os.remove("resume.html")
    print("Deleted resume.html")

# 2. Remove Resume section from index.html
if os.path.exists("index.html"):
    with open("index.html", "r", encoding="utf-8") as f:
        html = f.read()
    
    # Regex to match the resume section block exactly
    pattern_section = r'<section id="resume" class="resume section">.*?</section><!-- /Resume Section -->\s*'
    new_html = re.sub(pattern_section, '', html, flags=re.DOTALL)
    
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(new_html)
    print("Removed Resume section from index.html")

# 3. Remove Resume from all navigation menus across all HTML files
html_files = [f for f in os.listdir('.') if f.endswith('.html')]
nav_li_pattern = r'^\s*<li><a href="[^"]*resume[^>]*>.*?Resume</a></li>\n?'

for file in html_files:
    with open(file, "r", encoding="utf-8") as f:
        content = f.read()
    
    new_content = re.sub(nav_li_pattern, '', content, flags=re.MULTILINE | re.DOTALL)
    
    # Also remove from home page CTA buttons if present
    cta_pattern = r'<a href="resume\.html"[^>]*>View Resume</a>\s*'
    new_content = re.sub(cta_pattern, '', new_content, flags=re.DOTALL)
    
    if new_content != content:
        with open(file, "w", encoding="utf-8") as f:
            f.write(new_content)
        print(f"Updated nav and CTAs in {file}")

print("Cleanup script complete.")
