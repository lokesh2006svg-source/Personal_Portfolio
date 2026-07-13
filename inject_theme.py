import os
import re

# 1. Inject HTML Toggle Button into all HTML files
html_files = [f for f in os.listdir('.') if f.endswith('.html')]

toggle_btn_html = '''
  <!-- Dark Mode Toggle -->
  <button id="theme-toggle" class="theme-toggle-btn">
    <i class="bi bi-moon"></i>
  </button>
'''

for file in html_files:
    with open(file, "r", encoding="utf-8") as f:
        content = f.read()
    
    # Check if already injected to avoid duplicates
    if 'id="theme-toggle"' not in content:
        # Inject right before </body>
        new_content = re.sub(r'</body>', f'{toggle_btn_html}\n</body>', content)
        with open(file, "w", encoding="utf-8") as f:
            f.write(new_content)
        print(f"Injected toggle button into {file}")

# 2. Append JS Logic to main.js
js_file = "assets/js/main.js"
js_logic = '''
/**
 * Dark Mode Toggle Logic
 */
document.addEventListener('DOMContentLoaded', () => {
  const themeToggleBtn = document.getElementById('theme-toggle');
  const themeIcon = themeToggleBtn.querySelector('i');
  
  // Check localStorage for saved theme
  const savedTheme = localStorage.getItem('theme');
  if (savedTheme === 'dark') {
    document.body.classList.add('dark-theme');
    themeIcon.classList.remove('bi-moon');
    themeIcon.classList.add('bi-sun');
  }

  themeToggleBtn.addEventListener('click', () => {
    document.body.classList.toggle('dark-theme');
    
    // Toggle Icon and Save preference
    if (document.body.classList.contains('dark-theme')) {
      themeIcon.classList.remove('bi-moon');
      themeIcon.classList.add('bi-sun');
      localStorage.setItem('theme', 'dark');
    } else {
      themeIcon.classList.remove('bi-sun');
      themeIcon.classList.add('bi-moon');
      localStorage.setItem('theme', 'light');
    }
  });
});
'''

if os.path.exists(js_file):
    with open(js_file, "r", encoding="utf-8") as f:
        js_content = f.read()
    
    if "Dark Mode Toggle Logic" not in js_content:
        with open(js_file, "a", encoding="utf-8") as f:
            f.write(js_logic)
        print("Injected dark mode JS logic into main.js")

print("Theme injection complete.")
