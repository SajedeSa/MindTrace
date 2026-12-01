import streamlit as st


def apply_theme() -> None:
    """Apply the shared visual system used across MindTrace pages."""

    st.markdown(
        """
        <style>
        :root {
            color-scheme: dark;
            --mt-bg: #0b1020;
            --mt-sidebar: #0e1628;
            --mt-panel: #121c30;
            --mt-panel-raised: #17243a;
            --mt-border: #263650;
            --mt-text: #edf3fc;
            --mt-muted: #9aa9bf;
            --mt-accent: #a9b8ff;
            --mt-accent-strong: #8398ff;
            --mt-success: #74d6b0;
            --mt-warning: #f0c77b;
            --mt-radius: 18px;
        }

        html, body, [class*="css"] {
            font-family: Inter, ui-sans-serif, system-ui, -apple-system,
                BlinkMacSystemFont, "Segoe UI", sans-serif;
        }

        .stApp {
            background:
                radial-gradient(ellipse at 82% 0%, rgba(86, 108, 190, .13), transparent 34%),
                var(--mt-bg);
            color: var(--mt-text);
        }

        [data-testid="stHeader"] {
            background: rgba(11, 16, 32, .82);
        }

        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #101a2d 0%, #0c1424 100%);
            border-right: 1px solid var(--mt-border);
        }

        [data-testid="stSidebar"] > div:first-child {
            padding-top: 1.35rem;
        }

        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
            color: var(--mt-muted);
        }

        .block-container {
            max-width: 1500px;
            padding: 2.2rem 2.5rem 3.5rem;
        }

        h1, h2, h3 {
            color: var(--mt-text);
            letter-spacing: -.035em;
            font-weight: 680;
        }

        h1 { font-size: clamp(2rem, 3vw, 2.65rem); }
        h2 { font-size: 1.45rem; }
        h3 { font-size: 1.08rem; }

        p, label, li {
            color: #d7e0ef;
        }

        [data-testid="stCaptionContainer"] {
            color: var(--mt-muted);
        }

        .mt-brand {
            display: flex;
            align-items: center;
            gap: 12px;
            padding: 8px 4px 18px;
        }

        .mt-brand-mark {
            display: grid;
            place-items: center;
            width: 42px;
            height: 42px;
            border: 1px solid rgba(169, 184, 255, .38);
            border-radius: 14px;
            color: var(--mt-accent);
            background: linear-gradient(145deg, rgba(131, 152, 255, .2), rgba(131, 152, 255, .04));
            font-size: 1.3rem;
            font-weight: 700;
        }

        .mt-brand-name {
            color: var(--mt-text);
            font-size: 1.22rem;
            font-weight: 750;
            letter-spacing: -.04em;
        }

        .mt-brand-caption {
            color: var(--mt-muted);
            font-size: .62rem;
            letter-spacing: .13em;
            margin-top: 2px;
        }

        .mt-eyebrow {
            color: var(--mt-accent);
            font-size: .68rem;
            font-weight: 750;
            letter-spacing: .18em;
            text-transform: uppercase;
            margin-bottom: .55rem;
        }

        .mt-subtitle {
            color: var(--mt-muted);
            font-size: 1rem;
            margin-top: -.8rem;
            margin-bottom: 1.65rem;
        }

        .mt-card {
            background: linear-gradient(145deg, rgba(23, 36, 58, .96), rgba(17, 27, 45, .96));
            border: 1px solid var(--mt-border);
            border-radius: var(--mt-radius);
            padding: 21px 23px;
            min-height: 132px;
            box-shadow: 0 12px 32px rgba(0, 0, 0, .12);
        }

        .mt-card-label {
            color: var(--mt-muted);
            font-size: .69rem;
            font-weight: 700;
            letter-spacing: .11em;
            text-transform: uppercase;
        }

        .mt-card-value {
            color: var(--mt-text);
            font-size: clamp(1.7rem, 2.5vw, 2.25rem);
            font-weight: 760;
            letter-spacing: -.055em;
            margin-top: 10px;
            line-height: 1.15;
        }

        .mt-card-note {
            color: var(--mt-muted);
            font-size: .79rem;
            margin-top: 7px;
        }

        .mt-section-card {
            height: 100%;
            padding: 21px 22px;
            border: 1px solid var(--mt-border);
            border-radius: var(--mt-radius);
            background: rgba(18, 28, 48, .82);
        }

        .mt-section-card-title {
            color: var(--mt-text);
            font-size: 1rem;
            font-weight: 700;
            margin-bottom: 7px;
        }

        .mt-section-card-copy {
            color: var(--mt-muted);
            font-size: .86rem;
            line-height: 1.55;
        }

        div[data-testid="stMetric"] {
            background: linear-gradient(145deg, #17243a, #121c30);
            border: 1px solid var(--mt-border);
            border-radius: 16px;
            padding: 16px 18px;
        }

        div[data-testid="stMetricLabel"] {
            color: var(--mt-muted);
        }

        div[data-testid="stMetricValue"] {
            color: var(--mt-text);
        }

        div[data-testid="stTabs"] button {
            color: var(--mt-muted);
        }

        div[data-testid="stTabs"] button[aria-selected="true"] {
            color: var(--mt-accent);
            border-bottom-color: var(--mt-accent-strong);
        }

        .stButton > button, .stDownloadButton > button {
            border-radius: 11px;
            border: 1px solid #394d70;
            transition: border-color .15s ease, background .15s ease, transform .15s ease;
            font-weight: 650;
        }

        .stButton > button:hover, .stDownloadButton > button:hover {
            border-color: var(--mt-accent-strong);
            transform: translateY(-1px);
        }

        .stTextInput input, .stTextArea textarea, .stNumberInput input,
        .stDateInput input, [data-baseweb="select"] > div {
            background: #101a2c;
            border-color: #2b3b57;
            border-radius: 10px;
        }

        [data-testid="stDataFrame"], [data-testid="stTable"] {
            border: 1px solid var(--mt-border);
            border-radius: 13px;
            overflow: hidden;
        }

        [data-testid="stAlert"] {
            border-radius: 12px;
        }

        hr {
            border-color: var(--mt-border);
        }

        @media (max-width: 900px) {
            .block-container {
                padding: 1.4rem 1rem 2.5rem;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
