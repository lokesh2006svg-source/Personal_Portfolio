import os
import re

# We will read the sections directly from the generated files to ensure we get the exact updated content.

files = [
    "index.html",         # Hero
    "about.html",         # About
    "resume.html",        # Resume
    "skills.html",        # Skills
    "projects.html",      # Projects (Portfolio)
    "experience.html",    # Experience
    "certifications.html",# Certifications
    "contact.html"        # Contact
]

def get_section_html(filepath):
    if not os.path.exists(filepath):
        return ""
    with open(filepath, "r", encoding="utf-8") as f:
        html = f.read()
    
    # We grab everything between <main class="..."> and </main>
    # Note: index.html has multiple sections in backup, but our current index.html only has Hero.
    match = re.search(r'<main[^>]*>(.*?)</main>', html, re.DOTALL)
    if match:
        content = match.group(1).strip()
        # For index.html (Hero), we want to KEEP the CTA buttons the user requested.
        return content
    return ""

sections_content = []
for file in files:
    sections_content.append(get_section_html(file))

combined_main_content = "\n\n".join(sections_content)

# We need to recreate index.html using index_backup.html as a base (for header/footer) 
# OR just read the current index.html, replace its <main> and <nav> block.
with open("index.html", "r", encoding="utf-8") as f:
    index_html = f.read()

# Build the hash navigation for the dashboard
nav_html = '''<nav id="navmenu" class="navmenu">
      <ul>
        <li><a href="#hero" class="active"><i class="bi bi-house navicon"></i> Home</a></li>
        <li><a href="#about"><i class="bi bi-person navicon"></i> About</a></li>
        <li><a href="#resume"><i class="bi bi-file-earmark-text navicon"></i> Resume</a></li>
        <li><a href="#skills"><i class="bi bi-gear navicon"></i> Skills</a></li>
        <li><a href="#portfolio"><i class="bi bi-images navicon"></i> Projects</a></li>
        <li><a href="#experience"><i class="bi bi-briefcase navicon"></i> Experience</a></li>
        <li><a href="#certifications"><i class="bi bi-award navicon"></i> Certifications</a></li>
        <li><a href="#contact"><i class="bi bi-envelope navicon"></i> Contact</a></li>
      </ul>
    </nav>'''

# Replace nav
nav_pattern = re.compile(r'<nav id="navmenu".*?</nav>', re.DOTALL)
new_index = nav_pattern.sub(nav_html, index_html)

# Replace main
main_pattern = re.compile(r'<main class="main[^"]*">.*?</main>', re.DOTALL)
main_replacement = f'<main class="main">\n{combined_main_content}\n</main>'
new_index = main_pattern.sub(main_replacement, new_index)

# Add index-page class back to body so hero displays properly
body_pattern = re.compile(r'<body[^>]*>')
new_index = body_pattern.sub('<body class="index-page">', new_index)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(new_index)

print("Dashboard assembled successfully.")
