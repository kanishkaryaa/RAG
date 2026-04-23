function handleKey(event) {
    if (event.key === "Enter") {
        sendQuery();
    }
}

function addMessage(text, className) {
    const chatBox = document.getElementById("chatBox");

    const msg = document.createElement("div");
    msg.className = `message ${className}`;
    msg.textContent = text;

    chatBox.appendChild(msg);
    chatBox.scrollTop = chatBox.scrollHeight;

    return msg;
}

async function sendQuery() {
    const input = document.getElementById("queryInput");
    const button = document.getElementById("sendBtn");
    const loader = document.getElementById("loader");

    const query = input.value.trim();
    if (!query) return;

    input.value = "";

    addMessage(query, "user");

    const botMsg = addMessage("", "bot");

    loader.style.display = "block";
    button.disabled = true;

    try {
        const res = await fetch(`http://127.0.0.1:8000/query?q=${query}`);
        const reader = res.body.getReader();
        const decoder = new TextDecoder();

        let fullText = "";

        while (true) {
            const { done, value } = await reader.read();
            if (done) break;

            const chunk = decoder.decode(value);
            fullText += chunk;
            botMsg.textContent = fullText;
        }

    } catch (err) {
        botMsg.textContent = "Error: " + err.message;
    }

    loader.style.display = "none";
    button.disabled = false;
}