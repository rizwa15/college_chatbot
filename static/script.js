const chatArea = document.getElementById("chat-area");
const sendBtn = document.getElementById("sendBtn");
const messageInput = document.getElementById("message");
const typingIndicator = document.getElementById("typingIndicator");

// Helper to append message
function appendMessage(who, text) {
  const wrapper = document.createElement("div");
  wrapper.classList.add("msg", who === "user" ? "user" : "bot");

  const avatar = document.createElement("div");
  avatar.classList.add("avatar");
  avatar.innerText = who === "user" ? "Y" : "A";

  const bubbleWrap = document.createElement("div");
  bubbleWrap.classList.add("bubble");

  bubbleWrap.innerHTML = text;

  const time = document.createElement("div");
  time.classList.add("time");
  const now = new Date();
  time.innerText = now.toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'});

  wrapper.appendChild(avatar);
  wrapper.appendChild(bubbleWrap);
  wrapper.appendChild(time);

  chatArea.appendChild(wrapper);
  chatArea.scrollTop = chatArea.scrollHeight;
}

// Send message to backend
async function sendMessage() {
  const text = messageInput.value.trim();
  if (!text) return;
  appendMessage("user", text);
  messageInput.value = "";
  typingIndicator.style.display = "block";

  try {
    const res = await fetch("/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: text })
    });
    const data = await res.json();
    const reply = data.reply || "Sorry, I couldn't process that.";
    // small artificial delay to make chat feel natural
    setTimeout(() => {
      typingIndicator.style.display = "none";
      appendMessage("bot", reply);
    }, 600);
  } catch (err) {
    typingIndicator.style.display = "none";
    appendMessage("bot", "There was an error contacting the server. Try again.");
    console.error(err);
  }
}

sendBtn.addEventListener("click", sendMessage);
messageInput.addEventListener("keydown", function(e) {
  if (e.key === "Enter") {
    e.preventDefault();
    sendMessage();
  }
});
