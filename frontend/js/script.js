const ws = new WebSocket("ws://localhost:8000/ws/chat");

const chatBox = document.getElementById("chat-box");

ws.onmessage = (event) => {
    const data = JSON.parse(event.data);

    const msg = document.createElement("div");
    msg.textContent = `${data.username}: ${data.message}`;
    chatBox.appendChild(msg);
    chatBox.scrollTop = chatBox.scrollHeight;
};

function sendMessage() {
    const username = document.getElementById("username").value;
    const message = document.getElementById("message").value;

    if (username && message) {
        ws.send(JSON.stringify({
            username: username,
            message: message
        }));

        document.getElementById("message").value = "";
    }
}
