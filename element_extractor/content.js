console.log("✅ content.js loaded");

(function () {
  // 🔹 Tooltip banate hain
  const infoBox = document.createElement("div");
  infoBox.style.position = "fixed";
  infoBox.style.background = "black";
  infoBox.style.color = "white";
  infoBox.style.padding = "2px 6px";
  infoBox.style.borderRadius = "4px";
  infoBox.style.fontSize = "12px";
  infoBox.style.zIndex = "999999";
  document.body.appendChild(infoBox);

  let last = null;

  // 🔹 Hover par highlight
  document.addEventListener("mousemove", (e) => {
    const el = e.target;
    if (last && last !== el) {
      last.style.outline = "";
    }
    el.style.outline = "2px solid red";
    last = el;

    infoBox.textContent = `<${el.tagName.toLowerCase()} class="${el.className}">`;
    infoBox.style.left = e.pageX + 10 + "px";
    infoBox.style.top = e.pageY + 10 + "px";
  });

  // 🔹 Click par HTML + CSS bhejna
  document.addEventListener("click", (e) => {
    e.preventDefault();
    e.stopPropagation();

    const el = e.target;
    const html = el.outerHTML;

    // Computed CSS nikalna
    const css = window.getComputedStyle(el);
    let cssText = "";
    for (let i = 0; i < css.length; i++) {
      const prop = css[i];
      cssText += `${prop}: ${css.getPropertyValue(prop)};\n`;
    }

    // Data bhejna background.js ko
    chrome.runtime.sendMessage({ html: html, css: cssText });

    alert("✅ Element captured! Files will be downloaded.");
  });
})();
