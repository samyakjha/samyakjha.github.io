/* Render the math protected by Kramdown, with no CDN requests. */
(function () {
  "use strict";
  function renderMath(root) {
    if (!window.katex || !window.renderMathInElement) return;
    const options = {
      throwOnError: false,
      trust: false,
      output: "htmlAndMathml",
      macros: {
        "\\Tr": "\\operatorname{Tr}",
        "\\id": "\\operatorname{id}",
        "\\ket": "\\lvert #1\\rangle",
        "\\bra": "\\langle #1\\rvert",
        "\\norm": "\\left\\lVert #1\\right\\rVert"
      }
    };
    // Compatibility with the older Kramdown MathJax output.
    root.querySelectorAll('script[type^="math/tex"]').forEach(function (script) {
      const display = script.type.indexOf("mode=display") !== -1;
      const target = document.createElement(display ? "div" : "span");
      script.replaceWith(target);
      window.katex.render(script.textContent, target, Object.assign({}, options, { displayMode: display }));
    });
    // Current Kramdown output protects TeX and emits these delimiters.
    window.renderMathInElement(root, Object.assign({}, options, {
      delimiters: [
        { left: "\\[", right: "\\]", display: true },
        { left: "\\(", right: "\\)", display: false }
      ],
      ignoredClasses: ["katex", "katex-display", "no-math"]
    }));
  }
  window.renderQITMath = renderMath;
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", function () { renderMath(document.querySelector("main") || document.body); });
  } else {
    renderMath(document.querySelector("main") || document.body);
  }
}());

