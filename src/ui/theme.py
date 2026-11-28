import streamlit as st

def apply_theme() -> None:
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
        :root {
            --mt-bg: #0b1020;
            --mt-panel: #121a2b;
            --mt-border: #26334a;
            --mt-text: #edf2fa;
            --mt-muted: #8c9bb3;
            --mt-accent: #9aa9ff;
        }
        .stApp { background: var(--mt-bg); color: var(--mt-text); }
        [data-testid="stSidebar"] {
            background: #0e1627;
            border-right: 1px solid var(--mt-border);
        }
        .block-container { padding-top: 2rem; max-width: 1440px; }
        h1, h2, h3, p, label { font-family: Inter, sans-serif; }
        .mt-eyebrow {
            color: var(--mt-accent); font-size: .72rem; font-weight: 700;
            letter-spacing: .16em;
        }
        .mt-subtitle { color: var(--mt-muted); margin-top: -.6rem; }
        .mt-card {
            background: linear-gradient(145deg, #151f33, #111827);
            border: 1px solid var(--mt-border);
            border-radius: 16px;
            padding: 20px 22px;
            min-height: 128px;
        }
        .mt-card-label {
            color: var(--mt-muted); font-size: .75rem;
            letter-spacing: .08em; text-transform: uppercase;
        }
        .mt-card-value {
            color: var(--mt-text); font-size: 2rem;
            font-weight: 700; margin-top: 9px;
        }
        .mt-card-note { color: var(--mt-muted); font-size: .8rem; margin-top: 3px; }
        div[data-testid="stMetric"] {
            background: #151f33; border: 1px solid var(--mt-border);
            padding: 16px 18px; border-radius: 14px;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
