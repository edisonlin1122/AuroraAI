// For character selection - Candy Chan
function changeCharacter(filename, buttonElement) {
  const mascots = document.getElementById('mascots');
  const buttons = document.querySelectorAll('.character-button');

  // Updates chaarcter's image sourcee
  mascots.src = "../static/images/" + filename;

  // Triggers spin animation on selected flower character button
  const buttonImage = buttonElement.querySelector('img');
  if (buttonImage) {
    buttonImage.classList.add('spin');
    buttonImage.addEventListener('animationend', () => {
    buttonImage.classList.remove('spin');
    }, { once: true });
  }

  // Mascot resizing for chibi character to maintain appareance
  if (filename === 'float.gif') {
    mascots.style.maxWidth = '500px';
    mascots.style.bottom = '200px';
  } else {
    mascots.style.maxWidth = '750px';
    mascots.style.bottom = '0';
  }

  // Hover changes per selection
  mascots.onmouseenter = () => {
  if (filename === 'blink.gif') {
    // For default character
    mascots.src = "../static/images/smile.gif";
  } else if (filename === 'float.gif') {
    // For chibi character
    mascots.src = "../static/images/smilechibi.gif";
  }
};

// Returns mascot image when hover ends
mascots.onmouseleave = () => {
  mascots.src = "../static/images/" + filename;
};

  // Highlight selected button
  buttons.forEach(btn => btn.classList.remove('selected'));
  buttonElement.classList.add('selected');
}