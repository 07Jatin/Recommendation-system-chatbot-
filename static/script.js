document.addEventListener('DOMContentLoaded', () => {
    const input = document.getElementById('user-input');
    const sendBtn = document.getElementById('send-btn');
    const messages = document.getElementById('chat-messages');

    // Function to add a message to the chat
    function addMessage(text, isUser = false) {
        const msgDiv = document.createElement('div');
        msgDiv.className = `message ${isUser ? 'user-message' : 'bot-message'}`;

        const avatar = document.createElement('div');
        avatar.className = 'avatar';
        avatar.textContent = isUser ? '👤' : '🤖';

        const bubble = document.createElement('div');
        bubble.className = 'bubble';

        // Handle markdown-style bolding
        bubble.innerHTML = text.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>').replace(/\n/g, '<br>');

        msgDiv.appendChild(isUser ? bubble : avatar);
        msgDiv.appendChild(isUser ? avatar : bubble);

        messages.appendChild(msgDiv);
        messages.scrollTop = messages.scrollHeight;
    }

    // Function to render recommendation cards
    function addCards(items) {
        if (!items || items.length === 0) return;

        const container = document.createElement('div');
        container.className = 'cards-container';

        items.forEach(item => {
            const card = document.createElement('div');
            card.className = 'card';

            // Random gradient for visual variety based on name
            const hue = Math.abs(item.name.split('').reduce((a, b) => a + b.charCodeAt(0), 0)) % 360;
            const gradient = `linear-gradient(135deg, hsl(${hue}, 70%, 60%), hsl(${hue + 40}, 70%, 40%))`;

            const categories = Array.isArray(item.category) ? item.category : [];
            const tagsHtml = categories.slice(0, 2).map(t => `<span class="tag">${t}</span>`).join('');

            card.innerHTML = `
                <div class="card-image" style="background: ${gradient}">
                    <span style="font-size: 24px;">🎬</span>
                    <div class="match-badge">${item.rating || 'N/A'}</div>
                </div>
                <div class="card-content">
                    <div class="card-title" title="${item.name}">${item.name}</div>
                    <div class="card-desc" title="${item.description}">${item.description || 'No description available for this classic movie.'}</div>
                    <div class="card-tags">${tagsHtml || '<span class="tag">Movie</span>'}</div>
                </div>
            `;
            container.appendChild(card);
        });

        // Add container to the chat flow
        const wrapper = document.createElement('div');
        wrapper.className = 'message bot-message';
        wrapper.style.alignItems = 'flex-start'; // Align top

        const avatar = document.createElement('div');
        avatar.className = 'avatar';
        avatar.textContent = '🤖';

        // Cards sit inside a transparent wrapper next to avatar
        const cardsWrapper = document.createElement('div');
        cardsWrapper.style.overflow = 'hidden';
        cardsWrapper.style.maxWidth = '100%';
        cardsWrapper.appendChild(container);

        wrapper.appendChild(avatar);
        wrapper.appendChild(cardsWrapper);

        messages.appendChild(wrapper);
        messages.scrollTop = messages.scrollHeight;
    }

    async function sendMessage() {
        const text = input.value.trim();
        if (!text) return;

        // Add user message
        addMessage(text, true);
        input.value = '';

        try {
            // Call API
            const response = await fetch('/api/chat', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ message: text })
            });
            const data = await response.json();

            // Add bot text response
            addMessage(data.message);

            // Add cards if recommendations exist
            if (data.type === 'recommendation') {
                const allItems = [data.data.matched, ...data.data.recommendations];
                addCards(allItems);
            }

        } catch (error) {
            console.error(error);
            addMessage("Sorry, I'm having trouble connecting to my brain. 🧠❌");
        }
    }

    sendBtn.addEventListener('click', sendMessage);
    input.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') sendMessage();
    });
});
