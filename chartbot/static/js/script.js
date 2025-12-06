function appendMessage(sender, text) {
    const chatBox = document.getElementById('chat-box');
    const msgDiv = document.createElement('div');
    msgDiv.className = 'message ' + (sender === 'user' ? 'user-message' : 'bot-message');
    msgDiv.textContent = text;
    chatBox.appendChild(msgDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
}

async function sendMessage() {
    const input = document.getElementById('user-input');
    const text = input.value.trim();
    if (!text) return;

    appendMessage('user', text);
    input.value = '';
    try {
        const resp = await fetch('/get', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message: text })
        });

        if (!resp.ok) throw new Error('Network response was not ok');
        const data = await resp.json();
        appendMessage('bot', data.response);
    } catch (err) {
        appendMessage('bot', 'Error: could not reach server.');
        console.error(err);
    }
}

// Allow pressing Enter to send the message
const inputEl = document.getElementById('user-input');
if (inputEl) {
    inputEl.addEventListener('keydown', function (e) {
        if (e.key === 'Enter') {
            e.preventDefault();
            sendMessage();
        }
    });
}

// Expose sendMessage to inline onclick in HTML
window.sendMessage = sendMessage;
