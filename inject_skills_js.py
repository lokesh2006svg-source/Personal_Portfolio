import os

js_file = "assets/js/main.js"
js_logic = '''

  /**
   * Premium Skills SVG Radial Animation Engine
   */
  const skillCards = document.querySelectorAll('.premium-skill-card');
  const animatedTitle = document.querySelector('.skills-animated-title');
  
  if (skillCards.length > 0) {
    const observerOptions = {
      root: null,
      rootMargin: '0px',
      threshold: 0.2 // Trigger when 20% visible
    };

    const skillsObserver = new IntersectionObserver((entries, observer) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          
          // Animate the Title Underline
          if (animatedTitle && !animatedTitle.classList.contains('animate-underline')) {
            animatedTitle.classList.add('animate-underline');
          }

          // Animate the Radial SVG
          const circle = entry.target.querySelector('.radial-progress');
          if (circle) {
            const percentage = circle.getAttribute('data-percentage');
            // circumference = 2 * Math.PI * r = 2 * 3.14159 * 40 = 251.2
            const circumference = 251.2; 
            const offset = circumference - (percentage / 100) * circumference;
            circle.style.strokeDashoffset = offset;
          }
          
          observer.unobserve(entry.target);
        }
      });
    }, observerOptions);

    skillCards.forEach(card => {
      skillsObserver.observe(card);
    });
  }
'''

if os.path.exists(js_file):
    with open(js_file, "r", encoding="utf-8") as f:
        js_content = f.read()
    
    if "Premium Skills SVG Radial Animation Engine" not in js_content:
        with open(js_file, "a", encoding="utf-8") as f:
            f.write(js_logic)
        print("Injected SVG skills logic into main.js")

