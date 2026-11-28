"""Visual design: dark, glowing, animated engineering-console look."""
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&family=JetBrains+Mono:wght@500;700&display=swap');

:root {
    --bg-1: #06121c;
    --bg-2: #0d2638;
    --line: #2a6080;
    --text: #f0f8fc;
    --muted: #9fc2d6;
    --accent: #3ee0c5;
    --accent-2: #7b9cff;
}

html, body, [class*="css"], .stApp {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: radial-gradient(circle at 15% 0%, #15435f 0%, var(--bg-1) 55%), var(--bg-1);
    color: var(--text);
}

/* ---------- Sidebar ---------- */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0a2233 0%, #061220 100%);
    border-right: 1px solid var(--line);
}
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span {
    color: var(--text) !important;
}
.brand {
    font-size: 1.6rem;
    font-weight: 800;
    margin-bottom: 1.2rem;
    text-shadow: 0 0 18px rgba(62, 224, 197, .35);
    animation: fadeIn 0.8s ease both;
}
.brand span { color: var(--accent); }

/* ---------- Widgets: labels, inputs, dropdown ---------- */
[data-testid="stWidgetLabel"] p,
label p {
    color: var(--muted) !important;
    font-weight: 600 !important;
    font-size: .95rem !important;
}
[data-baseweb="input"] > div,
[data-baseweb="select"] > div {
    background: #0c2333 !important;
    border: 1px solid var(--line) !important;
    border-radius: 12px !important;
    transition: border-color .2s ease, box-shadow .2s ease;
}
[data-baseweb="input"] > div:focus-within,
[data-baseweb="select"] > div:focus-within {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px rgba(62, 224, 197, .18) !important;
}
[data-baseweb="input"] input,
[data-baseweb="select"] span,
[data-baseweb="select"] div {
    color: var(--text) !important;
    font-family: 'JetBrains Mono', monospace !important;
}
[data-testid="stNumberInput"] button {
    color: var(--accent) !important;
    background: transparent !important;
}
[data-testid="stNumberInput"] button:hover {
    background: rgba(62, 224, 197, .12) !important;
}

/* ---------- Hero title ---------- */
.hero { padding: 1rem 0 .5rem; animation: rise .7s cubic-bezier(.2,.8,.2,1) both; }
.hero h1 {
    font-weight: 800;
    margin: 0;
    font-size: 2.6rem;
    background: linear-gradient(90deg, var(--text), var(--accent), var(--accent-2), var(--text));
    background-size: 300% auto;
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
    animation: shimmer 6s linear infinite;
}
.eyebrow {
    color: var(--accent);
    text-transform: uppercase;
    letter-spacing: .14em;
    font-size: .78rem;
    font-weight: 600;
    margin: 0 0 .3rem;
}
.section {
    color: var(--muted);
    text-transform: uppercase;
    letter-spacing: .12em;
    font-size: .8rem;
    font-weight: 700;
    margin-bottom: .6rem;
    animation: fadeIn .8s ease both;
}

/* Formula */
.katex, .katex-display { color: var(--text) !important; }

/* ---------- Result cards ---------- */
.grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
    gap: 14px;
}
.card {
    position: relative;
    overflow: hidden;
    background: linear-gradient(160deg, rgba(20, 58, 82, .85), rgba(10, 32, 48, .85));
    border: 1px solid var(--line);
    border-radius: 18px;
    padding: 20px;
    box-shadow: 0 10px 30px rgba(0, 0, 0, .35);
    transition: transform .25s ease, box-shadow .25s ease, border-color .25s ease;
    animation: rise .6s cubic-bezier(.2,.8,.2,1) both;
}
.grid .card:nth-child(2) { animation-delay: .1s; }
.grid .card:nth-child(3) { animation-delay: .2s; }
.grid .card:nth-child(4) { animation-delay: .3s; }

.card::before {
    content: "";
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    background: linear-gradient(90deg, var(--accent), var(--accent-2));
}
.card:hover {
    transform: translateY(-4px);
    border-color: var(--accent);
    box-shadow: 0 16px 40px rgba(62, 224, 197, .2);
}
.card span {
    display: block;
    color: var(--muted);
    font-size: .85rem;
    font-weight: 600;
}
.card strong {
    display: block;
    font-family: 'JetBrains Mono', monospace;
    font-size: 2rem;
    color: var(--accent);
    margin: 8px 0;
    text-shadow: 0 0 18px rgba(62, 224, 197, .45);
    animation: glow 2.6s ease-in-out infinite alternate;
}
.card em {
    color: #c7dde9;
    font-style: normal;
    font-size: .95rem;
}

/* ---------- Alerts ---------- */
[data-testid="stAlert"] {
    border-radius: 14px !important;
    animation: rise .5s ease both;
}

/* ---------- Keyframes ---------- */
@keyframes rise {
    from { opacity: 0; transform: translateY(14px); }
    to   { opacity: 1; transform: translateY(0); }
}
@keyframes fadeIn {
    from { opacity: 0; }
    to   { opacity: 1; }
}
@keyframes shimmer {
    to { background-position: 300% center; }
}
@keyframes glow {
    from { text-shadow: 0 0 8px rgba(62, 224, 197, .25); }
    to   { text-shadow: 0 0 22px rgba(62, 224, 197, .6); }
}

/* Respect users who turn off motion on their device */
@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
        animation: none !important;
        transition: none !important;
    }
}
</style>
"""
