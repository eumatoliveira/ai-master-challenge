"""Shared UI styles."""

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&family=IBM+Plex+Serif:wght@500;600&display=swap');
:root {
  --bg: #f5f1e8;
  --paper: rgba(255, 252, 247, 0.85);
  --ink: #18261d;
  --muted: #5f695f;
  --accent: #135d66;
}
.stApp {
  background:
    radial-gradient(circle at top left, rgba(216,163,26,0.18), transparent 25%),
    radial-gradient(circle at top right, rgba(19,93,102,0.20), transparent 22%),
    linear-gradient(180deg, #fbf8f1 0%, var(--bg) 100%);
  color: var(--ink);
  font-family: "IBM Plex Sans", sans-serif;
}
h1, h2, h3 {
  font-family: "IBM Plex Serif", serif;
  color: var(--ink);
}
.hero-card, .info-card {
  background: var(--paper);
  border: 1px solid rgba(24,38,29,0.08);
  border-radius: 20px;
  padding: 1.2rem 1.3rem;
  box-shadow: 0 18px 45px rgba(24,38,29,0.06);
  backdrop-filter: blur(6px);
}
.hero-kicker {
  color: var(--accent);
  font-weight: 700;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  font-size: 0.8rem;
}
.metric-card {
  background: linear-gradient(180deg, rgba(255,255,255,0.86), rgba(250,245,236,0.88));
  border: 1px solid rgba(24,38,29,0.08);
  padding: 1rem;
  border-radius: 18px;
  min-height: 118px;
}
.metric-card h4 {
  margin: 0;
  font-size: 0.84rem;
  color: var(--muted);
  text-transform: uppercase;
  letter-spacing: 0.04em;
}
.metric-card .value {
  margin-top: 0.4rem;
  font-size: 1.8rem;
  font-weight: 700;
  color: var(--ink);
}
.metric-card .caption {
  margin-top: 0.3rem;
  color: var(--muted);
  font-size: 0.88rem;
}
</style>
"""
