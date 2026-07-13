import os
import re

if not os.path.exists("index_backup.html"):
    with open("index.html", "r", encoding="utf-8") as f:
        content = f.read()
    with open("index_backup.html", "w", encoding="utf-8") as f:
        f.write(content)

with open("index_backup.html", "r", encoding="utf-8") as f:
    template = f.read()

# Extract sections
def extract_section(html, section_id):
    pattern = r'(<section id="' + section_id + r'".*?</section><!-- /' + section_id.capitalize() + r' Section -->)'
    match = re.search(pattern, html, re.DOTALL)
    if match:
        return match.group(1)
    
    # Fallback if comment is missing
    pattern = r'(<section id="' + section_id + r'".*?</section>)'
    match = re.search(pattern, html, re.DOTALL)
    return match.group(1) if match else ""

about_section = extract_section(template, "about")
skills_section = extract_section(template, "skills")
resume_section = extract_section(template, "resume")
contact_section = extract_section(template, "contact")
hero_section = extract_section(template, "hero")

# Add the requested Call-To-Action buttons to the hero section
home_hero = hero_section.replace('</p>', '</p>\n        <div class="mt-4" data-aos="fade-up" data-aos-delay="200">\n          <a href="resume.html" class="btn btn-outline-light me-3 px-4 py-2" style="border-radius: 5px;">View Resume</a>\n          <a href="projects.html" class="btn btn-outline-light me-3 px-4 py-2" style="border-radius: 5px;">View Projects</a>\n          <a href="contact.html" class="btn btn-primary px-4 py-2" style="background-color: var(--accent-color); border-color: var(--accent-color); font-weight: 600; border-radius: 5px;">Contact Me</a>\n        </div>')

projects_section = '''
    <section id="portfolio" class="portfolio section light-background page-fade-in">
      <div class="container section-title" data-aos="fade-up">
        <h2>Featured Projects</h2>
        <p>A collection of my recent work and technical projects.</p>
      </div>
      <div class="container">
        <p><em>(Project cards to be added here)</em></p>
      </div>
    </section>
'''

certifications_section = '''
    <section id="certifications" class="services section page-fade-in">
      <div class="container section-title" data-aos="fade-up">
        <h2>Certifications</h2>
        <p>Professional certifications and credentials.</p>
      </div>
      <div class="container">
        <p><em>(Certification cards to be added here)</em></p>
      </div>
    </section>
'''

if os.path.exists("experience.html"):
    with open("experience.html", "r", encoding="utf-8") as f:
        exp_html = f.read()
    experience_section = extract_section(exp_html, "resume")
elif os.path.exists("internship.html"):
    with open("internship.html", "r", encoding="utf-8") as f:
        exp_html = f.read()
    experience_section = extract_section(exp_html, "resume")
else:
    experience_section = ""

def generate_nav(active_page):
    pages = [
        ("index.html", "Home", "bi-house"),
        ("about.html", "About", "bi-person"),
        ("resume.html", "Resume", "bi-file-earmark-text"),
        ("skills.html", "Skills", "bi-gear"),
        ("projects.html", "Projects", "bi-images"),
        ("experience.html", "Experience", "bi-briefcase"),
        ("certifications.html", "Certifications", "bi-award"),
        ("contact.html", "Contact", "bi-envelope")
    ]
    
    nav = '<nav id="navmenu" class="navmenu">\n      <ul>\n'
    for url, title, icon in pages:
        active = ' class="active"' if url == active_page else ''
        nav += f'        <li><a href="{url}"{active}><i class="bi {icon} navicon"></i> {title}</a></li>\n'
    nav += '      </ul>\n    </nav>'
    return nav

pages_to_build = {
    "index.html": home_hero,
    "about.html": about_section,
    "resume.html": resume_section,
    "skills.html": skills_section,
    "projects.html": projects_section,
    "experience.html": experience_section,
    "certifications.html": certifications_section,
    "contact.html": contact_section
}

main_pattern = re.compile(r'<main class="main">.*?</main>', re.DOTALL)
nav_pattern = re.compile(r'<nav id="navmenu".*?</nav>', re.DOTALL)
# Remove the body class "index-page" on other pages so the hero background doesn't show everywhere
body_pattern = re.compile(r'<body class="index-page">')

for page_url, content in pages_to_build.items():
    new_html = nav_pattern.sub(generate_nav(page_url), template)
    
    # Hero section CSS relies on `.index-page` or `.hero` class. But other pages don't need `.index-page`.
    if page_url != "index.html":
        new_html = body_pattern.sub('<body>', new_html)
        
    main_replacement = f'<main class="main page-fade-in">\n{content}\n</main>'
    new_html = main_pattern.sub(main_replacement, new_html)
    
    with open(page_url, "w", encoding="utf-8") as f:
        f.write(new_html)

print("Pages built successfully.")
