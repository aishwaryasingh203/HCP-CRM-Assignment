import { useState } from "react";

function App() {
  const [message, setMessage] = useState("");
  const [chatHistory, setChatHistory] = useState([]); // List of messages

  const sendMessage = async () => {
    if (!message.trim()) return;

    // Add user message to UI
    const newUserMsg = { text: message, sender: "user" };
    setChatHistory((prev) => [...prev, newUserMsg]);
    setMessage("");

    try {
      const res = await fetch("http://127.0.0.1:8000/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message }),
      });

      const data = await res.json();
      // Add AI response to UI
      setChatHistory((prev) => [...prev, { text: data.reply, sender: "ai" }]);
    } catch (error) {
      setChatHistory((prev) => [...prev, { text: "Server Error", sender: "ai" }]);
    }
  };

  return (
    <div style={{ maxWidth: "400px", margin: "20px auto", border: "1px solid #ccc", borderRadius: "10px", padding: "10px" }}>
      <h3 style={{ textAlign: "center" }}>HCP Interaction Chat</h3>
      
      {/* Chat Window */}
      <div style={{ height: "300px", overflowY: "auto", borderBottom: "1px solid #eee", marginBottom: "10px", padding: "5px" }}>
        {chatHistory.map((msg, index) => (
          <div key={index} style={{ textAlign: msg.sender === "user" ? "right" : "left", margin: "5px" }}>
            <span style={{ padding: "8px", borderRadius: "10px", background: msg.sender === "user" ? "#007bff" : "#f1f0f0", color: msg.sender === "user" ? "white" : "black", display: "inline-block" }}>
              {msg.text}
            </span>
          </div>
        ))}
      </div>

      {/* Input Area */}
      <div style={{ display: "flex" }}>
        <input
          value={message}
          onChange={(e) => setMessage(e.target.value)}
          placeholder="Type interaction..."
          style={{ flex: 1, padding: "8px" }}
        />
        <button onClick={sendMessage} style={{ marginLeft: "5px" }}>Send</button>
      </div>
    </div>
  );
}

export default App;