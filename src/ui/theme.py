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
        
        /* Dashboard composition: editorial hero, layered surfaces, and activity cues. */
        .mt-hero {
            position: relative;
            display: flex;
            align-items: center;
            justify-content: space-between;
            min-height: 285px;
            overflow: hidden;
            padding: 38px 44px;
            margin: 0 0 34px;
            border: 1px solid rgba(201, 175, 234, .22);
            border-radius: 26px;
            background:
                radial-gradient(circle at 78% 45%, rgba(166, 126, 207, .22), transparent 28%),
                radial-gradient(circle at 100% 0%, rgba(113, 81, 151, .2), transparent 40%),
                linear-gradient(115deg, #21192d 0%, #21192d 48%, #2b2039 100%);
            box-shadow: 0 22px 55px rgba(0, 0, 0, .22);
        }

        .mt-hero::after {
            content: "";
            position: absolute;
            inset: auto 0 0;
            height: 3px;
            background: linear-gradient(90deg, #8e6ab4, #c9afea 48%, rgba(201,175,234,0));
            opacity: .8;
        }

        .mt-hero-content { position: relative; z-index: 2; max-width: 610px; }
        .mt-hero-title {
            color: #f7f1fc;
            font-size: clamp(2.2rem, 4vw, 3.35rem);
            font-weight: 780;
            line-height: 1.08;
            letter-spacing: -.065em;
            margin: 14px 0 13px;
        }
        .mt-hero-title span { color: #d3b9f0; }
        .mt-hero-copy { max-width: 470px; color: #c0b3ce; font-size: .98rem; line-height: 1.65; }
        .mt-hero-meta {
            display: flex; align-items: center; gap: 9px;
            margin-top: 25px; color: #c9b9d8;
            font-size: .65rem; font-weight: 750; letter-spacing: .12em;
        }
        .mt-live-dot, .mt-status-pulse {
            width: 8px; height: 8px; border-radius: 50%;
            background: #8bd5b5; box-shadow: 0 0 0 4px rgba(139,213,181,.12), 0 0 14px rgba(139,213,181,.45);
        }
        .mt-hero-date { margin-left: 9px; color: #a99bb8; font-weight: 500; letter-spacing: .04em; }

        .mt-hero-orbit { position: relative; width: 270px; height: 220px; flex: 0 0 270px; margin-right: 28px; }
        .mt-orbit-ring { position: absolute; border: 1px solid rgba(208,183,235,.22); border-radius: 50%; transform: rotate(-24deg); }
        .mt-orbit-ring-one { width: 205px; height: 205px; top: 8px; left: 32px; }
        .mt-orbit-ring-two { width: 155px; height: 155px; top: 33px; left: 57px; border-style: dashed; border-color: rgba(208,183,235,.28); }
        .mt-orbit-core {
            position: absolute; top: 78px; left: 102px; width: 65px; height: 65px;
            display: grid; place-items: center; border-radius: 21px;
            color: #f7efff; font-size: 1.6rem; font-weight: 800;
            background: linear-gradient(145deg, #b18bd8, #735493);
            border: 1px solid rgba(255,255,255,.3);
            box-shadow: 0 0 45px rgba(177,139,216,.34), inset 0 1px rgba(255,255,255,.25);
        }
        .mt-orbit-node { position: absolute; width: 13px; height: 13px; border-radius: 50%; background: #d3b9f0; box-shadow: 0 0 18px rgba(211,185,240,.7); }
        .mt-node-one { top: 18px; left: 142px; }
        .mt-node-two { top: 139px; left: 35px; width: 9px; height: 9px; background: #8bd5b5; }
        .mt-node-three { top: 166px; right: 24px; width: 11px; height: 11px; background: #e8c58b; }

        .mt-section-heading { display:flex; align-items:end; justify-content:space-between; gap:18px; margin: 8px 0 17px; }
        .mt-section-heading h2 { margin: 0; font-size: 1.42rem; letter-spacing: -.04em; }
        .mt-section-heading .mt-eyebrow { margin-bottom: 5px; }
        .mt-section-note { color: var(--mt-muted); font-size: .78rem; padding-bottom: 3px; }
        .mt-heading-compact { margin-top: 0; }

        .mt-stat-card {
            position: relative; overflow: hidden; min-height: 160px;
            padding: 18px 19px 19px; border: 1px solid var(--mt-border-soft);
            border-radius: 18px; background: linear-gradient(145deg, #241d2f, #191521);
            box-shadow: 0 12px 30px rgba(0,0,0,.13);
            transition: transform .2s ease, border-color .2s ease, box-shadow .2s ease;
        }
        .mt-stat-card::after {
            content:""; position:absolute; width:100px; height:100px; right:-42px; bottom:-54px;
            border-radius:50%; background:var(--mt-stat-glow); filter:blur(2px); opacity:.2;
        }
        .mt-stat-card:hover { transform: translateY(-4px); border-color: var(--mt-stat-accent); box-shadow: 0 16px 35px rgba(0,0,0,.2); }
        .mt-stat-top { display:flex; justify-content:space-between; align-items:center; color:#8f829e; font-size:.66rem; font-weight:700; letter-spacing:.12em; }
        .mt-stat-indicator { width:7px; height:7px; border-radius:50%; background:var(--mt-stat-accent); box-shadow:0 0 12px var(--mt-stat-accent); }
        .mt-stat-label { margin-top:20px; color:#b8adc4; font-size:.68rem; font-weight:720; letter-spacing:.11em; }
        .mt-stat-value { margin-top:5px; color:#f5effa; font-size:2.1rem; line-height:1.1; font-weight:780; letter-spacing:-.06em; font-variant-numeric:tabular-nums; }
        .mt-stat-note { margin-top:7px; color:#9f93ad; font-size:.75rem; }
        .mt-metric-lilac { --mt-stat-accent:#c9afea; --mt-stat-glow:#a47bc9; }
        .mt-metric-green { --mt-stat-accent:#8bd5b5; --mt-stat-glow:#6ab998; }
        .mt-metric-peach { --mt-stat-accent:#e8c58b; --mt-stat-glow:#c99e61; }
        .mt-metric-blue { --mt-stat-accent:#9bb8e8; --mt-stat-glow:#7396cc; }

        .mt-module-card {
            position:relative; overflow:hidden; min-height:174px; padding:20px 21px;
            margin-bottom:14px; border:1px solid var(--mt-border-soft); border-radius:18px;
            background:linear-gradient(145deg, #211a2c, #191521);
            transition:transform .2s ease, border-color .2s ease, background .2s ease;
        }
        .mt-module-card:hover { transform:translateY(-3px); border-color:var(--mt-module-accent); background:linear-gradient(145deg,#2b2138,#1c1725); }
        .mt-module-number { display:inline-grid; place-items:center; width:29px; height:29px; border-radius:9px; color:var(--mt-module-accent); background:var(--mt-module-wash); font-size:.69rem; font-weight:800; }
        .mt-module-title { margin-top:15px; color:#f3edf8; font-size:1.04rem; font-weight:730; letter-spacing:-.025em; }
        .mt-module-copy { min-height:42px; margin-top:5px; color:#afa3bb; font-size:.81rem; line-height:1.55; }
        .mt-module-tags { margin-top:12px; color:var(--mt-module-accent); font-size:.57rem; font-weight:750; letter-spacing:.1em; }
        .mt-module-purple { --mt-module-accent:#c9afea; --mt-module-wash:rgba(201,175,234,.12); }
        .mt-module-blue { --mt-module-accent:#9bb8e8; --mt-module-wash:rgba(155,184,232,.12); }
        .mt-module-green { --mt-module-accent:#8bd5b5; --mt-module-wash:rgba(139,213,181,.12); }
        .mt-module-peach { --mt-module-accent:#e8c58b; --mt-module-wash:rgba(232,197,139,.12); }

        .mt-progress-panel { padding:23px; border:1px solid var(--mt-border-soft); border-radius:19px; background:linear-gradient(145deg,#241d30,#191521); }
        .mt-progress-top,.mt-progress-bottom,.mt-focus-total { display:flex; align-items:center; justify-content:space-between; gap:12px; }
        .mt-progress-top span,.mt-progress-bottom,.mt-focus-total span { color:#b3a8bf; font-size:.78rem; }
        .mt-progress-top strong { color:#e7d5f7; font-size:1.65rem; letter-spacing:-.05em; }
        .mt-progress-track { height:9px; overflow:hidden; margin:15px 0 9px; border-radius:99px; background:#342940; }
        .mt-progress-track span { display:block; height:100%; border-radius:99px; background:linear-gradient(90deg,#8f6bb4,#c9afea); box-shadow:0 0 15px rgba(201,175,234,.28); }
        .mt-progress-bottom { font-size:.7rem; }
        .mt-progress-divider { height:1px; margin:21px 0; background:#382d44; }
        .mt-focus-status { display:flex; align-items:center; gap:12px; }
        .mt-focus-status strong { display:block; color:#eee7f5; font-size:.82rem; font-weight:680; }
        .mt-focus-status small { display:block; margin-top:4px; color:#a99db5; font-size:.72rem; }
        .mt-focus-total { margin-top:20px; padding-top:14px; border-top:1px solid #342a40; }
        .mt-focus-total strong { color:#d5c1e8; font-size:1rem; }

        .mt-task-row { display:flex; align-items:center; gap:14px; padding:15px 18px; margin-bottom:9px; border:1px solid var(--mt-border-soft); border-radius:14px; background:rgba(31,25,41,.82); transition:border-color .16s ease, transform .16s ease; }
        .mt-task-row:hover { border-color:rgba(201,175,234,.4); transform:translateX(3px); }
        .mt-task-priority { width:3px; height:35px; flex:0 0 3px; border-radius:5px; background:#9b8aaa; }
        .mt-priority-high { background:#e59b9b; box-shadow:0 0 12px rgba(229,155,155,.22); }
        .mt-priority-medium { background:#e8c58b; }
        .mt-priority-low { background:#8bd5b5; }
        .mt-task-row-main { min-width:0; flex:1; }
        .mt-task-row-main strong { display:block; overflow:hidden; color:#eee7f5; font-size:.86rem; font-weight:650; text-overflow:ellipsis; white-space:nowrap; }
        .mt-task-row-main span { display:block; margin-top:5px; color:#a99db5; font-size:.7rem; }
        .mt-task-row-main i { padding:0 5px; color:#756881; font-style:normal; }
        .mt-task-chip { padding:5px 9px; border:1px solid #493a58; border-radius:8px; color:#c8b5dc; background:rgba(173,134,216,.08); font-size:.65rem; font-weight:650; }
        .mt-empty-state { display:flex; flex-direction:column; align-items:center; gap:7px; padding:30px 18px; border:1px dashed #493b57; border-radius:17px; background:rgba(35,27,46,.45); text-align:center; }
        .mt-empty-mark { color:#c9afea; font-size:1.45rem; }
        .mt-empty-state strong { color:#eee7f5; font-size:.9rem; }
        .mt-empty-state span { color:#a99db5; font-size:.76rem; }

        @media (max-width: 900px) {
            .mt-hero { min-height:240px; padding:28px 25px; }
            .mt-hero-orbit { width:160px; height:170px; flex-basis:160px; margin-right:-45px; opacity:.65; transform:scale(.75); transform-origin:center right; }
            .mt-stat-card { min-height:145px; padding:15px; }
        }
        @media (max-width: 640px) {
            .mt-hero { padding:25px 21px; }
            .mt-hero-orbit { display:none; }
            .mt-hero-date { display:none; }
            .mt-section-heading { align-items:start; }
            .mt-section-note { display:none; }
        }

        
        .mt-page-heading {
            display:flex; align-items:center; justify-content:space-between; gap:20px;
            padding:8px 0 23px; margin-bottom:22px;
            border-bottom:1px solid rgba(201,175,234,.13);
        }
        .mt-page-heading h1 { margin:0 0 8px; text-transform:none; }
        .mt-page-heading .mt-subtitle { margin:0; max-width:650px; }
        .mt-page-mark {
            display:grid; place-items:center; min-width:76px; height:58px;
            padding:0 13px; border:1px solid var(--mt-border);
            border-radius:15px; color:#d5c1e8; background:rgba(173,134,216,.08);
            font-size:.95rem; font-weight:800; letter-spacing:.04em;
        }
        .mt-page-mark span { color:#887b96; font-size:.65rem; font-weight:600; }
        [data-testid="stVerticalBlockBorderWrapper"] {
            border-color:var(--mt-border-soft) !important;
            border-radius:16px !important;
            background:rgba(29,23,39,.62);
        }
        [data-testid="stExpander"] summary { color:#e9e0f1; font-weight:650; }
        [data-testid="stExpander"] summary:hover { color:var(--mt-accent); }
        [data-testid="stSegmentedControl"] button[aria-pressed="true"] {
            background:rgba(173,134,216,.2) !important;
            color:#e8d8f8 !important;
            border-color:rgba(201,175,234,.35) !important;
        }
        @media (max-width:640px) {
            .mt-page-heading { align-items:flex-start; }
            .mt-page-mark { min-width:58px; height:48px; }
        }



        /* Dashboard workspace cards are full-surface, keyboard-accessible links. */
        .mt-module-link {
            display: block;
            color: inherit !important;
            text-decoration: none !important;
            border-radius: 18px;
            outline-offset: 4px;
        }

        .mt-module-link:hover,
        .mt-module-link:focus {
            color: inherit !important;
            text-decoration: none !important;
        }

        .mt-module-link:focus-visible {
            outline: 2px solid var(--mt-accent);
        }

        .mt-module-link .mt-module-card {
            min-height: 194px;
            margin-bottom: 14px;
            cursor: pointer;
        }

        .mt-module-link:hover .mt-module-card {
            transform: translateY(-4px);
            border-color: var(--mt-module-accent);
            box-shadow: 0 15px 32px rgba(0,0,0,.2);
        }

        .mt-module-open {
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-top: 13px;
            padding-top: 10px;
            border-top: 1px solid rgba(201,175,234,.12);
            color: var(--mt-module-accent);
            font-size: .59rem;
            font-weight: 780;
            letter-spacing: .12em;
            opacity: .78;
            transition: opacity .18s ease, letter-spacing .18s ease;
        }

        .mt-module-link:hover .mt-module-open {
            opacity: 1;
            letter-spacing: .15em;
        }

        .mt-module-open span {
            font-size: .95rem;
            transition: transform .18s ease;
        }

        .mt-module-link:hover .mt-module-open span {
            transform: translate(2px, -2px);
        }

        @media (prefers-reduced-motion: reduce) {
            .mt-module-link .mt-module-card,
            .mt-module-open,
            .mt-module-open span {
                transition: none !important;
            }
        }

        /* Subtle motion: orbiting rings, floating light spheres, and a breathing core. */
        .mt-hero {
            isolation: isolate;
            animation: mt-hero-glow 12s ease-in-out infinite alternate;
        }

        .mt-hero-orbit::before,
        .mt-hero-orbit::after {
            content: "";
            position: absolute;
            z-index: 0;
            border-radius: 50%;
            pointer-events: none;
            filter: blur(1px);
        }

        .mt-hero-orbit::before {
            width: 25px;
            height: 25px;
            top: 39px;
            right: 20px;
            background: radial-gradient(circle at 35% 30%, #f0e5ff, #b18bd8 48%, rgba(177,139,216,.08) 76%);
            box-shadow: 0 0 28px rgba(201,175,234,.5);
            animation: mt-float-a 8s ease-in-out infinite;
        }

        .mt-hero-orbit::after {
            width: 15px;
            height: 15px;
            left: 19px;
            bottom: 20px;
            background: radial-gradient(circle at 35% 30%, #d7fff0, #8bd5b5 55%, rgba(139,213,181,.08) 78%);
            box-shadow: 0 0 22px rgba(139,213,181,.42);
            animation: mt-float-b 9.5s ease-in-out infinite;
        }

        .mt-orbit-ring-one {
            transform-origin: 50% 50%;
            animation: mt-orbit-spin 48s linear infinite;
        }

        .mt-orbit-ring-two {
            transform-origin: 50% 50%;
            animation: mt-orbit-spin-reverse 34s linear infinite;
        }

        .mt-orbit-core {
            animation: mt-core-float 6s ease-in-out infinite;
            will-change: transform;
        }

        .mt-orbit-node {
            will-change: transform, opacity;
        }

        .mt-node-one { animation: mt-node-drift-one 7s ease-in-out infinite; }
        .mt-node-two { animation: mt-node-drift-two 8.5s ease-in-out infinite; }
        .mt-node-three { animation: mt-node-drift-three 7.8s ease-in-out infinite; }

        .mt-live-dot {
            animation: mt-live-pulse 2.8s ease-in-out infinite;
        }

        @keyframes mt-hero-glow {
            from { box-shadow: 0 22px 55px rgba(0,0,0,.22), 0 0 0 rgba(177,139,216,0); }
            to { box-shadow: 0 24px 58px rgba(0,0,0,.24), 0 0 34px rgba(177,139,216,.07); }
        }

        @keyframes mt-orbit-spin {
            from { transform: rotate(-24deg); }
            to { transform: rotate(336deg); }
        }

        @keyframes mt-orbit-spin-reverse {
            from { transform: rotate(0deg); }
            to { transform: rotate(-360deg); }
        }

        @keyframes mt-core-float {
            0%, 100% { transform: translateY(0) scale(1); }
            50% { transform: translateY(-7px) scale(1.025); }
        }

        @keyframes mt-float-a {
            0%, 100% { transform: translate3d(0, 0, 0); }
            50% { transform: translate3d(-12px, 17px, 0); }
        }

        @keyframes mt-float-b {
            0%, 100% { transform: translate3d(0, 0, 0); }
            50% { transform: translate3d(13px, -15px, 0); }
        }

        @keyframes mt-node-drift-one {
            0%, 100% { transform: translate3d(0, 0, 0); }
            50% { transform: translate3d(7px, 13px, 0); }
        }

        @keyframes mt-node-drift-two {
            0%, 100% { transform: translate3d(0, 0, 0); }
            50% { transform: translate3d(-5px, -11px, 0); }
        }

        @keyframes mt-node-drift-three {
            0%, 100% { transform: translate3d(0, 0, 0); }
            50% { transform: translate3d(8px, -8px, 0); }
        }

        @keyframes mt-live-pulse {
            0%, 100% { box-shadow: 0 0 0 4px rgba(139,213,181,.12), 0 0 14px rgba(139,213,181,.35); }
            50% { box-shadow: 0 0 0 7px rgba(139,213,181,.04), 0 0 22px rgba(139,213,181,.58); }
        }

        @media (prefers-reduced-motion: reduce) {
            .mt-hero,
            .mt-hero-orbit::before,
            .mt-hero-orbit::after,
            .mt-orbit-ring-one,
            .mt-orbit-ring-two,
            .mt-orbit-core,
            .mt-orbit-node,
            .mt-live-dot {
                animation: none !important;
            }
        }

        </style>
        """,
        unsafe_allow_html=True,
    )
