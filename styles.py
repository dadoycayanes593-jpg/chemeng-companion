"""Visual design: dark, glassy, engineering-console look."""
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&family=JetBrains+Mono:wght@500&display=swap');

html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

.stApp {
    background: radial-gradient(circle at top left, #0f2a3d 0%, #07141f 60%);
    color: #e6f1f7;
}
[data-testid="stSidebar"] {
    background: #0a1c2a;
    border-right: 1px solid #16384f;
}
.brand { font-size: 1.5rem; font-weight: 800; margin-bottom: 1rem; }
.brand span { color: #3ee0c5; }

.hero { padding: 1rem 0 .5rem; }
.hero h1 { font-weight: 800; margin: 0; font-size: 2.2rem; }
.eyebrow {
    color: #3ee0c5; text-transform: uppercase;
    letter-spacing: .12em; font-size: .75rem; margin: 0;
}
.section {
    color: #7fa6bd; text-transform: uppercase; letter-spacing: .1em;
    font-size: .75rem; font-weight: 600; margin-bottom: .5rem;
}

.grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
    gap: 14px;
}
.card {
    background: rgba(22, 56, 79, .55);
    border: 1px solid #1f4b66;
    border-radius: 16px;
    padding: 18px;
    box-shadow: 0 8px 24px rgba(0, 0, 0, .25);
}
.card span { display: block; color: #7fa6bd; font-size: .8rem; }
.card strong {
    display: block; font-family: 'JetBrains Mono', monospace;
    font-size: 1.8rem; color: #3ee0c5; margin: 6px 0;
}
.card em { color: #9bb8c9; font-style: normal; }
</style>
"""
