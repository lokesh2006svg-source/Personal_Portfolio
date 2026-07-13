import os

css_to_inject = """
/* =========================================================================
   PREMIUM LOCAL AI CHATBOT
   ========================================================================= */

.chatbot-container {
  position: fixed;
  bottom: clamp(20px, 4vw, 40px);
  right: clamp(20px, 4vw, 40px);
  z-index: 9999;
  font-family: 'Inter', 'Roboto', sans-serif;
}

/* Floating Action Button */
.chatbot-fab {
  width: clamp(56px, 6vw, 64px);
  height: clamp(56px, 6vw, 64px);
  border-radius: 50%;
  background: linear-gradient(135deg, var(--accent-color), #9013fe);
  border: none;
  color: white;
  font-size: clamp(24px, 3vw, 28px);
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 10px 25px rgba(14, 165, 233, 0.4);
  cursor: pointer;
  position: relative;
  transition: transform 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275);
}
.chatbot-fab:hover {
  transform: scale(1.1);
}
.fab-pulse {
  position: absolute;
  top: 0; left: 0; right: 0; bottom: 0;
  border-radius: 50%;
  border: 2px solid var(--accent-color);
  animation: pulseGlow 2s infinite;
  pointer-events: none;
}
@keyframes pulseGlow {
  0% { transform: scale(1); opacity: 0.8; }
  100% { transform: scale(1.5); opacity: 0; }
}

/* Chat Window */
.chatbot-window {
  position: absolute;
  bottom: 85px;
  right: 0;
  width: 380px;
  height: 550px;
  background: rgba(18, 18, 18, 0.65);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border-radius: 24px;
  border: 1px solid rgba(255, 255, 255, 0.1);
  box-shadow: 0 20px 40px rgba(0, 0, 0, 0.3);
  display: flex;
  flex-direction: column;
  overflow: hidden;
  transform-origin: bottom right;
  transform: scale(0.5);
  opacity: 0;
  pointer-events: none;
  transition: transform 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275), opacity 0.4s ease;
}
.chatbot-window.active {
  transform: scale(1);
  opacity: 1;
  pointer-events: all;
}
@media (max-width: 480px) {
  .chatbot-window {
    width: calc(100vw - 40px);
    right: 0;
    height: 70vh;
  }
}

/* Header */
.chatbot-header {
  padding: 20px;
  background: rgba(255, 255, 255, 0.05);
  border-bottom: 1px solid rgba(255, 255, 255, 0.05);
  display: flex;
  align-items: center;
  gap: 15px;
}
.header-avatar {
  font-size: 32px;
  background: rgba(14, 165, 233, 0.2);
  width: 50px;
  height: 50px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
}
.header-info h4 {
  margin: 0;
  font-size: 16px !important;
  font-weight: 700;
  color: var(--heading-color);
}
.header-info p {
  margin: 2px 0;
  font-size: 12px !important;
  color: color-mix(in srgb, var(--default-color), transparent 30%);
}
.status-indicator {
  font-size: 12px;
  color: #10b981;
  display: flex;
  align-items: center;
  gap: 5px;
}
.status-indicator .dot {
  width: 8px; height: 8px;
  background: #10b981;
  border-radius: 50%;
  animation: blink 1.5s infinite;
}
@keyframes blink { 0%, 100% { opacity: 1; } 50% { opacity: 0.4; } }
.close-chat {
  margin-left: auto;
  background: none;
  border: none;
  color: var(--default-color);
  font-size: 20px;
  cursor: pointer;
  transition: 0.3s;
}
.close-chat:hover { color: var(--accent-color); }

/* Messages Area */
.chatbot-messages {
  flex: 1;
  padding: 20px;
  overflow-y: auto;
  display: flex;
  flex-direction: column;
  gap: 15px;
  scroll-behavior: smooth;
}
.chatbot-messages::-webkit-scrollbar { width: 6px; }
.chatbot-messages::-webkit-scrollbar-thumb { background: rgba(255,255,255,0.1); border-radius: 10px; }

/* Message Bubbles */
.message {
  max-width: 85%;
  animation: slideUpFade 0.3s ease forwards;
}
@keyframes slideUpFade {
  from { opacity: 0; transform: translateY(10px); }
  to { opacity: 1; transform: translateY(0); }
}
.bot-message { align-self: flex-start; }
.user-message { align-self: flex-end; }

.msg-content {
  padding: 12px 16px;
  font-size: 14px !important;
  line-height: 1.5 !important;
}
.bot-message .msg-content {
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 18px 18px 18px 4px;
  color: var(--default-color);
}
.user-message .msg-content {
  background: var(--accent-color);
  color: white;
  border-radius: 18px 18px 4px 18px;
}
.msg-timestamp {
  font-size: 10px;
  color: color-mix(in srgb, var(--default-color), transparent 60%);
  margin-top: 5px;
  margin-left: 5px;
}

/* Typing Indicator */
.typing-indicator {
  align-self: flex-start;
  background: rgba(255, 255, 255, 0.05);
  padding: 12px 16px;
  border-radius: 18px 18px 18px 4px;
  display: flex;
  gap: 4px;
  margin-bottom: 10px;
}
.typing-indicator span {
  width: 6px; height: 6px;
  background: var(--default-color);
  border-radius: 50%;
  animation: bounce 1.4s infinite ease-in-out both;
}
.typing-indicator span:nth-child(1) { animation-delay: -0.32s; }
.typing-indicator span:nth-child(2) { animation-delay: -0.16s; }
@keyframes bounce {
  0%, 80%, 100% { transform: scale(0); }
  40% { transform: scale(1); }
}

/* Suggestion Chips */
.suggestion-chips {
  padding: 10px 20px;
  display: flex;
  gap: 8px;
  overflow-x: auto;
  white-space: nowrap;
}
.suggestion-chips::-webkit-scrollbar { display: none; }
.chip {
  background: rgba(14, 165, 233, 0.1);
  border: 1px solid var(--accent-color);
  color: var(--accent-color);
  padding: 6px 14px;
  border-radius: 20px;
  font-size: 12px;
  cursor: pointer;
  transition: 0.3s;
}
.chip:hover {
  background: var(--accent-color);
  color: white;
}

/* Input Area */
.chatbot-input {
  padding: 15px 20px;
  background: rgba(0, 0, 0, 0.2);
  display: flex;
  gap: 10px;
  border-top: 1px solid rgba(255, 255, 255, 0.05);
}
.chatbot-input input {
  flex: 1;
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid rgba(255, 255, 255, 0.1);
  padding: 12px 15px;
  border-radius: 20px;
  color: white;
  font-size: 14px;
  outline: none;
  transition: 0.3s;
}
.chatbot-input input:focus {
  border-color: var(--accent-color);
  background: rgba(255, 255, 255, 0.08);
}
.chatbot-input button {
  background: var(--accent-color);
  color: white;
  border: none;
  width: 44px;
  height: 44px;
  border-radius: 50%;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 18px;
  transition: 0.3s;
}
.chatbot-input button:hover {
  transform: scale(1.1);
}
"""

css_path = "assets/css/main.css"
with open(css_path, "a", encoding="utf-8") as f:
    f.write(css_to_inject)

print("Injected CSS successfully.")
