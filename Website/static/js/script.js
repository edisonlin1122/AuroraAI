// JavaScript to handle messages
const sendButton = document.getElementById('sendButton');
const messageInput = document.getElementById('messageInput');
const messageList = document.getElementById('messageList');

// Auto-scrolling - Steven
const chatWindow = document.getElementById("chatWindow"); 

// Notifies users Aurora is responding - Steven
const typingIndicator = document.getElementById("typingIndicator");

sendButton.addEventListener('click', sendMessage);
messageInput.addEventListener('keypress', (event) => {
    if (event.key === 'Enter') {
        sendMessage();
    }
});

// Notifies users Aurora is responding - Steven
function typeMessage(element, text, delay = 25) { 
    let i = 0; 
    element.innerHTML = ""; 
   
    function typing() { 
      if (i < text.length) { 
        element.innerHTML += text.charAt(i); 
        autoScroll(); 
        i++; 
        setTimeout(typing, delay); 
      } 
    } 
    typing(); 
} 

// Auto scroll - Steven
function autoScroll() { 
    chatWindow.scrollTo({ 
      top: chatWindow.scrollHeight, 
      behavior: "smooth", 
    }); 
} 

async function sendMessage() {
    const messageText = messageInput.value.trim();
    if (messageText === '') return;

    // Display the user's message
    const messageItem = document.createElement('li');
    messageItem.textContent = `User: ${messageText}`;
    messageItem.classList.add('highlighted', 'user-message');
    messageList.appendChild(messageItem)

    autoScroll(); // Scroll after adding the user message

    messageInput.value = '';
    messageInput.focus();

    // Send message to Flask backend
    try {
        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({ message: messageText }),
        });

        const data = await response.json();

        // Show the typing indicator
        typingIndicator.style.display = "inline-block"; 

        // Auto scroll
        autoScroll();

        // Simulate Aurora's response after a delay
        setTimeout(() => { 
            typingIndicator.style.display = "none"; 

            // Create and display AI message
            const aiMessage = document.createElement('li');
            aiMessage.textContent = `Aurora: ${data.response}`; // Use response from backend
            aiMessage.classList.add('highlighted', 'ai-message');
            messageList.appendChild(aiMessage);

            // play TTS audio 
            if (data.audio_url) {
                const audio = new Audio(data.audio_url);
                audio.play();
            } 

            // Simulate typing effect for Aurora's response
            typeMessage(aiMessage, `Aurora: ${data.response}`, 25);  // Using backend response here

            // Auto scroll
            setTimeout(autoScroll, 500); 
        }, 800); 

    } catch (error) {
        console.error("Error: ", error);
    }
}

// Show a notification after form submission
function showNotification(event) {
    event.preventDefault();

    alert("Your message has been successfully submitted! Thank you!");

    document.getElementById("name").value = '';
    document.getElementById("email").value = '';
    document.getElementById("message").value = '';
}
