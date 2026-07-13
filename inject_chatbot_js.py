import os

js_to_inject = """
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
"""

js_path = "assets/js/main.js"
with open(js_path, "a", encoding="utf-8") as f:
    f.write(js_to_inject)

print("Injected Chatbot JS successfully.")
