import streamlit as st


def apply_theme() -> None:
    """Apply MindTrace's dark charcoal and soft-purple visual system."""

    st.markdown(
        """
        <style>
        :root {
            color-scheme: dark;
            --mt-bg: #100d16;
            --mt-bg-soft: #15111d;
            --mt-sidebar: #130f1b;
            --mt-panel: #1b1624;
            --mt-panel-raised: #241c30;
            --mt-border: #382b47;
            --mt-border-soft: #2b2236;
            --mt-text: #f3eef8;
            --mt-muted: #b0a5bd;
            --mt-accent: #c9afea;
            --mt-accent-strong: #ad86d8;
            --mt-accent-soft: rgba(190, 155, 225, .13);
            --mt-success: #8bd5b5;
            --mt-warning: #e8c58b;
            --mt-radius: 18px;
        }

        html, body, [class*="css"] {
            font-family: Inter, ui-sans-serif, system-ui, -apple-system,
                BlinkMacSystemFont, "Segoe UI", sans-serif;
        }

        .stApp {
            background:
                radial-gradient(ellipse at 82% 0%, rgba(139, 103, 177, .13), transparent 34%),
                radial-gradient(ellipse at 0% 55%, rgba(85, 57, 110, .08), transparent 38%),
                var(--mt-bg);
            color: var(--mt-text);
        }

        [data-testid="stHeader"] {
            background: rgba(16, 13, 22, .88);
        }

        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #191321 0%, #120e19 100%);
            border-right: 1px solid var(--mt-border-soft);
        }

        [data-testid="stSidebar"] > div:first-child {
            padding-top: 1.4rem;
        }

        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
            color: var(--mt-muted);
        }

        .block-container {
            max-width: 1480px;
            padding: 2.35rem 2.6rem 3.6rem;
        }

        h1, h2, h3 {
            color: var(--mt-text);
            letter-spacing: -.035em;
            font-weight: 680;
        }

        h1 { font-size: clamp(2rem, 3vw, 2.7rem); }
        h2 { font-size: 1.48rem; }
        h3 { font-size: 1.08rem; }

        p, label, li {
            color: #e2d9eb;
        }

        [data-testid="stCaptionContainer"],
        [data-testid="stCaptionContainer"] p {
            color: var(--mt-muted);
        }

        .mt-brand {
            display: flex;
            align-items: center;
            gap: 13px;
            padding: 9px 5px 20px;
        }

        .mt-brand-mark {
            display: grid;
            place-items: center;
            width: 44px;
            height: 44px;
            border: 1px solid rgba(201, 175, 234, .42);
            border-radius: 15px;
            color: var(--mt-accent);
            background: linear-gradient(145deg, rgba(173, 134, 216, .25), rgba(173, 134, 216, .06));
            box-shadow: 0 7px 22px rgba(0, 0, 0, .2);
            font-size: 1.35rem;
            font-weight: 700;
        }

        .mt-brand-name {
            color: var(--mt-text);
            font-size: 1.24rem;
            font-weight: 760;
            letter-spacing: -.045em;
        }

        .mt-brand-caption {
            color: var(--mt-muted);
            font-size: .61rem;
            letter-spacing: .13em;
            margin-top: 3px;
        }

        .mt-eyebrow {
            color: var(--mt-accent);
            font-size: .68rem;
            font-weight: 750;
            letter-spacing: .18em;
            text-transform: uppercase;
            margin-bottom: .6rem;
        }

        .mt-subtitle {
            color: var(--mt-muted);
            font-size: 1rem;
            line-height: 1.6;
            margin-top: -.8rem;
            margin-bottom: 1.7rem;
        }

        .mt-card {
            background: linear-gradient(145deg, rgba(37, 29, 49, .98), rgba(25, 20, 34, .98));
            border: 1px solid var(--mt-border);
            border-radius: var(--mt-radius);
            padding: 22px 23px;
            min-height: 132px;
            box-shadow: 0 12px 32px rgba(0, 0, 0, .17);
            transition: border-color .18s ease, transform .18s ease;
        }

        .mt-card:hover {
            border-color: rgba(201, 175, 234, .48);
            transform: translateY(-2px);
        }

        .mt-card-label {
            color: var(--mt-muted);
            font-size: .68rem;
            font-weight: 720;
            letter-spacing: .12em;
            text-transform: uppercase;
        }

        .mt-card-value {
            color: var(--mt-text);
            font-size: clamp(1.7rem, 2.5vw, 2.3rem);
            font-weight: 760;
            letter-spacing: -.055em;
            margin-top: 11px;
            line-height: 1.15;
        }

        .mt-card-note {
            color: var(--mt-muted);
            font-size: .79rem;
            margin-top: 8px;
        }

        .mt-section-card {
            height: 100%;
            min-height: 112px;
            padding: 21px 22px;
            border: 1px solid var(--mt-border-soft);
            border-radius: var(--mt-radius);
            background: linear-gradient(145deg, rgba(31, 25, 42, .94), rgba(24, 19, 32, .94));
            transition: border-color .18s ease, background .18s ease, transform .18s ease;
        }

        .mt-section-card:hover {
            border-color: rgba(201, 175, 234, .48);
            background: linear-gradient(145deg, rgba(42, 32, 55, .98), rgba(27, 21, 37, .98));
            transform: translateY(-2px);
        }

        .mt-section-card-title {
            color: var(--mt-text);
            font-size: 1rem;
            font-weight: 720;
            margin-bottom: 8px;
        }

        .mt-section-card-copy {
            color: var(--mt-muted);
            font-size: .86rem;
            line-height: 1.6;
        }

        div[data-testid="stMetric"] {
            background: linear-gradient(145deg, #251d31, #1a1523);
            border: 1px solid var(--mt-border-soft);
            border-radius: 16px;
            padding: 17px 19px;
        }

        div[data-testid="stMetricLabel"],
        div[data-testid="stMetricLabel"] p {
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

        [data-testid="stSidebar"] [data-testid="stRadio"] > div {
            gap: .35rem;
        }

        [data-testid="stSidebar"] [data-testid="stRadio"] label {
            padding: .62rem .78rem;
            border: 1px solid transparent;
            border-radius: 11px;
            transition: background .16s ease, border-color .16s ease;
        }

        [data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
            background: rgba(201, 175, 234, .08);
            border-color: var(--mt-border);
        }

        [data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) {
            background: rgba(173, 134, 216, .16);
            border-color: rgba(201, 175, 234, .28);
        }

        [data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) p {
            color: var(--mt-accent);
            font-weight: 700;
        }

        .stButton > button, .stDownloadButton > button,
        [data-testid="stFormSubmitButton"] > button {
            min-height: 2.55rem;
            border-radius: 11px;
            border: 1px solid #554267;
            font-weight: 650;
            transition: border-color .16s ease, background .16s ease, transform .16s ease;
        }

        .stButton > button:hover, .stDownloadButton > button:hover,
        [data-testid="stFormSubmitButton"] > button:hover {
            border-color: var(--mt-accent);
            transform: translateY(-1px);
        }

        .stButton > button[kind="primary"],
        [data-testid="stFormSubmitButton"] > button[kind="primary"] {
            background: linear-gradient(135deg, #9b75c4, #8060a7);
            border-color: #ad86d8;
            color: #fff;
        }

        .stTextInput input, .stTextArea textarea, .stNumberInput input,
        .stDateInput input, [data-baseweb="select"] > div {
            background: #17121f;
            border-color: #40334f;
            border-radius: 10px;
            color: var(--mt-text);
        }

        .stTextInput input:focus, .stTextArea textarea:focus,
        .stNumberInput input:focus, .stDateInput input:focus {
            border-color: var(--mt-accent-strong);
            box-shadow: 0 0 0 1px var(--mt-accent-strong);
        }

        [data-baseweb="popover"], [data-baseweb="menu"] {
            background: #211a2c;
            border: 1px solid var(--mt-border);
        }

        [role="option"] {
            color: var(--mt-text);
        }

        [data-testid="stExpander"] {
            border: 1px solid var(--mt-border-soft);
            border-radius: 14px;
            background: rgba(27, 22, 36, .72);
        }

        [data-testid="stDataFrame"], [data-testid="stTable"] {
            border: 1px solid var(--mt-border-soft);
            border-radius: 13px;
            overflow: hidden;
        }

        [data-testid="stAlert"] {
            border-radius: 12px;
            border: 1px solid var(--mt-border-soft);
        }

        [data-testid="stProgressBar"] > div > div {
            background: linear-gradient(90deg, #9270b8, #c9afea);
        }

        [data-testid="stProgressBar"] > div {
            background: #2a2235;
            border-radius: 99px;
        }

        hr {
            border-color: var(--mt-border-soft);
        }

        button:focus-visible, input:focus-visible, textarea:focus-visible {
            outline: 2px solid var(--mt-accent);
            outline-offset: 2px;
        }

        @media (max-width: 900px) {
            .block-container {
                padding: 1.45rem 1rem 2.6rem;
            }

            .mt-card {
                padding: 18px;
            }
        }

        @media (prefers-reduced-motion: reduce) {
            *, *::before, *::after {
                transition-duration: .01ms !important;
                animation-duration: .01ms !important;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
