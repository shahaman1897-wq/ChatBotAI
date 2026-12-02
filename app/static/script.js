
const userInput = document.getElementById("userInput");
const sendBtn = document.getElementById("sendBtn");
const messages = document.getElementById("messages");
const welcome = document.getElementById("welcome");
const newChat = document.getElementById("newChat");
const history = document.getElementById("history");

let sessionId = crypto.randomUUID();
let isLoading = false;

let chatHistory = [];

function addMessage(text, sender) {
    const message = document.createElement("div");
    message.className = `message ${sender}`;

    if (sender === "ai") {
        const icon = document.createElement("div");
        icon.className = "message-icon";
        icon.textContent = "✦";
        message.appendChild(icon);
    }

    const content = document.createElement("div");
    content.className = "message-content";
    content.textContent = text;

    message.appendChild(content);
    messages.appendChild(message);

    document.getElementById("chatArea").scrollTop =
        document.getElementById("chatArea").scrollHeight;

    return message;
}

function updateHistory(text) {
    const empty = history.querySelector(".history-empty");
    if (empty) empty.remove();

    const item = document.createElement("button");
    item.className = "history-item";
    item.textContent = text.slice(0, 28);

    history.prepend(item);
}

async function sendMessage(text = null) {

    const message = (text || userInput.value).trim();

    if (!message || isLoading) return;

    welcome.style.display = "none";

    userInput.value = "";
    userInput.style.height = "auto";

    isLoading = true;
    sendBtn.disabled = true;

    addMessage(message, "user");

    const typing = addMessage("Thinking...", "ai");
    typing.querySelector(".message-content").classList.add("typing");

    try {

        const response = await fetch("/api/chat", {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                session_id: sessionId,
                message: message
            })
        });

        const data = await response.json();

        typing.remove();

        if (!response.ok) {
            throw new Error(data.detail || "Something went wrong");
        }

        addMessage(data.response, "ai");

        if (chatHistory.length === 0) {
            updateHistory(message);
        }

        chatHistory.push({
            user: message,
            ai: data.response
        });

    } catch (error) {

        typing.remove();

        addMessage(
            "Sorry, " + error.message,
            "ai"
        );

    } finally {

        isLoading = false;
        sendBtn.disabled = false;
        userInput.focus();

    }
}

sendBtn.addEventListener("click", () => sendMessage());

userInput.addEventListener("keydown", (event) => {

    if (event.key === "Enter" && !event.shiftKey) {
        event.preventDefault();
        sendMessage();
    }

});

userInput.addEventListener("input", () => {

    userInput.style.height = "auto";

    userInput.style.height =
        Math.min(userInput.scrollHeight, 140) + "px";

});

document.querySelectorAll(".suggestion").forEach(button => {

    button.addEventListener("click", () => {
        sendMessage(button.dataset.prompt);
    });

});

newChat.addEventListener("click", async () => {

    if (isLoading) return;

    const oldSession = sessionId;

    sessionId = crypto.randomUUID();

    messages.innerHTML = "";
    welcome.style.display = "block";

    chatHistory = [];

    try {
        await fetch(`/api/chat/${oldSession}`, {
            method: "DELETE"
        });
    } catch (error) {
        console.error("Unable to clear previous session", error);
    }

});
