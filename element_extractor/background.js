chrome.runtime.onInstalled.addListener(() => {
  console.log("✅ Background running...");
});

chrome.runtime.onMessage.addListener(async (message, sender, sendResponse) => {
  console.log("📩 Message received:", message);

  if (message.html && message.css) {
    try {
      // 🔹 HTML को Blob से Data URL में बदलो
      const htmlBlob = new Blob([message.html], { type: "text/html" });
      const htmlUrl = await blobToDataUrl(htmlBlob);
      await chrome.downloads.download({
        url: htmlUrl,
        filename: "element.html"
      });

      // 🔹 CSS को Blob से Data URL में बदलो
      const cssBlob = new Blob([message.css], { type: "text/css" });
      const cssUrl = await blobToDataUrl(cssBlob);
      await chrome.downloads.download({
        url: cssUrl,
        filename: "element.css"
      });

      console.log("📦 Files sent for download");
      sendResponse({ success: true });
    } catch (error) {
      console.error("❌ Error:", error);
      sendResponse({ success: false, error: error.message });
    }
  } else {
    console.warn("⚠️ No HTML/CSS received");
    sendResponse({ success: false, error: "No HTML/CSS received" });
  }

  // async response के लिए true लौटाओ
  return true;
});

// 🔹 Helper function: Blob को Data URL में बदलने के लिए
function blobToDataUrl(blob) {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onload = () => resolve(reader.result);
    reader.onerror = reject;
    reader.readAsDataURL(blob);
  });
}
 