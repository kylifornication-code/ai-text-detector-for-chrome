chrome.runtime.onInstalled.addListener(() => {
  chrome.contextMenus.create({
    id: "check_ai_content",
    title: "Check AI Likelihood",
    contexts: ["selection"]
  });
});

chrome.contextMenus.onClicked.addListener(async (info, tab) => {
  if (info.menuItemId === "check_ai_content") {
    const selectedText = info.selectionText;

    const response = await fetch("http://localhost:8000/analyze", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text: selectedText })
    });

    const result = await response.json();

    chrome.scripting.executeScript({
      target: { tabId: tab.id },
      func: (msg) => alert(msg),
      args: [`AI Likelihood: ${result.confidence}\n\nReason:\n${result.reason}`]
    });
  }
});
