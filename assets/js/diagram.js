// Loads Mermaid when the first diagram is almost on the screen. See layouts/shortcodes/diagram.html.
(() => {
  const diagrams = document.querySelectorAll("pre.diagram");
  const { mermaid, mermaidIntegrity } = document.currentScript.dataset;
  const observer = new IntersectionObserver(
    (entries) => {
      if (!entries.some((entry) => entry.isIntersecting)) return;
      observer.disconnect();
      const script = document.createElement("script");
      script.src = mermaid;
      script.integrity = mermaidIntegrity;
      script.onload = () => {
        // Only now, as Mermaid otherwise also starts by itself, and the two runs leave the diagrams empty.
        diagrams.forEach((diagram) => diagram.classList.add("mermaid"));
        updateMermaidTheme(); // the theme's: draws them in light or dark
      };
      document.head.append(script);
    },
    { rootMargin: "400px" },
  );
  diagrams.forEach((diagram) => observer.observe(diagram));
})();
