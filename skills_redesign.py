import os
import re

new_skills_html = '''
      <!-- Premium Skills Grid -->
      <div class="container skills-grid-container" data-aos="fade-up" data-aos-delay="100">
        <div class="row gy-5">
          
          <!-- UI/UX Design -->
          <div class="col-lg-4 col-md-6">
            <div class="premium-skill-card">
              <div class="skill-card-bg"></div>
              <div class="skill-card-content">
                <div class="skill-header">
                  <i class="bi bi-palette skill-icon"></i>
                  <h3>UI/UX Design</h3>
                </div>
                <div class="skill-radial">
                  <svg viewBox="0 0 100 100" class="radial-svg">
                    <circle class="radial-bg" cx="50" cy="50" r="40"></circle>
                    <circle class="radial-progress" cx="50" cy="50" r="40" data-percentage="90"></circle>
                  </svg>
                  <div class="radial-value">90%</div>
                </div>
                <div class="skill-details">
                  <div class="skill-stars">★★★★★</div>
                  <div class="skill-exp">2+ Years Experience</div>
                  <p>Creating user-centered interfaces with Figma & FigJam.</p>
                </div>
              </div>
            </div>
          </div>

          <!-- Graphic Design -->
          <div class="col-lg-4 col-md-6">
            <div class="premium-skill-card">
              <div class="skill-card-bg"></div>
              <div class="skill-card-content">
                <div class="skill-header">
                  <i class="bi bi-brush skill-icon"></i>
                  <h3>Graphic Design</h3>
                </div>
                <div class="skill-radial">
                  <svg viewBox="0 0 100 100" class="radial-svg">
                    <circle class="radial-bg" cx="50" cy="50" r="40"></circle>
                    <circle class="radial-progress" cx="50" cy="50" r="40" data-percentage="85"></circle>
                  </svg>
                  <div class="radial-value">85%</div>
                </div>
                <div class="skill-details">
                  <div class="skill-stars">★★★★☆</div>
                  <div class="skill-exp">2+ Years Experience</div>
                  <p>Visual storytelling with Photoshop and Canva.</p>
                </div>
              </div>
            </div>
          </div>

          <!-- Frontend Development -->
          <div class="col-lg-4 col-md-6">
            <div class="premium-skill-card">
              <div class="skill-card-bg"></div>
              <div class="skill-card-content">
                <div class="skill-header">
                  <i class="bi bi-code-slash skill-icon"></i>
                  <h3>Frontend Dev</h3>
                </div>
                <div class="skill-radial">
                  <svg viewBox="0 0 100 100" class="radial-svg">
                    <circle class="radial-bg" cx="50" cy="50" r="40"></circle>
                    <circle class="radial-progress" cx="50" cy="50" r="40" data-percentage="85"></circle>
                  </svg>
                  <div class="radial-value">85%</div>
                </div>
                <div class="skill-details">
                  <div class="skill-stars">★★★★☆</div>
                  <div class="skill-exp">1+ Years Experience</div>
                  <p>Building responsive web apps with HTML, CSS, JS & React.</p>
                </div>
              </div>
            </div>
          </div>

          <!-- Python & Flask -->
          <div class="col-lg-4 col-md-6">
            <div class="premium-skill-card">
              <div class="skill-card-bg"></div>
              <div class="skill-card-content">
                <div class="skill-header">
                  <i class="bi bi-filetype-py skill-icon"></i>
                  <h3>Python & Flask</h3>
                </div>
                <div class="skill-radial">
                  <svg viewBox="0 0 100 100" class="radial-svg">
                    <circle class="radial-bg" cx="50" cy="50" r="40"></circle>
                    <circle class="radial-progress" cx="50" cy="50" r="40" data-percentage="80"></circle>
                  </svg>
                  <div class="radial-value">80%</div>
                </div>
                <div class="skill-details">
                  <div class="skill-stars">★★★★☆</div>
                  <div class="skill-exp">1+ Years Experience</div>
                  <p>Developing backend APIs and logic systems.</p>
                </div>
              </div>
            </div>
          </div>

          <!-- Git & APIs -->
          <div class="col-lg-4 col-md-6">
            <div class="premium-skill-card">
              <div class="skill-card-bg"></div>
              <div class="skill-card-content">
                <div class="skill-header">
                  <i class="bi bi-git skill-icon"></i>
                  <h3>Git & REST APIs</h3>
                </div>
                <div class="skill-radial">
                  <svg viewBox="0 0 100 100" class="radial-svg">
                    <circle class="radial-bg" cx="50" cy="50" r="40"></circle>
                    <circle class="radial-progress" cx="50" cy="50" r="40" data-percentage="85"></circle>
                  </svg>
                  <div class="radial-value">85%</div>
                </div>
                <div class="skill-details">
                  <div class="skill-stars">★★★★☆</div>
                  <div class="skill-exp">1+ Years Experience</div>
                  <p>Version control and endpoint integration architecture.</p>
                </div>
              </div>
            </div>
          </div>

          <!-- Leadership & Soft Skills -->
          <div class="col-lg-4 col-md-6">
            <div class="premium-skill-card">
              <div class="skill-card-bg"></div>
              <div class="skill-card-content">
                <div class="skill-header">
                  <i class="bi bi-people skill-icon"></i>
                  <h3>Leadership</h3>
                </div>
                <div class="skill-radial">
                  <svg viewBox="0 0 100 100" class="radial-svg">
                    <circle class="radial-bg" cx="50" cy="50" r="40"></circle>
                    <circle class="radial-progress" cx="50" cy="50" r="40" data-percentage="95"></circle>
                  </svg>
                  <div class="radial-value">95%</div>
                </div>
                <div class="skill-details">
                  <div class="skill-stars">★★★★★</div>
                  <div class="skill-exp">2+ Years Experience</div>
                  <p>Excellent communication and team coordination abilities.</p>
                </div>
              </div>
            </div>
          </div>

        </div>
      </div>
'''

files_to_update = ['index.html', 'skills.html']

# Regex pattern to match everything between <div class="container" ...> and the end of the skills row
pattern = re.compile(r'<div class="container" data-aos="fade-up" data-aos-delay="100">.*?<div class="row skills-content skills-animation">.*?</section>', re.DOTALL)

for file in files_to_update:
    if os.path.exists(file):
        with open(file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # We need to replace up to the closing </section> tag
        new_content = pattern.sub(new_skills_html + '\n    </section>', content)
        
        with open(file, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {file} successfully.")
