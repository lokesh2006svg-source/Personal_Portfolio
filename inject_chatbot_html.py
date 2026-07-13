import os

html_to_inject = """
  <!-- Premium AI Chatbot -->
  <div id="ai-chatbot" class="chatbot-container">
    <!-- Floating Action Button -->
    <button class="chatbot-fab" id="chatbot-fab" title="Ask Me About Lokesh">
      <i class="bi bi-robot"></i>
      <div class="fab-pulse"></div>
    </button>

    <!-- Chat Window -->
    <div class="chatbot-window" id="chatbot-window">
      <!-- Header -->
      <div class="chatbot-header">
        <div class="header-avatar">🤖</div>
        <div class="header-info">
          <h4>Lokesh AI Assistant</h4>
          <p>Ask me anything about my portfolio</p>
          <span class="status-indicator"><span class="dot"></span> Online</span>
        </div>
        <button class="close-chat" id="close-chat"><i class="bi bi-x-lg"></i></button>
      </div>

      <!-- Messages Area -->
      <div class="chatbot-messages" id="chatbot-messages">
        <!-- Welcome Message -->
        <div class="message bot-message">
          <div class="msg-content">
            Hi 👋<br><br>
            I'm Lokesh's Portfolio Assistant.<br><br>
            I can answer questions about:<br>
            • About Me<br>
            • Skills<br>
            • Projects<br>
            • Internship<br>
            • Resume<br>
            • Education<br>
            • Certifications<br>
            • Contact Information<br><br>
            Ask me anything related to Lokesh's portfolio.
          </div>
          <div class="msg-timestamp">Just now</div>
        </div>
      </div>

      <!-- Typing Indicator -->
      <div class="typing-indicator" id="typing-indicator" style="display: none;">
        <span></span><span></span><span></span>
      </div>

      <!-- Suggestion Chips -->
      <div class="suggestion-chips" id="suggestion-chips">
        <button class="chip" data-query="About Lokesh">About Lokesh</button>
        <button class="chip" data-query="Skills">Skills</button>
        <button class="chip" data-query="Projects">Projects</button>
        <button class="chip" data-query="Experience">Experience</button>
        <button class="chip" data-query="Education">Education</button>
        <button class="chip" data-query="Contact">Contact</button>
      </div>

      <!-- Input Area -->
      <div class="chatbot-input">
        <input type="text" id="chat-input" placeholder="Type your message..." autocomplete="off">
        <button id="send-chat"><i class="bi bi-send-fill"></i></button>
      </div>
    </div>
  </div>
"""

index_path = "index.html"
with open(index_path, "r", encoding="utf-8") as f:
    content = f.read()

if "<!-- Premium AI Chatbot -->" not in content:
    # Inject right before Vendor JS Files
    target = "<!-- Vendor JS Files -->"
    if target in content:
        content = content.replace(target, html_to_inject + "\n  " + target)
        with open(index_path, "w", encoding="utf-8") as f:
            f.write(content)
        print("Injected HTML successfully.")
    else:
        print("Target string not found in index.html")
else:
    print("Chatbot already injected.")
