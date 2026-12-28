const textInput = document.getElementById("source-text");
const summarizeButton = document.getElementById("summarize-button");
const buttonLabel = document.getElementById("button-label");
const message = document.getElementById("message");
const result = document.getElementById("result");
const summaryText = document.getElementById("summary-text");
const charCount = document.getElementById("char-count");
const copyButton = document.getElementById("copy-button");

textInput.addEventListener("input", () => {
  charCount.textContent = `${textInput.value.length.toLocaleString("pt-BR")} / 20.000 caracteres`;
});

summarizeButton.addEventListener("click", async () => {
  const text = textInput.value.trim();

  message.textContent = "";
  result.hidden = true;

  if (!text) {
    message.textContent = "Digite ou cole um texto antes de continuar.";
    textInput.focus();
    return;
  }

  summarizeButton.disabled = true;
  buttonLabel.textContent = "Resumindo...";

  try {
    const response = await fetch("/summarize", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text })
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.detail || "Não foi possível resumir o texto.");
    }

    summaryText.textContent = data.summary;
    result.hidden = false;
  } catch (error) {
    message.textContent = error.message || "Erro de conexão. Tente novamente.";
  } finally {
    summarizeButton.disabled = false;
    buttonLabel.textContent = "Resumir texto";
  }
});

copyButton.addEventListener("click", async () => {
  try {
    await navigator.clipboard.writeText(summaryText.textContent);
    copyButton.textContent = "Copiado!";
    setTimeout(() => { copyButton.textContent = "Copiar"; }, 1600);
  } catch {
    copyButton.textContent = "Não foi possível copiar";
  }
});
