async function translateText() {
    let text = document.getElementById("inputText").value;
    let source = document.getElementById("sourceLang").value;
    let target = document.getElementById("targetLang").value;

    let url = `https://api.mymemory.translated.net/get?q=${text}&langpair=${source}|${target}`;

    let response = await fetch(url);
    let data = await response.json();

    document.getElementById("outputText").value = data.responseData.translatedText;
}

// Copy text
function copyText() {
    let output = document.getElementById("outputText");
    output.select();
    document.execCommand("copy");
    alert("Copied!");
}

// Text-to-Speech
function speakText() {
    let text = document.getElementById("outputText").value;
    let speech = new SpeechSynthesisUtterance(text);
    speech.lang = document.getElementById("targetLang").value;
    window.speechSynthesis.speak(speech);
}