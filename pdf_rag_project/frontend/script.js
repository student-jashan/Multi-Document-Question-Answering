const API_URL = "http://127.0.0.1:8000";

// =========================
// 📤 Upload File (ALL TYPES)
// =========================
async function uploadFile() {
    const fileInput = document.getElementById("fileInput");
    const file = fileInput.files[0];

    if (!file) {
        alert("Please select a file first!");
        return;
    }

    const formData = new FormData();
    formData.append("file", file);

    addMessage("Uploading file...", "bot");

    try {
        const response = await fetch(`${API_URL}/upload`, {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (response.ok) {
            addMessage(`✅ ${data.message}`, "bot");
        } else {
            addMessage(`❌ ${data.detail}`, "bot");
        }

    } catch (error) {
        addMessage("❌ Upload failed. Check backend.", "bot");
    }
}


// =========================
// ❓ Ask Question
// =========================
async function askQuestion() {
    const input = document.getElementById("question");
    const question = input.value;

    if (!question) return;

    addMessage(question, "user");
    input.value = "";

    try {
        const response = await fetch(`${API_URL}/ask?question=${encodeURIComponent(question)}`);
        const data = await response.json();

        addMessage(data.answer, "bot");

    } catch (error) {
        addMessage("❌ Error getting answer", "bot");
    }
}


// =========================
// 💬 UI Helper
// =========================
function addMessage(text, type) {
    const chatBox = document.getElementById("chatBox");

    const msg = document.createElement("div");
    msg.className = type === "user" ? "user-message" : "bot-message";
    msg.innerText = text;

    chatBox.appendChild(msg);
    chatBox.scrollTop = chatBox.scrollHeight;
}