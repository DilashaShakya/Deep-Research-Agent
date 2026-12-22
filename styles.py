EXAMPLES = [
    "Most popular AI Agent frameworks in 2026",
    "Most commercially successful Agentic AI implementations in 2026",
    "Celebrities who don't like cheese",
]

HEAD = """
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600&display=swap" rel="stylesheet">
<meta name="color-scheme" content="dark">
"""

HEADER_HTML = """
<div class="dr-hero">
    <div class="dr-mark" aria-hidden="true">
        <span></span><span></span><span></span><span></span>
    </div>
    <div class="dr-titles">
        <p class="dr-kicker">Service</p>
        <h1>Deep Research</h1>
        <p class="dr-lede">Ask a question. A small team of agents plans, searches, writes, and sends you the brief.</p>
    </div>
</div>
"""

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600&display=swap');

:root {
    --dr-bg: #0d0d0d;
    --dr-surface: #141414;
    --dr-surface-2: #1c1c1c;
    --dr-ink: #ffffff;
    --dr-muted: #8f8f8f;
    --dr-line: #272727;
    --dr-accent: #8a05ff;
    --dr-accent-deep: #48008c;
    --dr-green: #00db7c;
    --dr-sans: "Inter", "Segoe UI", sans-serif;
    --dr-display: "Space Grotesk", "Inter", sans-serif;
}

.gradio-container {
    max-width: 1040px !important;
    width: min(1040px, 92vw) !important;
    margin: 0 auto !important;
    padding: 2.4rem 1.5rem 4rem !important;
    background: transparent !important;
    color: var(--dr-ink) !important;
    font-family: var(--dr-sans) !important;
}

html, body, gradio-app, .gradio-container, .main, .wrap, .contain {
    background: var(--dr-bg) !important;
    color: var(--dr-ink) !important;
    min-height: 100%;
}

body::before {
    content: "";
    position: fixed;
    inset: 0;
    pointer-events: none;
    z-index: 0;
    background:
        radial-gradient(900px 420px at 8% -10%, rgba(72, 0, 140, 0.45) 0%, transparent 55%),
        radial-gradient(700px 360px at 100% 0%, rgba(138, 5, 255, 0.18) 0%, transparent 50%),
        var(--dr-bg);
}

.gradio-container { position: relative; z-index: 1; }

.gradio-container * {
    font-family: var(--dr-sans) !important;
}

.block, .form, .panel, .prose, .tabs, .tabitem {
    background: transparent !important;
    border-color: var(--dr-line) !important;
    box-shadow: none !important;
}

/* Entrance */
.dr-hero,
.dr-query-row,
.dr-examples-label,
#dr-examples {
    animation: drRise 0.55s ease both;
}
.dr-query-row { animation-delay: 0.06s; }
.dr-examples-label { animation-delay: 0.12s; }
#dr-examples { animation-delay: 0.16s; }

@keyframes drRise {
    from { opacity: 0; transform: translateY(8px); }
    to { opacity: 1; transform: none; }
}

/* Header */
.dr-hero {
    display: grid;
    grid-template-columns: auto 1fr;
    gap: 1.15rem;
    align-items: start;
    margin-bottom: 2.2rem;
}

.dr-mark {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 4px;
    width: 36px;
    height: 36px;
    margin-top: 0.45rem;
}

.dr-mark span {
    border-radius: 3px;
    background: #272727;
}
.dr-mark span:nth-child(1) { background: var(--dr-accent); }
.dr-mark span:nth-child(4) { background: #3a3a3a; }

.dr-kicker {
    margin: 0 0 0.4rem !important;
    font-size: 0.72rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.16em !important;
    text-transform: uppercase !important;
    color: var(--dr-accent) !important;
}

.dr-titles h1 {
    font-family: var(--dr-display) !important;
    font-size: clamp(2.2rem, 5vw, 3.15rem) !important;
    font-weight: 500 !important;
    letter-spacing: -0.04em !important;
    line-height: 1.02 !important;
    margin: 0 !important;
    color: var(--dr-ink) !important;
    text-transform: none !important;
}

.dr-lede {
    max-width: 38rem;
    margin: 0.75rem 0 0 !important;
    color: var(--dr-muted) !important;
    font-size: 1rem !important;
    line-height: 1.55 !important;
    font-weight: 400 !important;
}

/* Search row */
.dr-query-row {
    gap: 0.65rem !important;
    align-items: center !important;
    background: var(--dr-surface);
    border: 1px solid var(--dr-line);
    border-radius: 10px;
    padding: 0.4rem 0.45rem;
}

#dr-query, #dr-query > div, #dr-query .wrap, #dr-query .form, #dr-query .block {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    padding: 0 !important;
}

#dr-query textarea, #dr-query input {
    background: transparent !important;
    color: var(--dr-ink) !important;
    border: none !important;
    box-shadow: none !important;
    padding: 0.85rem 1rem !important;
    font-size: 1.02rem !important;
    line-height: 1.45 !important;
    min-height: 48px !important;
    resize: none !important;
}

#dr-query textarea:focus, #dr-query input:focus {
    outline: none !important;
    box-shadow: none !important;
}

#dr-query .show-clear, #dr-query button[aria-label="Clear"], #dr-query .clear-text {
    display: none !important;
}

#dr-query textarea::placeholder, #dr-query input::placeholder {
    color: #6b6b6b !important;
}

#dr-run {
    background: var(--dr-accent) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    font-size: 0.9rem !important;
    letter-spacing: 0.01em !important;
    text-transform: none !important;
    min-width: 132px !important;
    height: 44px !important;
    max-height: 44px !important;
    align-self: center !important;
    flex: 0 0 auto !important;
    padding: 0 1.15rem !important;
    box-shadow: none !important;
    transition: background 0.16s ease, transform 0.16s ease !important;
}

#dr-run:hover {
    background: #9b52fb !important;
    color: #fff !important;
    transform: none;
}

#dr-run:active { transform: translateY(1px) !important; }

/* Examples */
.dr-examples-label {
    margin: 1.5rem 0 0.75rem !important;
    color: #6b6b6b;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.12em;
    text-transform: uppercase;
}

#dr-examples, #dr-examples > div, #dr-examples .wrap, #dr-examples .block {
    background: transparent !important;
    border: none !important;
    padding: 0 !important;
    box-shadow: none !important;
}

#dr-examples label, #dr-examples .label-wrap {
    display: none !important;
}

#dr-examples table {
    border: none !important;
    background: transparent !important;
    width: 100% !important;
}

#dr-examples thead { display: none !important; }

#dr-examples tr {
    display: flex !important;
    flex-wrap: wrap !important;
    gap: 8px !important;
    background: transparent !important;
    border: none !important;
}

#dr-examples td, #dr-examples button {
    background: var(--dr-surface) !important;
    border: 1px solid var(--dr-line) !important;
    border-radius: 8px !important;
    color: #e3e3e3 !important;
    padding: 0.5rem 0.9rem !important;
    font-size: 0.84rem !important;
    margin: 0 !important;
    width: auto !important;
    cursor: pointer !important;
    box-shadow: none !important;
    text-align: left !important;
    white-space: nowrap !important;
    transition: border-color 0.16s ease, background 0.16s ease, color 0.16s ease !important;
}

#dr-examples td:hover, #dr-examples button:hover {
    background: #1c1c1c !important;
    border-color: var(--dr-accent) !important;
    color: #fff !important;
    transform: none;
}

/* Report: one card only */
#dr-report {
    margin-top: 1.75rem !important;
    padding: 1.6rem 1.85rem !important;
    background: var(--dr-surface) !important;
    border: 1px solid var(--dr-line) !important;
    border-radius: 10px !important;
    box-shadow: none !important;
    color: var(--dr-ink) !important;
    overflow: visible !important;
    min-height: 0;
}

#dr-report > div,
#dr-report .wrap,
#dr-report .prose,
#dr-report .md,
#dr-report .output {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    padding: 0 !important;
    margin: 0 !important;
    border-radius: 0 !important;
    overflow: visible !important;
    min-height: 0 !important;
    height: auto !important;
    color: var(--dr-ink) !important;
}

#dr-report .icon-button,
#dr-report button,
#dr-report .copy-button,
#dr-report .toolbar {
    display: none !important;
}

#dr-report h1, #dr-report h2, #dr-report h3 {
    font-family: var(--dr-display) !important;
    color: var(--dr-ink) !important;
    letter-spacing: -0.03em;
}

#dr-report h1 {
    font-size: 1.65rem;
    font-weight: 500;
    margin: 0 0 1rem;
    padding-bottom: 0.75rem;
    border-bottom: 1px solid var(--dr-line);
}

#dr-report h2 {
    font-size: 1.18rem;
    font-weight: 500;
    margin-top: 1.55rem;
}

#dr-report h3 {
    font-size: 1.02rem;
    font-weight: 500;
    margin-top: 1.25rem;
}

#dr-report p, #dr-report li {
    color: #c8c8c8;
    line-height: 1.7;
}

#dr-report a {
    color: var(--dr-accent);
    text-decoration: none;
}

#dr-report a:hover { color: #c29eff; text-decoration: underline; text-underline-offset: 3px; }

#dr-report code {
    background: #1c1c1c;
    border: 1px solid var(--dr-line);
    color: #e3e3e3;
    padding: 0.08rem 0.35rem;
    border-radius: 4px;
    font-size: 0.9em;
}

#dr-report pre {
    background: #111;
    border: 1px solid var(--dr-line);
    border-radius: 8px;
    padding: 1rem 1.1rem;
}

#dr-report blockquote {
    border-left: 2px solid var(--dr-accent) !important;
    background: #1c1c1c;
    margin: 1rem 0;
    padding: 0.8rem 1rem;
    border-radius: 0 8px 8px 0;
    color: #c8c8c8;
}

#dr-report table {
    border-collapse: collapse;
    width: 100%;
}

#dr-report th, #dr-report td {
    border-bottom: 1px solid var(--dr-line);
    padding: 0.5rem 0.65rem;
    text-align: left;
}

#dr-report th {
    color: var(--dr-accent);
    font-weight: 600;
}

footer { display: none !important; }

@media (max-width: 700px) {
    .gradio-container { padding: 1.4rem 1rem 2.5rem !important; width: 100% !important; }
    .dr-hero { grid-template-columns: 1fr; gap: 0.7rem; }
    .dr-query-row { flex-direction: column !important; padding: 0.7rem; }
    #dr-run { width: 100% !important; max-height: none !important; }
}
"""

JS = """
() => {
    const focus = () => {
        const el = document.querySelector("#dr-query textarea, #dr-query input");
        if (el) { el.focus(); return true; }
        return false;
    };
    if (!focus()) {
        let tries = 0;
        const i = setInterval(() => {
            if (focus() || ++tries > 20) clearInterval(i);
        }, 100);
    }
}
"""
