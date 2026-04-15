function now() {
  return new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
}

function formatBotText(text) {
  return text
    .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
    .replace(/\n/g, '<br>');
}

function autoResize(el) {
  el.style.height = 'auto';
  el.style.height = Math.min(el.scrollHeight, 120) + 'px';
}

const chatBox = document.getElementById('chat-box');
const input   = document.getElementById('user-input');
const sendBtn = document.getElementById('sendBtn');
const chips   = document.querySelectorAll('.chip');
const navBtns = document.querySelectorAll('.nav-btn');

function showWelcome() {
  const card = document.createElement('div');
  card.className = 'welcome-card';
  card.innerHTML = `
    <div class="welcome-emoji">🎓</div>
    <h2>Hey there, Scholar!</h2>
    <p>I'm your 24/7 college support assistant. Ask me about exams, attendance, fees, hostel, placements, scholarships, and anything else college-related.</p>
  `;
  chatBox.appendChild(card);
}
showWelcome();

function appendMsg(text, role) {
  const row = document.createElement('div');
  row.className = `msg-row ${role}`;

  const avatar = document.createElement('div');
  avatar.className = 'msg-avatar';
  avatar.textContent = role === 'user' ? '🧑' : '🤖';

  const col = document.createElement('div');
  col.style.display = 'flex';
  col.style.flexDirection = 'column';
  col.style.gap = '2px';
  col.style.alignItems = role === 'user' ? 'flex-end' : 'flex-start';

  const bubble = document.createElement('div');
  bubble.className = 'msg-bubble';

  const time = document.createElement('div');
  time.className = 'msg-time';
  time.textContent = now();

  if (role === 'bot') {
    bubble.innerHTML = formatBotText(text);
  } else {
    bubble.textContent = text;
  }

  col.appendChild(bubble);
  col.appendChild(time);
  row.appendChild(avatar);
  row.appendChild(col);
  chatBox.appendChild(row);
  chatBox.scrollTop = chatBox.scrollHeight;
  return bubble;
}

function showTyping() {
  const row = document.createElement('div');
  row.className = 'msg-row bot';
  row.id = 'typing-row';

  const avatar = document.createElement('div');
  avatar.className = 'msg-avatar';
  avatar.textContent = '🤖';

  const bubble = document.createElement('div');
  bubble.className = 'msg-bubble';
  bubble.innerHTML = '<div class="typing-dots"><span></span><span></span><span></span></div>';

  row.appendChild(avatar);
  row.appendChild(bubble);
  chatBox.appendChild(row);
  chatBox.scrollTop = chatBox.scrollHeight;
}

function removeTyping() {
  const el = document.getElementById('typing-row');
  if (el) el.remove();
}

function typeText(bubble, html, speed = 12) {
  const plain = html.replace(/<[^>]+>/g, '');
  let i = 0;
  bubble.innerHTML = '';
  function tick() {
    if (i < plain.length) {
      bubble.innerHTML = formatBotText(plain.slice(0, ++i));
      chatBox.scrollTop = chatBox.scrollHeight;
      setTimeout(tick, speed);
    }
  }
  tick();
}

let suggestionsHidden = false;
function hideSuggestions() {
  if (!suggestionsHidden) {
    document.getElementById('suggestions').style.display = 'none';
    suggestionsHidden = true;
  }
}

async function sendMessage(text) {
  text = (text || input.value).trim();
  if (!text) return;

  hideSuggestions();

  // Remove welcome card on first send
  const wc = chatBox.querySelector('.welcome-card');
  if (wc) wc.remove();

  appendMsg(text, 'user');
  input.value = '';
  autoResize(input);
  sendBtn.disabled = true;

  showTyping();

  try {
    const res = await fetch('/chat', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ text })
    });
    const data = await res.json();
    removeTyping();
    const bubble = appendMsg('', 'bot');
    typeText(bubble, data.response);
  } catch (e) {
    removeTyping();
    appendMsg('⚠️ Sorry, something went wrong. Please try again.', 'bot');
  } finally {
    sendBtn.disabled = false;
    input.focus();
  }
}

sendBtn.addEventListener('click', () => sendMessage());

input.addEventListener('keydown', e => {
  if (e.key === 'Enter' && !e.shiftKey) {
    e.preventDefault();
    sendMessage();
  }
});

input.addEventListener('input', () => autoResize(input));

chips.forEach(c => c.addEventListener('click', () => sendMessage(c.dataset.q)));
navBtns.forEach(b => b.addEventListener('click', () => sendMessage(b.dataset.q)));

document.getElementById('clearBtn').addEventListener('click', () => {
  chatBox.innerHTML = '';
  suggestionsHidden = false;
  document.getElementById('suggestions').style.display = 'flex';
  showWelcome();
});
