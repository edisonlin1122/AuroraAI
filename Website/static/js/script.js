// JavaScript to handle messages
const sendButton = document.getElementById('sendButton');
const messageInput = document.getElementById('messageInput');
const messageList = document.getElementById('messageList');

sendButton.addEventListener('click', sendMessage);
messageInput.addEventListener('keypress', (event) => {
    if (event.key === 'Enter') {
        sendMessage();
    }
});

async function sendMessage() {
    const messageText = messageInput.value.trim();
    if (messageText === '') return;

    const messageItem = document.createElement('li');
    messageItem.textContent = `User: ${messageText}`;
    messageItem.classList.add('highlighted', 'user-message');
    messageList.appendChild(messageItem);

    messageInput.value = '';
    messageInput.focus();

    // send message to Flask backend
    try {
        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({ message: messageText }),
        });

        const data = await response.json();

        //Display AI response
        const aiMessage = document.createElement('li');
        aiMessage.textContent = `Aurora: ${data.response}`;
        aiMessage.classList.add('highlighted', 'ai-message');
        messageList.appendChild(aiMessage);

        // play TTS audio 
        if (data.audio_url) {
            const audio = new Audio(data.audio_url);
            audio.play();
        } 

        // auto-scroll chat window
        const chatWindow = document.getElementById('chatWindow');
        chatWindow.scrollTop = chatWindow.scrollHeight;

    } catch (error) {
        console.error("Error: ",error);
    }

    // Allows for scrolling
    const chatWindow = document.getElementById('chatWindow');
    chatWindow.scrollTop = chatWindow.scrollHeight;

}

//show a notifaction after form submission
function showNotification(event) {
    event.preventDefault();

    alert("Your message has been successfully submitted! Thank you!")

    document.getElementById("name").value='';
    document.getElementById("email").value='';
    document.getElementById("message").value='';

}

