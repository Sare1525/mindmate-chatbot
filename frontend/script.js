async function sendMessage() {
  const input = document.getElementById("userInput").value;
  const chatbox = document.getElementById("chatbox");
  chatbox.innerHTML += `<div>User: ${input}</div>`;
  const response = await fetch("http://your-ec2-ip:5000/chat", {
    method: "POST",
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({message: input})
  });
  const data = await response.json();
  chatbox.innerHTML += `<div>Bot: ${data.reply}</div>`;
}