EXAMPLES = [
    "Most popular AI Agent frameworks in 2026",
    "Most commercially successful Agentic AI implementations in 2026",
    "Celebrities who don't like cheese",
]

HEAD = """
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Outfit:wght@300;400;500;600&display=swap" rel="stylesheet">
<meta name="color-scheme" content="light">
"""

HEADER_HTML = """
<div class="dr-hero">
    <div class="dr-titles">
        <p class="dr-kicker">Deep Research</p>
        <h1>Your fastest path<br>to a brief.</h1>
        <p class="dr-lede">Ask a question. Agents plan, search, write, and email the report.</p>
    </div>
    <div class="dr-cells" aria-hidden="true">
        <div class="dr-cell">
            <span class="dr-dot"></span>
            <p class="dr-cell-k">Planner</p>
            <p class="dr-cell-v">Available</p>
        </div>
        <div class="dr-cell">
            <span class="dr-dot"></span>
            <p class="dr-cell-k">Search</p>
            <p class="dr-cell-v">Available</p>
        </div>
        <div class="dr-cell">
            <span class="dr-dot"></span>
            <p class="dr-cell-k">Writer</p>
            <p class="dr-cell-v">Available</p>
        </div>
        <div class="dr-cell">
            <span class="dr-dot"></span>
            <p class="dr-cell-k">Email</p>
            <p class="dr-cell-v">Available</p>
        </div>
    </div>
</div>
"""

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Outfit:wght@300;400;500;600&display=swap');

:root {
    --dr-bg: #ffffff;
    --dr-surface: #ffffff;
    --dr-ink: #0d0d0d;
    --dr-muted: #6b6b6b;
    --dr-line: #e3e3e3;
    --dr-accent: #8a05ff;
    --dr-green: #00db7c;
    --dr-sans: "Inter", "Segoe UI", sans-serif;
    --dr-display: "Outfit", "Inter", sans-serif;
}

.gradio-container {
    max-width: 1080px !important;
    width: min(1080px, 92vw) !important;
    margin: 0 auto !important;
    padding: 2.2rem 1.4rem 4rem !important;
    background: transparent !important;
    color: var(--dr-ink) !important;
    font-family: var(--dr-sans) !important;
}

html, body, gradio-app, .gradio-container, .main, .wrap, .contain {
    background: var(--dr-bg) !important;
    color: var(--dr-ink) !important;
    min-height: 100%;
}

.gradio-container * {
    font-family: var(--dr-sans) !important;
}

.block, .form, .panel, .prose, .tabs, .tabitem {
    background: transparent !important;
    border-color: var(--dr-line) !important;
    box-shadow: none !important;
}

.dr-hero,
.dr-query-row,
#dr-examples-panel {
    animation: drRise 0.5s ease both;
}
.dr-query-row { animation-delay: 0.05s; }
#dr-examples-panel { animation-delay: 0.1s; }

@keyframes drRise {
    from { opacity: 0; transform: translateY(8px); }
    to { opacity: 1; transform: none; }
}

.dr-hero {
    display: grid;
    grid-template-columns: 1.15fr 0.85fr;
    gap: 2.2rem;
    align-items: start;
    margin-bottom: 2.2rem;
}

.dr-kicker {
    margin: 0 0 0.85rem !important;
    font-size: 0.72rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.14em !important;
    text-transform: uppercase !important;
    color: var(--dr-accent) !important;
}

.dr-titles h1 {
    font-family: var(--dr-display) !important;
    font-size: clamp(2.4rem, 5.4vw, 3.6rem) !important;
    font-weight: 300 !important;
    letter-spacing: -0.045em !important;
    line-height: 1.02 !important;
    margin: 0 !important;
    color: var(--dr-ink) !important;
    text-transform: none !important;
}

.dr-lede {
    max-width: 28rem;
    margin: 1rem 0 0 !important;
    color: var(--dr-muted) !important;
    font-size: 1.02rem !important;
    line-height: 1.55 !important;
}

.dr-cells {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
}

.dr-cell {
    background: #fff;
    border: 1px solid var(--dr-line);
    border-radius: 6px;
    padding: 0.9rem 0.95rem 0.85rem;
    min-height: 88px;
}

.dr-dot {
    display: inline-block;
    width: 7px;
    height: 7px;
    border-radius: 99px;
    background: var(--dr-green);
    box-shadow: 0 0 0 3px rgba(0, 219, 124, 0.16);
    margin-bottom: 0.55rem;
}

.dr-cell-k {
    margin: 0 !important;
    font-size: 0.72rem !important;
    letter-spacing: 0.08em !important;
    text-transform: uppercase !important;
    color: #8f8f8f !important;
    font-weight: 600 !important;
}

.dr-cell-v {
    margin: 0.35rem 0 0 !important;
    font-family: var(--dr-display) !important;
    font-size: 1.05rem !important;
    font-weight: 400 !important;
    color: var(--dr-ink) !important;
}

.dr-query-row {
    gap: 0.6rem !important;
    align-items: center !important;
    background: #fff;
    border: 1px solid var(--dr-line);
    border-radius: 6px;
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
    color: #8f8f8f !important;
}

#dr-run {
    background: var(--dr-accent) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 4px !important;
    font-weight: 600 !important;
    font-size: 0.9rem !important;
    letter-spacing: 0 !important;
    text-transform: none !important;
    min-width: 132px !important;
    height: 44px !important;
    max-height: 44px !important;
    align-self: center !important;
    flex: 0 0 auto !important;
    padding: 0 1.15rem !important;
    box-shadow: none !important;
}

#dr-run:hover {
    background: #9b52fb !important;
    color: #fff !important;
    transform: none;
}

#dr-examples-panel {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    padding: 0 !important;
    gap: 0 !important;
}

.dr-examples-label {
    margin: 1.6rem 0 0.75rem !important;
    color: #8f8f8f;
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
    display: block !important;
}

#dr-examples thead { display: none !important; }
#dr-examples tbody { display: block !important; width: 100% !important; }

#dr-examples tr {
    display: grid !important;
    grid-template-columns: repeat(3, 1fr) !important;
    gap: 10px !important;
    background: transparent !important;
    border: none !important;
}

#dr-examples td, #dr-examples button {
    background: #fff !important;
    border: 1px solid var(--dr-line) !important;
    border-radius: 6px !important;
    color: var(--dr-ink) !important;
    padding: 0.95rem 1rem 1.05rem !important;
    font-family: var(--dr-display) !important;
    font-size: 0.95rem !important;
    font-weight: 400 !important;
    line-height: 1.35 !important;
    margin: 0 !important;
    width: 100% !important;
    min-height: 96px !important;
    cursor: pointer !important;
    box-shadow: none !important;
    text-align: left !important;
    white-space: normal !important;
    align-items: flex-start !important;
    justify-content: flex-start !important;
    transition: border-color 0.15s ease, box-shadow 0.15s ease !important;
}

#dr-examples td:hover, #dr-examples button:hover {
    border-color: var(--dr-accent) !important;
    background: #fbfaff !important;
    color: var(--dr-ink) !important;
    transform: none;
}

#dr-report {
    margin-top: 1.5rem !important;
    padding: 1.5rem 1.7rem !important;
    background: #fff !important;
    border: 1px solid var(--dr-line) !important;
    border-radius: 6px !important;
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
    font-weight: 400 !important;
}

#dr-report h1 {
    font-size: 1.85rem;
    font-weight: 300 !important;
    margin: 0 0 1rem;
    padding-bottom: 0.75rem;
    border-bottom: 1px solid var(--dr-line);
}

#dr-report h2 { font-size: 1.2rem; margin-top: 1.5rem; }
#dr-report h3 { font-size: 1.02rem; margin-top: 1.2rem; }

#dr-report p, #dr-report li {
    color: #4d4d4d;
    line-height: 1.7;
}

#dr-report a {
    color: var(--dr-accent);
    text-decoration: none;
}

#dr-report a:hover { text-decoration: underline; text-underline-offset: 3px; }

#dr-report code {
    background: #f4f0ff;
    border: 1px solid var(--dr-line);
    color: var(--dr-ink);
    padding: 0.08rem 0.35rem;
    border-radius: 4px;
    font-size: 0.9em;
}

#dr-report pre {
    background: #fafafa;
    border: 1px solid var(--dr-line);
    border-radius: 6px;
    padding: 1rem 1.1rem;
}

#dr-report blockquote {
    border-left: 2px solid var(--dr-accent) !important;
    background: #fbfaff;
    margin: 1rem 0;
    padding: 0.8rem 1rem;
    border-radius: 0 6px 6px 0;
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

@media (max-width: 860px) {
    .dr-hero { grid-template-columns: 1fr; gap: 1.2rem; }
    #dr-examples tr { grid-template-columns: 1fr !important; }
}

@media (max-width: 700px) {
    .gradio-container { padding: 1.3rem 1rem 2.5rem !important; width: 100% !important; }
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
