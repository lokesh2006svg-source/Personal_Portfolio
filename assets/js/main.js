if ('scrollRestoration' in history) { history.scrollRestoration = 'manual'; }
window.scrollTo(0, 0);
/**
* Template Name: iPortfolio
* Template URL: https://bootstrapmade.com/iportfolio-bootstrap-portfolio-websites-template/
* Updated: Jun 29 2024 with Bootstrap v5.3.3
* Author: BootstrapMade.com
* License: https://bootstrapmade.com/license/
*/

(function() {
  "use strict";

  /**
   * Header toggle
   */
  const headerToggleBtn = document.querySelector('.header-toggle');

  function headerToggle() {
    document.querySelector('#header').classList.toggle('header-show');
    headerToggleBtn.classList.toggle('bi-list');
    headerToggleBtn.classList.toggle('bi-x');
  }
  headerToggleBtn.addEventListener('click', headerToggle);

  /**
   * Hide mobile nav on same-page/hash links
   */
  document.querySelectorAll('#navmenu a').forEach(navmenu => {
    navmenu.addEventListener('click', () => {
      if (document.querySelector('.header-show')) {
        headerToggle();
      }
    });

  });

  /**
   * Toggle mobile nav dropdowns
   */
  document.querySelectorAll('.navmenu .toggle-dropdown').forEach(navmenu => {
    navmenu.addEventListener('click', function(e) {
      e.preventDefault();
      this.parentNode.classList.toggle('active');
      this.parentNode.nextElementSibling.classList.toggle('dropdown-active');
      e.stopImmediatePropagation();
    });
  });

  /**
   * Preloader
   */
  /**
   * Ultra Premium Preloader
   */
  const premiumLoader = document.querySelector('#premium-loader');
  
  if (premiumLoader) {
    document.body.classList.add('loading');
    
    const bar = document.getElementById('loader-bar');
    const percentageText = document.getElementById('loader-percentage');
    const messages = document.querySelectorAll('.loader-message');
      
      let progress = 0;
      let msgIndex = 0;
      const loadingDuration = 2500; // 2.5 seconds total load time
      const intervalTime = 30; // ms per frame
      const progressStep = 100 / (loadingDuration / intervalTime);
      
      // Cycle through messages
      const messageInterval = setInterval(() => {
        messages.forEach(msg => msg.classList.remove('active'));
        msgIndex++;
        if (msgIndex < messages.length) {
          messages[msgIndex].classList.add('active');
        }
      }, 400); // Change text every 400ms
      
      // Progress Bar Animation
      const progressInterval = setInterval(() => {
        progress += progressStep;
        
        if (progress >= 100) {
          progress = 100;
          clearInterval(progressInterval);
          clearInterval(messageInterval);
          
          // Force last message
          messages.forEach(msg => msg.classList.remove('active'));
          messages[messages.length - 1].classList.add('active');
          
          bar.style.width = '100%';
          percentageText.textContent = '100%';
          
          // Trigger Cinematic Exit
          setTimeout(() => {
            premiumLoader.classList.add('loader-exit');
            
            setTimeout(() => {
              premiumLoader.style.opacity = '0';
              setTimeout(() => {
                premiumLoader.remove();
                document.body.classList.remove('loading');
              }, 1000);
            }, 1000); // Time for explode animation to finish
          }, 300);
          
        } else {
          bar.style.width = progress + '%';
          percentageText.textContent = Math.floor(progress) + '%';
        }
      }, intervalTime);
  }

  /**
   * Scroll top button
   */
  let scrollTop = document.querySelector('.scroll-top');

  function toggleScrollTop() {
    if (scrollTop) {
      window.scrollY > 100 ? scrollTop.classList.add('active') : scrollTop.classList.remove('active');
    }
  }
  scrollTop.addEventListener('click', (e) => {
    e.preventDefault();
    window.scrollTo({
      top: 0,
      behavior: 'smooth'
    });
  });

  window.addEventListener('load', toggleScrollTop);
  document.addEventListener('scroll', toggleScrollTop);

  /**
   * Animation on scroll function and init
   */
  function aosInit() {
    AOS.init({
      duration: 600,
      easing: 'ease-in-out',
      once: true,
      mirror: false
    });
  }
  window.addEventListener('load', aosInit);

  /**
   * Init typed.js
   */
  const selectTyped = document.querySelector('.typed');
  if (selectTyped) {
    let typed_strings = selectTyped.getAttribute('data-typed-items');
    typed_strings = typed_strings.split(',');
    new Typed('.typed', {
      strings: typed_strings,
      loop: true,
      typeSpeed: 100,
      backSpeed: 50,
      backDelay: 2000
    });
  }

  /**
   * Initiate Pure Counter
   */
  new PureCounter();

  /**
   * Animate the skills items on reveal
   */
  let skillsAnimation = document.querySelectorAll('.skills-animation');
  skillsAnimation.forEach((item) => {
    new Waypoint({
      element: item,
      offset: '80%',
      handler: function(direction) {
        let progress = item.querySelectorAll('.progress .progress-bar');
        progress.forEach(el => {
          el.style.width = el.getAttribute('aria-valuenow') + '%';
        });
      }
    });
  });

  /**
   * Initiate glightbox
   */
  const glightbox = GLightbox({
    selector: '.glightbox'
  });

  /**
   * Init isotope layout and filters
   */
  document.querySelectorAll('.isotope-layout').forEach(function(isotopeItem) {
    let layout = isotopeItem.getAttribute('data-layout') ?? 'masonry';
    let filter = isotopeItem.getAttribute('data-default-filter') ?? '*';
    let sort = isotopeItem.getAttribute('data-sort') ?? 'original-order';

    let initIsotope;
    imagesLoaded(isotopeItem.querySelector('.isotope-container'), function() {
      initIsotope = new Isotope(isotopeItem.querySelector('.isotope-container'), {
        itemSelector: '.isotope-item',
        layoutMode: layout,
        filter: filter,
        sortBy: sort
      });
    });

    isotopeItem.querySelectorAll('.isotope-filters li').forEach(function(filters) {
      filters.addEventListener('click', function() {
        isotopeItem.querySelector('.isotope-filters .filter-active').classList.remove('filter-active');
        this.classList.add('filter-active');
        initIsotope.arrange({
          filter: this.getAttribute('data-filter')
        });
        if (typeof aosInit === 'function') {
          aosInit();
        }
      }, false);
    });

  });

  /**
   * Init swiper sliders
   */
  function initSwiper() {
    document.querySelectorAll(".init-swiper").forEach(function(swiperElement) {
      let config = JSON.parse(
        swiperElement.querySelector(".swiper-config").innerHTML.trim()
      );

      if (swiperElement.classList.contains("swiper-tab")) {
        initSwiperWithCustomPagination(swiperElement, config);
      } else {
        new Swiper(swiperElement, config);
      }
    });
  }

  window.addEventListener("load", initSwiper);

  /**
   * Correct scrolling position upon page load for URLs containing hash links.
   */
  window.addEventListener('load', function(e) {
    if (window.location.hash) {
      if (document.querySelector(window.location.hash)) {
        setTimeout(() => {
          let section = document.querySelector(window.location.hash);
          let scrollMarginTop = getComputedStyle(section).scrollMarginTop;
          window.scrollTo({
            top: section.offsetTop - parseInt(scrollMarginTop),
            behavior: 'smooth'
          });
        }, 100);
      }
    }
  });

  /**
   * Navmenu Scrollspy
   */
  let navmenulinks = document.querySelectorAll('.navmenu a');

  function navmenuScrollspy() {
    navmenulinks.forEach(navmenulink => {
      if (!navmenulink.hash) return;
      let section = document.querySelector(navmenulink.hash);
      if (!section) return;
      let position = window.scrollY + 200;
      if (position >= section.offsetTop && position <= (section.offsetTop + section.offsetHeight)) {
        document.querySelectorAll('.navmenu a.active').forEach(link => link.classList.remove('active'));
        navmenulink.classList.add('active');
      } else {
        navmenulink.classList.remove('active');
      }
    })
  }
  window.addEventListener('load', navmenuScrollspy);
  document.addEventListener('scroll', navmenuScrollspy);

})();/**
 * Custom Animated Cursor
 */
document.addEventListener('DOMContentLoaded', () => {
  const cursor = document.querySelector('.custom-cursor');
  const follower = document.querySelector('.cursor-follower');
  
  if(cursor && follower) {
    let posX = 0, posY = 0, mouseX = 0, mouseY = 0;
    
    requestAnimationFrame(function loop() {
      posX += (mouseX - posX) * 0.15;
      posY += (mouseY - posY) * 0.15;
      
      cursor.style.left = mouseX + 'px';
      cursor.style.top = mouseY + 'px';
      
      follower.style.left = posX + 'px';
      follower.style.top = posY + 'px';
      
      requestAnimationFrame(loop);
    });
    
    document.addEventListener('mousemove', (e) => {
      mouseX = e.clientX;
      mouseY = e.clientY;
    });
    
    document.addEventListener('mousedown', () => {
      document.body.classList.add('cursor-click');
    });
    
    document.addEventListener('mouseup', () => {
      document.body.classList.remove('cursor-click');
    });
    
    const hoverElements = document.querySelectorAll('a, button, input, textarea, .portfolio-info, .service-item');
    hoverElements.forEach((el) => {
      el.addEventListener('mouseenter', () => {
        document.body.classList.add('cursor-hover');
      });
      el.addEventListener('mouseleave', () => {
        document.body.classList.remove('cursor-hover');
      });
    });
  }
});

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


  /**
   * Premium Local AI Chatbot Engine
   */
  const chatFab = document.getElementById('chatbot-fab');
  const chatWindow = document.getElementById('chatbot-window');
  const closeChat = document.getElementById('close-chat');
  const chatMessages = document.getElementById('chatbot-messages');
  const chatInput = document.getElementById('chat-input');
  const sendChatBtn = document.getElementById('send-chat');
  const typingIndicator = document.getElementById('typing-indicator');
  const suggestionChips = document.querySelectorAll('.chip');

  if (chatFab && chatWindow) {
    // Toggle Window
    chatFab.addEventListener('click', () => {
      chatWindow.classList.toggle('active');
      if (chatWindow.classList.contains('active')) chatInput.focus();
    });
    closeChat.addEventListener('click', () => chatWindow.classList.remove('active'));

    // Knowledge Base
    const knowledgeBase = [
      {
        pattern: /about|who|lokesh/i,
        response: "Lokesh J. is a highly creative UI/UX Designer and Frontend Developer. He specializes in creating user-centered interfaces with Figma, React, and Python."
      },
      {
        pattern: /skill|tool|technolog|stack/i,
        response: "Lokesh's core skills include:<br>• UI/UX Design (Figma)<br>• Graphic Design (Photoshop, Canva)<br>• Frontend (HTML, CSS, JS, React)<br>• Backend (Python, Flask, APIs)"
      },
      {
        pattern: /project|work|portfolio/i,
        response: "Lokesh has worked on several key projects:<br>• <strong>iPortfolio</strong>: A responsive web portfolio.<br>• <strong>API System</strong>: A Python/Flask backend integration.<br>Scroll to the Projects section to see them!"
      },
      {
        pattern: /experience|internship|work/i,
        response: "Lokesh completed an internship as a Web Developer, where he gained hands-on experience building responsive interfaces and collaborating with design teams."
      },
      {
        pattern: /education|degree|college/i,
        response: "Lokesh holds a solid educational background in computer science, focusing on user experience and full-stack web development."
      },
      {
        pattern: /contact|email|phone|hire/i,
        response: "You can reach Lokesh at:<br>📧 lokesh2006svg@gmail.com<br>Go to the Contact section to send a direct message!"
      },
      {
        pattern: /resume|cv/i,
        response: "Lokesh's resume highlights his UI/UX expertise and Frontend projects. You can view or download it directly from the About section."
      },
      {
        pattern: /certificat|achievement/i,
        response: "Lokesh holds certifications in UI/UX Design and Frontend Development. Check the Certifications section for details."
      },
      {
        pattern: /hi|hello|hey/i,
        response: "Hello! 👋 I'm Lokesh's personal assistant. How can I help you explore his portfolio today?"
      }
    ];

    const fallbackResponse = "I'm designed to answer questions only about Lokesh J., his projects, skills, experience, education, and portfolio. Please ask something related to my portfolio.";

    // Processing Logic
    const processUserMessage = (msgText) => {
      // Append User Msg
      appendMessage(msgText, 'user-message');
      chatInput.value = '';

      // Show Typing
      chatMessages.appendChild(typingIndicator);
      typingIndicator.style.display = 'flex';
      scrollToBottom();

      // Find Intent
      setTimeout(() => {
        let reply = fallbackResponse;
        for (const kb of knowledgeBase) {
          if (kb.pattern.test(msgText)) {
            reply = kb.response;
            break;
          }
        }
        
        typingIndicator.style.display = 'none';
        appendMessage(reply, 'bot-message');
      }, 1200 + Math.random() * 800); // Fake AI thinking time (1.2s - 2.0s)
    };

    const appendMessage = (text, type) => {
      const msgDiv = document.createElement('div');
      msgDiv.className = `message ${type}`;
      msgDiv.innerHTML = `
        <div class="msg-content">${text}</div>
        <div class="msg-timestamp">Just now</div>
      `;
      chatMessages.appendChild(msgDiv);
      scrollToBottom();
    };

    const scrollToBottom = () => {
      chatMessages.scrollTop = chatMessages.scrollHeight;
    };

    // Event Listeners
    sendChatBtn.addEventListener('click', () => {
      if (chatInput.value.trim() !== '') processUserMessage(chatInput.value.trim());
    });
    chatInput.addEventListener('keypress', (e) => {
      if (e.key === 'Enter' && chatInput.value.trim() !== '') processUserMessage(chatInput.value.trim());
    });
    suggestionChips.forEach(chip => {
      chip.addEventListener('click', () => processUserMessage(chip.getAttribute('data-query')));
    });
  }
