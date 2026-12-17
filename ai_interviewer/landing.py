from __future__ import annotations

import streamlit as st


_LANDING_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');
.stApp:has(.st-key-landing_page) { background:#fff; color:#111827; font-family:'DM Sans',sans-serif; }
.stApp:has(.st-key-landing_page) [data-testid="stSidebar"] { display:none; }
.stApp:has(.st-key-landing_page) [data-testid="stMainBlockContainer"] { max-width:1200px; padding-top:.35rem; padding-bottom:3.5rem; }
.st-key-landing_page { color:#111827; background:#fff; font-family:'DM Sans',sans-serif; }
.st-key-landing_page h1,.st-key-landing_page h2,.st-key-landing_page h3,.st-key-landing_page p,.st-key-landing_page span { font-family:'DM Sans',sans-serif; }
.st-key-landing_page [data-testid="stMarkdownContainer"] { color:#4B5563; }
.st-key-landing_page a { color:#2563EB; text-decoration:none; }
.st-key-landing_page a:hover { color:#1D4ED8; }
.st-key-landing_page .stButton>button { min-height:2.85rem; padding:0 1.15rem; border:1px solid #2563EB; border-radius:8px; background:#2563EB; color:#fff; font-family:'DM Sans',sans-serif; font-size:.92rem; font-weight:700; transition:background-color .15s ease,transform .15s ease,border-color .15s ease; }
.st-key-landing_page .stButton>button:hover { background:#1D4ED8; border-color:#1D4ED8; color:#fff; transform:translateY(-1px); }
.st-key-landing_page .stButton>button:focus-visible { outline:3px solid #93C5FD; outline-offset:3px; box-shadow:none; }
.st-key-landing_page .st-key-landing_header { position:sticky; top:0; z-index:20; background:#fff; border-bottom:1px solid #E5E7EB; padding:.45rem 0 .75rem; margin-bottom:2.5rem; }
.st-key-landing_page .st-key-landing_header [data-testid="stHorizontalBlock"] { align-items:center; }
.st-key-landing_page .brand-lockup { display:flex; align-items:center; gap:.65rem; color:#111827; font-family:'Manrope',sans-serif; font-size:1.04rem; font-weight:800; letter-spacing:-.03em; white-space:nowrap; }
.st-key-landing_page .brand-icon { display:inline-flex; align-items:center; justify-content:center; width:2.15rem; height:2.15rem; border-radius:8px; background:#2563EB; color:#fff; font-family:'Manrope',sans-serif; font-size:1rem; font-weight:800; }
.st-key-landing_page .nav-links { display:flex; align-items:center; justify-content:center; gap:clamp(.65rem,2vw,1.55rem); white-space:nowrap; }
.st-key-landing_page .nav-links a { color:#4B5563; font-size:.84rem; font-weight:600; }
.st-key-landing_page .nav-links a:hover { color:#2563EB; }
.st-key-landing_page .st-key-landing_header .stButton { display:flex; justify-content:flex-end; }
.st-key-landing_page .st-key-landing_header .stButton>button { width:auto; white-space:nowrap; }
.st-key-landing_page .hero { padding:2.1rem 0 2.4rem; }
.st-key-landing_page .eyebrow { color:#2563EB; font-size:.76rem; font-weight:800; letter-spacing:.13em; margin:0 0 1rem; text-transform:uppercase; }
.st-key-landing_page .hero-title { max-width:640px; margin:0 0 1.1rem; color:#111827; font-family:'Manrope','DM Sans',sans-serif; font-size:clamp(2.6rem,5.4vw,4.35rem); font-weight:800; letter-spacing:-.065em; line-height:1.04; }
.st-key-landing_page .hero-title em { color:#2563EB; font-style:normal; }
.st-key-landing_page .hero-copy { max-width:570px; margin:0 0 1.55rem; color:#4B5563; font-size:1.06rem; line-height:1.75; }
.st-key-landing_page .hero-note { margin:.85rem 0 0; color:#64748B; font-size:.82rem; }
.st-key-landing_page .hero-visual { position:relative; margin:0 auto; max-width:475px; padding:1.1rem; border:1px solid #DCE7F8; border-radius:16px; background:linear-gradient(145deg,#F1F6FF 0%,#F8FAFF 54%,#fff 100%); }
.st-key-landing_page .visual-window { overflow:hidden; border:1px solid #E1E7F0; border-radius:12px; background:#fff; box-shadow:0 16px 42px rgba(17,24,39,.1); }
.st-key-landing_page .window-top { display:flex; align-items:center; justify-content:space-between; padding:.75rem .9rem; border-bottom:1px solid #E5E7EB; color:#475569; font-size:.72rem; font-weight:700; }
.st-key-landing_page .live-pill { display:inline-flex; align-items:center; gap:.38rem; padding:.27rem .5rem; border-radius:99px; background:#EFF6FF; color:#1D4ED8; font-size:.66rem; font-weight:800; }
.st-key-landing_page .live-dot { width:6px; height:6px; border-radius:50%; background:#2563EB; }
.st-key-landing_page .interview-screen { position:relative; display:flex; min-height:270px; align-items:center; justify-content:center; overflow:hidden; background:radial-gradient(ellipse at 50% 24%,#DCEBFF 0%,#EFF6FF 42%,#E6EDF7 100%); }
.st-key-landing_page .avatar-art { position:relative; width:160px; height:210px; }
.st-key-landing_page .avatar-halo { position:absolute; left:10px; top:1px; width:140px; height:140px; border-radius:50%; background:linear-gradient(145deg,#BFD7FF,#E4EEFF); }
.st-key-landing_page .avatar-hair { position:absolute; left:43px; top:22px; width:76px; height:82px; border-radius:42px 42px 24px 24px; background:#26364F; }
.st-key-landing_page .avatar-face { position:absolute; left:49px; top:31px; width:64px; height:77px; border-radius:42% 42% 47% 47%; background:#DDAF91; }
.st-key-landing_page .avatar-face:before { content:''; position:absolute; left:12px; top:32px; width:5px; height:4px; border-radius:50%; background:#26364F; box-shadow:26px 0 #26364F; }
.st-key-landing_page .avatar-face:after { content:''; position:absolute; left:23px; top:51px; width:18px; height:6px; border-bottom:2px solid #9E5E57; border-radius:50%; }
.st-key-landing_page .avatar-neck { position:absolute; left:70px; top:97px; width:22px; height:26px; background:#C58D71; }
.st-key-landing_page .avatar-body { position:absolute; left:20px; top:116px; width:120px; height:94px; border-radius:42px 42px 5px 5px; background:linear-gradient(120deg,#1F3C67,#315E9C); }
.st-key-landing_page .avatar-collar { position:absolute; z-index:2; left:64px; top:115px; width:32px; height:38px; background:#fff; clip-path:polygon(0 0,50% 34%,100% 0,72% 100%,50% 70%,28% 100%); }
.st-key-landing_page .float-status { position:absolute; right:-.55rem; top:2.6rem; padding:.72rem .8rem; border:1px solid #E2E8F0; border-radius:10px; background:#fff; box-shadow:0 10px 24px rgba(17,24,39,.1); color:#111827; font-size:.73rem; font-weight:700; }
.st-key-landing_page .float-status small { display:block; margin-top:.22rem; color:#64748B; font-size:.65rem; font-weight:500; }
.st-key-landing_page .question-preview { display:flex; align-items:flex-start; gap:.65rem; padding:.85rem .95rem; color:#1F2937; font-size:.8rem; line-height:1.5; }
.st-key-landing_page .question-mark { flex:0 0 1.45rem; display:grid; place-items:center; width:1.45rem; height:1.45rem; border-radius:6px; background:#EFF6FF; color:#2563EB; font-size:.7rem; font-weight:800; }
.st-key-landing_page .section-shell { margin-top:5.4rem; }
.st-key-landing_page .section-kicker { color:#2563EB; font-size:.72rem; font-weight:800; letter-spacing:.13em; margin:0 0 .65rem; text-transform:uppercase; }
.st-key-landing_page .section-title { max-width:720px; margin:0 0 .8rem; color:#111827; font-family:'Manrope','DM Sans',sans-serif; font-size:clamp(1.75rem,3.2vw,2.55rem); font-weight:800; letter-spacing:-.05em; line-height:1.15; }
.st-key-landing_page .section-copy { max-width:680px; margin:0 0 1.8rem; color:#64748B; font-size:.98rem; line-height:1.7; }
.st-key-landing_page .feature-card,.st-key-landing_page .step-card,.st-key-landing_page .reason-card { height:100%; padding:1.25rem 1.25rem 1.35rem; border:1px solid #E5E7EB; border-radius:11px; background:#fff; transition:transform .16s ease,border-color .16s ease,box-shadow .16s ease; }
.st-key-landing_page .feature-card:hover,.st-key-landing_page .step-card:hover,.st-key-landing_page .reason-card:hover { transform:translateY(-2px); border-color:#C6D8F7; box-shadow:0 10px 28px rgba(37,99,235,.08); }
.st-key-landing_page .feature-icon { display:grid; place-items:center; width:2.25rem; height:2.25rem; margin-bottom:1rem; border-radius:8px; background:#EFF6FF; color:#2563EB; font-size:.83rem; font-weight:800; }
.st-key-landing_page .card-title { margin:0 0 .45rem; color:#111827; font-size:1rem; font-weight:800; line-height:1.35; }
.st-key-landing_page .card-copy { margin:0; color:#64748B; font-size:.86rem; line-height:1.65; }
.st-key-landing_page .step-card { position:relative; padding-top:1.1rem; }
.st-key-landing_page .step-number { display:block; margin-bottom:.9rem; color:#2563EB; font-family:'Manrope',sans-serif; font-size:.76rem; font-weight:800; letter-spacing:.1em; }
.st-key-landing_page .soft-panel { padding:clamp(1.2rem,3vw,2rem); border:1px solid #DCE7F8; border-radius:14px; background:#F1F6FF; }
.st-key-landing_page .demo-window { overflow:hidden; border:1px solid #D8E0EB; border-radius:12px; background:#fff; box-shadow:0 14px 36px rgba(17,24,39,.08); }
.st-key-landing_page .demo-top { display:flex; align-items:center; justify-content:space-between; padding:.85rem 1rem; border-bottom:1px solid #E5E7EB; color:#475569; font-size:.76rem; font-weight:700; }
.st-key-landing_page .demo-status { color:#64748B; font-size:.7rem; font-weight:600; }
.st-key-landing_page .demo-body { display:grid; grid-template-columns:150px 1fr; min-height:220px; }
.st-key-landing_page .demo-avatar { display:grid; place-items:center; background:#EAF2FF; }
.st-key-landing_page .mini-avatar { position:relative; width:88px; height:115px; }
.st-key-landing_page .mini-avatar:before { content:''; position:absolute; left:24px; top:5px; width:42px; height:48px; border-radius:50% 50% 45% 45%; background:#D7A78C; box-shadow:0 -8px 0 3px #29384D; }
.st-key-landing_page .mini-avatar:after { content:''; position:absolute; left:7px; bottom:0; width:76px; height:58px; border-radius:30px 30px 3px 3px; background:#315E9C; }
.st-key-landing_page .demo-content { padding:1rem 1.1rem; }
.st-key-landing_page .demo-label { color:#2563EB; font-size:.67rem; font-weight:800; letter-spacing:.1em; text-transform:uppercase; }
.st-key-landing_page .demo-question { margin:.45rem 0 1rem; color:#111827; font-size:.92rem; font-weight:700; line-height:1.5; }
.st-key-landing_page .demo-response { min-height:56px; padding:.7rem .75rem; border:1px solid #E5E7EB; border-radius:8px; color:#94A3B8; font-size:.75rem; }
.st-key-landing_page .progress-row { display:flex; justify-content:space-between; margin-top:.85rem; color:#64748B; font-size:.68rem; }
.st-key-landing_page .progress-track { height:5px; margin-top:.35rem; overflow:hidden; border-radius:9px; background:#E5E7EB; }
.st-key-landing_page .progress-fill { width:48%; height:100%; border-radius:9px; background:#2563EB; }
.st-key-landing_page .score-preview { padding:1.15rem; border:1px solid #E5E7EB; border-radius:12px; background:#fff; box-shadow:0 12px 30px rgba(17,24,39,.06); }
.st-key-landing_page .sample-tag { display:inline-block; margin-bottom:.8rem; padding:.3rem .55rem; border-radius:5px; background:#EFF6FF; color:#1D4ED8; font-size:.63rem; font-weight:800; letter-spacing:.08em; text-transform:uppercase; }
.st-key-landing_page .score-total { display:flex; align-items:center; justify-content:space-between; margin-bottom:.9rem; padding-bottom:.9rem; border-bottom:1px solid #E5E7EB; }
.st-key-landing_page .score-total strong { color:#111827; font-size:.9rem; }
.st-key-landing_page .score-total b { color:#2563EB; font-family:'Manrope',sans-serif; font-size:1.4rem; }
.st-key-landing_page .score-list { display:grid; gap:.72rem; }
.st-key-landing_page .score-label { display:flex; justify-content:space-between; margin-bottom:.28rem; color:#475569; font-size:.72rem; font-weight:600; }
.st-key-landing_page .score-bar { height:6px; overflow:hidden; border-radius:8px; background:#E8EEF7; }
.st-key-landing_page .score-bar i { display:block; height:100%; border-radius:8px; background:#2563EB; }
.st-key-landing_page .score-footnote { margin:.85rem 0 0; color:#94A3B8; font-size:.65rem; }
.st-key-landing_page .review-note { margin-top:.85rem; padding:.75rem; border-left:3px solid #2563EB; border-radius:0 7px 7px 0; background:#F1F6FF; color:#334155; font-size:.75rem; line-height:1.55; }
.st-key-landing_page .review-note strong { display:block; margin-bottom:.2rem; color:#1D4ED8; font-size:.66rem; text-transform:uppercase; }
.st-key-landing_page .growth-note { margin-top:.7rem; padding:.7rem; border:1px solid #E5E7EB; border-radius:8px; color:#475569; font-size:.72rem; line-height:1.5; }
.st-key-landing_page .reason-icon { margin-bottom:.65rem; color:#2563EB; font-size:1.1rem; font-weight:800; }
.st-key-landing_page .privacy-band { margin-top:5.1rem; padding:1.35rem 1.55rem; border:1px solid #DCE7F8; border-radius:11px; background:#F1F6FF; color:#111827; }
.st-key-landing_page .privacy-title { margin:0 0 .4rem; color:#111827; font-size:1rem; font-weight:800; }
.st-key-landing_page .privacy-copy { margin:0; color:#536174; font-size:.83rem; line-height:1.7; }
.st-key-landing_page .st-key-landing_cta { margin-top:5.1rem; padding:clamp(1.5rem,4vw,2.5rem); border-radius:14px; background:linear-gradient(112deg,#12336E,#2563EB); }
.st-key-landing_page .cta-title { margin:0 0 .6rem; color:#fff; font-family:'Manrope',sans-serif; font-size:clamp(1.65rem,3vw,2.35rem); font-weight:800; letter-spacing:-.045em; }
.st-key-landing_page .cta-copy { margin:0; color:#E6EEFF; font-size:.92rem; line-height:1.6; }
.st-key-landing_page .st-key-landing_cta_button .stButton>button { background:#fff; border-color:#fff; color:#1D4ED8; }
.st-key-landing_page .st-key-landing_cta_button .stButton>button:hover { background:#EFF6FF; border-color:#EFF6FF; color:#1D4ED8; }
.st-key-landing_page .footer-grid { display:grid; grid-template-columns:2fr 1fr 1fr; gap:2rem; margin-top:3rem; padding-top:1.55rem; border-top:1px solid #E5E7EB; }
.st-key-landing_page .footer-description { max-width:340px; margin:.65rem 0 0; color:#64748B; font-size:.79rem; line-height:1.65; }
.st-key-landing_page .footer-heading { margin:0 0 .65rem; color:#111827; font-size:.74rem; font-weight:800; }
.st-key-landing_page .footer-links { display:grid; gap:.5rem; }
.st-key-landing_page .footer-links a,.st-key-landing_page .copyright { color:#64748B; font-size:.75rem; }
.st-key-landing_page .copyright { margin-top:1.5rem; color:#94A3B8; font-size:.68rem; }
@media (max-width: 860px) {
 .st-key-landing_page .st-key-landing_header [data-testid="stHorizontalBlock"] { flex-wrap:wrap; }
 .st-key-landing_page .nav-links { gap:.7rem; }
 .st-key-landing_page .nav-links a { font-size:.75rem; }
}
@media (max-width: 640px) {
 .stApp:has(.st-key-landing_page) [data-testid="stMainBlockContainer"] { padding-left:1rem; padding-right:1rem; }
 .st-key-landing_page .st-key-landing_header { position:relative; margin-bottom:1.2rem; }
 .st-key-landing_page .st-key-landing_header [data-testid="stHorizontalBlock"] { flex-wrap:nowrap; gap:.45rem; }
 .st-key-landing_page .st-key-landing_header [data-testid="column"] { min-width:0!important; }
 .st-key-landing_page .brand-lockup { font-size:.84rem; gap:.4rem; }
 .st-key-landing_page .brand-icon { width:1.8rem; height:1.8rem; }
 .st-key-landing_page .st-key-landing_header .stButton>button { min-height:2.45rem; padding:0 .55rem; font-size:.72rem; }
 .st-key-landing_page .nav-links { flex-wrap:wrap; justify-content:flex-start; padding:.6rem 0; }
 .st-key-landing_page [data-testid="stHorizontalBlock"] { flex-wrap:wrap; }
 .st-key-landing_page [data-testid="stHorizontalBlock"]>[data-testid="column"] { flex:1 1 100%; min-width:100%; }
 .st-key-landing_page .st-key-landing_header [data-testid="stHorizontalBlock"]>[data-testid="column"] { flex:initial; min-width:0; }
 .st-key-landing_page .hero { padding-top:1rem; }
 .st-key-landing_page .section-shell,.st-key-landing_page .privacy-band,.st-key-landing_page .st-key-landing_cta { margin-top:3.6rem; }
 .st-key-landing_page .feature-card,.st-key-landing_page .step-card,.st-key-landing_page .reason-card { margin-bottom:.55rem; }
 .st-key-landing_page .demo-body { grid-template-columns:95px 1fr; }
 .st-key-landing_page .footer-grid { grid-template-columns:1fr 1fr; gap:1.3rem; }
 .st-key-landing_page .footer-grid>div:first-child { grid-column:1/-1; }
}
@media (prefers-reduced-motion: reduce) { .st-key-landing_page *, .st-key-landing_page *:before, .st-key-landing_page *:after { scroll-behavior:auto!important; transition:none!important; } }
.stApp:has(.st-key-landing_page) { scroll-behavior:smooth; }
</style>
"""


def _dashboard_button(key: str, label: str) -> None:
    if st.button(label, key=key, type="primary"):
        st.session_state.stage = "setup"
        st.rerun()


def _html(content: str) -> None:
    st.markdown(content, unsafe_allow_html=True)


def _section_heading(kicker: str, title: str, copy: str | None = None, anchor: str | None = None) -> None:
    anchor_html = f'<div id="{anchor}"></div>' if anchor else ""
    copy_html = f'<p class="section-copy">{copy}</p>' if copy else ""
    _html(
        f'{anchor_html}<div class="section-shell"><p class="section-kicker">{kicker}</p>'
        f'<h2 class="section-title">{title}</h2>{copy_html}</div>'
    )


def _cards(cards: list[tuple[str, str, str]], container_key: str) -> None:
    for row_index in range(0, len(cards), 3):
        row_cards = cards[row_index : row_index + 3]
        columns = st.columns(len(row_cards), gap="medium")
        for card_index, (column, (icon, title, copy)) in enumerate(
            zip(columns, row_cards, strict=True), start=row_index + 1
        ):
            with column:
                with st.container(key=f"{container_key}_{card_index}"):
                    _html(
                        f'<div class="feature-card"><div class="feature-icon">{icon}</div>'
                        f'<h3 class="card-title">{title}</h3><p class="card-copy">{copy}</p></div>'
                    )


def render_landing() -> None:
    """Render the standalone-style marketing page inside the existing Streamlit app."""
    st.markdown(_LANDING_CSS, unsafe_allow_html=True)
    with st.container(key="landing_page"):
        with st.container(key="landing_header"):
            brand_col, nav_col, action_col = st.columns([1.35, 3.1, 1.15], vertical_alignment="center")
            with brand_col:
                _html('<div class="brand-lockup"><span class="brand-icon">AI</span><span>AI Interviewer</span></div>')
            with nav_col:
                _html(
                    '<nav class="nav-links" aria-label="Main navigation">'
                    '<a href="#home">Home</a><a href="#features">Features</a>'
                    '<a href="#how-it-works">How It Works</a><a href="#about">About</a>'
                    '<a href="#contact">Contact</a></nav>'
                )
            with action_col:
                _dashboard_button("landing_nav_dashboard", "Go to Dashboard")

        with st.container(key="landing_hero"):
            _html('<div id="home"></div>')
            left, right = st.columns([1.08, .92], gap="large", vertical_alignment="center")
            with left:
                _html(
                    '<p class="eyebrow">A clearer way to prepare</p>'
                    '<h1 class="hero-title">Your Next Interview.<br><em>Your Best Performance.</em></h1>'
                    '<p class="hero-copy">Practice smarter, speak confidently, and get interview-ready with your personal AI interviewer. Experience realistic mock interviews and receive actionable feedback to improve every answer.</p>'
                )
                action, secondary = st.columns([1.15, 1], gap="small")
                with action:
                    _dashboard_button("landing_hero_start", "Start Your Interview")
                with secondary:
                    _html('<p style="margin:.55rem 0;color:#2563EB;font-size:.88rem;font-weight:700"><a href="#features">Explore Features &nbsp;↓</a></p>')
                _html('<p class="hero-note">Practice with your resume and target role. Review answer feedback in your report.</p>')
            with right:
                _html(
                    '<div class="hero-visual"><div class="visual-window">'
                    '<div class="window-top"><span>AI Interviewer <span style="color:#94A3B8;font-weight:500">/ Session preview</span></span>'
                    '<span class="live-pill"><i class="live-dot"></i> Visual preview</span></div>'
                    '<div class="interview-screen"><div class="avatar-art"><div class="avatar-halo"></div>'
                    '<div class="avatar-hair"></div><div class="avatar-face"></div><div class="avatar-neck"></div>'
                    '<div class="avatar-body"></div><div class="avatar-collar"></div></div></div>'
                    '<div class="question-preview"><span class="question-mark">AI</span>'
                    '<span><strong>Interviewer</strong><br>Tell me about a project you are proud of and the part you played.</span></div>'
                    '</div><div class="float-status">Practice session<small>Role-based question preview</small></div></div>'
                )

        _section_heading(
            "Built for interview practice",
            "Everything You Need to Prepare With Purpose",
            "A focused practice flow with role-based questions and feedback grounded in your answers.",
            "features",
        )
        _cards([
            ("01", "Role-based questions", "Generate interview questions from your target job role and resume context."),
            ("02", "Groq-powered evaluation", "Get answer feedback and scores across five defined communication and answer dimensions."),
            ("03", "Resume-informed practice", "Upload a text-readable PDF so interview questions can use its extracted context."),
            ("04", "Text and video options", "Choose text practice or the Beyond Presence video flow when configured."),
            ("05", "Answer-level feedback", "Review strengths, improvements and concise feedback for recorded answers."),
            ("06", "Useful next steps", "Get suggested revision topics and a practice recommendation in your report."),
        ], "landing_feature")

        _section_heading(
            "A simple, practical flow",
            "How It Works",
            "Move from setup to a structured report in four steps.",
            "how-it-works",
        )
        step_columns = st.columns(4, gap="medium")
        steps = [
            ("01 / SET UP", "Add your details", "Enter your name, target role and a text-readable resume PDF."),
            ("02 / CHOOSE", "Pick a mode", "Select text practice or video mode if the provider setup is available."),
            ("03 / PRACTISE", "Answer questions", "Respond to questions generated for the role and resume context."),
            ("04 / REVIEW", "Read your report", "See your overall score, five category scores and answer-level feedback."),
        ]
        for column, (number, title, copy) in zip(step_columns, steps, strict=True):
            with column:
                with st.container(key=f"landing_step_{number[:2]}"):
                    _html(
                        f'<div class="step-card"><span class="step-number">{number}</span>'
                        f'<h3 class="card-title">{title}</h3><p class="card-copy">{copy}</p></div>'
                    )

        _section_heading(
            "A look at the flow",
            "Practice in a Clear, Focused Interface",
            "A visual preview of the question-and-answer experience. This illustration does not run an interview.",
        )
        with st.container(key="landing_experience_panel"):
            visual_col, explanation_col = st.columns([1.35, .9], gap="large", vertical_alignment="center")
            with visual_col:
                _html(
                    '<div class="soft-panel"><div class="demo-window">'
                    '<div class="demo-top"><span>Interview practice <span class="demo-status">· preview only</span></span>'
                    '<span class="demo-status">Text mode example</span></div>'
                    '<div class="demo-body"><div class="demo-avatar"><div class="mini-avatar"></div></div>'
                    '<div class="demo-content"><div class="demo-label">Example question</div>'
                    '<p class="demo-question">How have you handled a challenging problem in a recent project?</p>'
                    '<div class="demo-response">Your answer appears here when you practise in the app.</div>'
                    '<div class="progress-row"><span>Illustrative progress</span><span>—</span></div>'
                    '<div class="progress-track"><div class="progress-fill"></div></div>'
                    '</div></div></div></div>'
                )
            with explanation_col:
                _html(
                    '<p class="section-kicker">Practice with context</p>'
                    '<h3 class="section-title" style="font-size:1.65rem">Questions shaped around your next role.</h3>'
                    '<p class="section-copy">The app uses your selected role and extracted resume text to generate questions. Text answers are evaluated individually, and the report brings your feedback together.</p>'
                    '<p class="card-copy"><strong>Video option:</strong> the configured Beyond Presence flow opens in a separate tab and returns to the app for report generation.</p>'
                )

        _section_heading(
            "Illustrative report",
            "Turn Every Interview Into an Opportunity to Improve.",
            "The app calculates an overall practice score and category scores, then collects feedback from each evaluated answer.",
        )
        with st.container(key="landing_scorecard"):
            score_left, score_right = st.columns([.85, 1.15], gap="large")
            with score_left:
                _html(
                    '<div class="score-preview"><span class="sample-tag">Illustrative sample data</span>'
                    '<div class="score-total"><strong>Overall practice score</strong><span><b>—</b> <span style="color:#64748B;font-size:.7rem">/ 100</span></span></div>'
                    '<div class="score-list">'
                    '<div><div class="score-label"><span>Relevance</span><span>—</span></div><div class="score-bar"><i style="width:72%"></i></div></div>'
                    '<div><div class="score-label"><span>Accuracy</span><span>—</span></div><div class="score-bar"><i style="width:64%"></i></div></div>'
                    '<div><div class="score-label"><span>Clarity</span><span>—</span></div><div class="score-bar"><i style="width:82%"></i></div></div>'
                    '<div><div class="score-label"><span>Examples</span><span>—</span></div><div class="score-bar"><i style="width:58%"></i></div></div>'
                    '<div><div class="score-label"><span>Communication</span><span>—</span></div><div class="score-bar"><i style="width:76%"></i></div></div>'
                    '</div><p class="score-footnote">Bar lengths are decorative only; no candidate score is shown.</p></div>'
                )
            with score_right:
                _html(
                    '<div class="score-preview"><span class="sample-tag">Illustrative feedback</span>'
                    '<div class="review-note"><strong>Answer feedback · example</strong>Use one specific example to show the steps you took and the result.</div>'
                    '<div class="growth-note"><strong style="color:#111827">What the report can include</strong><br>Strengths, improvements, suggested revision topics and a practice recommendation.</div>'
                    '<p class="score-footnote">Skill-gap analysis and next-project recommendations are not currently generated by the app.</p></div>'
                )

        _section_heading(
            "Why practise here",
            "Build Confidence Through Deliberate Practice",
            anchor="about",
        )
        _cards([
            ("↻", "Practise on your schedule", "Start a practice session when you are ready and work through questions at your own pace."),
            ("◎", "Keep it role-relevant", "Questions use the target role and resume context you provide."),
            ("✓", "Use evidence-led feedback", "Review answer-specific strengths and areas to improve, not generic hiring promises."),
        ], "landing_reason")

        with st.container(key="landing_privacy"):
            _html(
                '<div class="privacy-band"><h3 class="privacy-title">A clear note on your information</h3>'
                '<p class="privacy-copy">Resume text and answers are sent to Groq for question generation and answer scoring. Video mode also sends your name, role and resume text to Beyond Presence to set up the interviewer.</p></div>'
            )

        with st.container(key="landing_cta"):
            copy_col, button_col = st.columns([2.6, 1], vertical_alignment="center")
            with copy_col:
                _html(
                    '<h2 class="cta-title">Your Dream Job Starts With Better Preparation.</h2>'
                    '<p class="cta-copy">Practise your answers, review the feedback, and decide what to work on next.</p>'
                )
            with button_col:
                with st.container(key="landing_cta_button"):
                    _dashboard_button("landing_final_start", "Start Practicing Now")

        with st.container(key="landing_footer"):
            _html(
                '<div id="contact"></div><footer class="footer-grid">'
                '<div><div class="brand-lockup"><span class="brand-icon">AI</span><span>AI Interviewer</span></div>'
                '<p class="footer-description">A personal interview practice app that uses your resume and target role to prepare questions and provide answer feedback.</p></div>'
                '<div><p class="footer-heading">EXPLORE</p><nav class="footer-links">'
                '<a href="#features">Features</a><a href="#how-it-works">How It Works</a><a href="#about">About</a></nav></div>'
                '<div><p class="footer-heading">PROJECT</p><nav class="footer-links">'
                '<a href="#contact">Contact</a><span style="color:#64748B;font-size:.75rem">Independent personal project</span></nav></div>'
                '</footer><p class="copyright">© 2026 AI Interviewer. A practice tool, not a hiring assessment.</p>'
            )
