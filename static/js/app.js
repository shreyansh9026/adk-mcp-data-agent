document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('chatForm');
    const input = document.getElementById('userInput');
    const chatArea = document.getElementById('chatArea');
    const sendBtn = document.getElementById('sendBtn');

    // Convert markdown basics to HTML
    function formatMessage(text) {
        let html = text.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
        html = html.replace(/\*(.*?)\*/g, '<em>$1</em>');
        html = html.replace(/\n/g, '<br>');
        
        // Code blocks
        html = html.replace(/`(.*?)`/g, '<code style="background:rgba(255,255,255,0.1);padding:2px 6px;border-radius:4px;">$1</code>');
        return html;
    }

    function addMessage(content, sender = 'system') {
        const msgDiv = document.createElement('div');
        msgDiv.className = `message ${sender}`;
        
        const contentDiv = document.createElement('div');
        contentDiv.className = 'message-content glass';
        
        // Use innerHTML solely for basic formatting (not fully safe for arbitrary users, but fine for local tool)
        contentDiv.innerHTML = formatMessage(content);
        
        msgDiv.appendChild(contentDiv);
        chatArea.appendChild(msgDiv);
        
        // Smooth scroll to bottom
        chatArea.scrollTo({
            top: chatArea.scrollHeight,
            behavior: 'smooth'
        });
    }

    function addTypingIndicator() {
        const msgDiv = document.createElement('div');
        msgDiv.className = 'message system typing';
        msgDiv.id = 'typingIndicator';
        
        const contentDiv = document.createElement('div');
        contentDiv.className = 'message-content glass typing-indicator';
        
        [1, 2, 3].forEach(() => {
            const dot = document.createElement('div');
            dot.className = 'typing-dot';
            contentDiv.appendChild(dot);
        });
        
        msgDiv.appendChild(contentDiv);
        chatArea.appendChild(msgDiv);
        chatArea.scrollTo({ top: chatArea.scrollHeight, behavior: 'smooth' });
    }

    function removeTypingIndicator() {
        const ind = document.getElementById('typingIndicator');
        if (ind) ind.remove();
    }

    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const message = input.value.trim();
        if (!message) return;
        
        // Disable input
        input.value = '';
        input.disabled = true;
        sendBtn.disabled = true;
        sendBtn.style.opacity = '0.5';

        // Show user message
        addMessage(message, 'user');
        
        // Show typing indicator
        addTypingIndicator();

        try {
            const response = await fetch('/api/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ message })
            });
            
            removeTypingIndicator();
            
            const data = await response.json();
            
            if (response.ok && data.response) {
                addMessage(data.response, 'system');
            } else if (data.error) {
                addMessage(`⚠️ **Error:** ${data.error}`, 'system');
            } else {
                addMessage('⚠️ Could not process request.', 'system');
            }
        } catch (error) {
            removeTypingIndicator();
            addMessage(`🔌 **Connection Issue:** ${error.message}`, 'system');
        } finally {
            // Re-enable
            input.disabled = false;
            sendBtn.disabled = false;
            sendBtn.style.opacity = '1';
            input.focus();
        }
    });

    // Auto-focus input on load
    input.focus();
});
