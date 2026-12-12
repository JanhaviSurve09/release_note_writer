import json
import streamlit as st

from backend.generator import generate_release_notes


st.set_page_config(
    page_title="Release Note Writer",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# -------------------- CUSTOM DESIGN --------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #0B1120;
    --panel: #111C30;
    --panel2: #16243A;
    --border: #263650;
    --text: #EDF3FC;
    --muted: #91A1B8;
    --blue: #72A9F5;
}

.stApp {
    background: var(--bg);
    color: var(--text);
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 1080px;
    padding-top: 2.2rem;
    padding-bottom: 4rem;
}

header[data-testid="stHeader"] {
    background: transparent;
}

#MainMenu, footer {
    visibility: hidden;
}

.brand {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 3.5rem;
}

.brand-icon {
    width: 42px;
    height: 42px;
    border-radius: 12px;
    background: #1B3456;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 21px;
    border: 1px solid #34547D;
}

.brand-name {
    font-size: 19px;
    font-weight: 750;
    color: #F1F5FC;
}

.hero-label {
    color: #83B6FF;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 13px;
}

.hero-title {
    color: #F1F5FC;
    font-size: clamp(34px, 5vw, 48px);
    font-weight: 800;
    letter-spacing: -1.8px;
    line-height: 1.15;
    margin-bottom: 15px;
}

.hero-description {
    color: var(--muted);
    font-size: 16px;
    line-height: 1.7;
    max-width: 660px;
    margin-bottom: 2.5rem;
}

.panel {
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 24px;
    margin-bottom: 22px;
}

.section-kicker {
    color: #EAF2FF;
    font-size: 18px;
    font-weight: 700;
    letter-spacing: 0.3px;
    margin-bottom: 5px;
}

.panel-title {
    font-size: 18px;
    font-weight: 700;
    color: var(--text);
    margin-bottom: 5px;
}

.panel-description {
    color: var(--muted);
    font-size: 13px;
    margin-bottom: 18px;
}

.result-card {
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 21px;
    margin: 12px 0;
}

.result-heading {
    font-size: 17px;
    font-weight: 700;
    color: #EAF2FF;
    margin-bottom: 12px;
}

.result-item {
    color: #C5D2E5;
    font-size: 14px;
    line-height: 1.7;
    padding: 5px 0;
}

.stTextArea textarea {
    background: #0B1527 !important;
    color: #DCE8FA !important;
    border: 1px solid #30425F !important;
    border-radius: 10px !important;
    font-family: monospace !important;
    font-size: 13px !important;
}

.stTextArea textarea:focus {
    border-color: #72A9F5 !important;
    box-shadow: 0 0 0 1px #72A9F5 !important;
}

.stButton > button {
    background: #3979C9;
    color: white;
    border: 1px solid #508DDC;
    border-radius: 9px;
    min-height: 46px;
    font-weight: 700;
    transition: 0.2s ease;
}

.stButton > button:hover {
    background: #4A8DDF;
    border-color: #78B1F5;
    color: white;
}

/* Keep expanders readable in the dark theme */
div[data-testid="stExpander"] {
    background-color: #111C30 !important;
    border: 1px solid #263650 !important;
    border-radius: 10px !important;
}

div[data-testid="stExpander"] details,
div[data-testid="stExpander"] summary {
    background-color: #111C30 !important;
    color: #EDF3FC !important;
}

div[data-testid="stExpander"] summary p,
div[data-testid="stExpander"] summary span,
div[data-testid="stExpander"] summary svg {
    color: #EDF3FC !important;
    fill: #EDF3FC !important;
}

div[data-testid="stExpander"] [data-testid="stMarkdownContainer"] p {
    color: #DCE8FA !important;
}


.stDownloadButton > button {
    background: #16243A;
    color: #DCE8FA;
    border: 1px solid #354967;
    border-radius: 9px;
    min-height: 43px;
    font-weight: 600;
}

.stDownloadButton > button:hover {
    background: #203653;
    color: white;
    border-color: #72A9F5;
}

div[data-testid="stMetric"] {
    background: #142239;
    border: 1px solid #293D5B;
    border-radius: 12px;
    padding: 15px;
}

div[data-testid="stMetricLabel"] {
    color: #FFFFFF !important;
    font-weight: 600;
}

div[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
    font-weight: 750;
}

hr {
    border-color: #263650;
}

.footer {
    text-align: center;
    color: #72829A;
    font-size: 12px;
    padding-top: 30px;
}


/* Strong contrast fix for metric cards */
div[data-testid="stMetric"] label,
div[data-testid="stMetric"] label p,
div[data-testid="stMetricLabel"],
div[data-testid="stMetricLabel"] p,
div[data-testid="stMetricValue"],
div[data-testid="stMetricValue"] div,
div[data-testid="stMetricValue"] span {
    color: #FFFFFF !important;
    opacity: 1 !important;
    font-weight: 700 !important;
}

/* Consistent section heading typography */
.section-kicker {
    color: #FFFFFF !important;
    font-size: 18px !important;
    font-weight: 700 !important;
    letter-spacing: 0.3px !important;
    text-transform: none !important;
}

</style>
""", unsafe_allow_html=True)


# -------------------- HEADER --------------------

st.markdown("""
<div class="brand">
    <div class="brand-icon">📝</div>
    <div class="brand-name">Release Note Writer</div>
</div>

<div class="hero-label">AI-POWERED DEVELOPER TOOL</div>

<div class="hero-title">
    From Git commits to<br>clear release notes.
</div>

<div class="hero-description">
    Turn technical commit messages into structured,
    user-friendly software release notes.
    Spend less time writing and more time building.
</div>
""", unsafe_allow_html=True)


# -------------------- INPUT --------------------

st.markdown("""
<div class="panel">
    <div class="section-kicker">01 &nbsp; Commit messages</div>
    <div class="panel-description">
        Paste your Git commit messages below. Enter one commit per line.
    </div>
</div>
""", unsafe_allow_html=True)

sample_commits = """feat: add Google login authentication
fix: resolve password reset email issue
perf: improve dashboard loading speed
feat: add profile picture upload"""

commit_text = st.text_area(
    "Commit messages",
    value=st.session_state.get("commit_text", sample_commits),
    height=190,
    label_visibility="collapsed",
    placeholder="feat: add user login\nfix: resolve login error"
)

st.session_state["commit_text"] = commit_text

col_info, col_count = st.columns([3, 1])

with col_info:
    st.caption("Supported format: feat, fix, perf and refactor commits.")

with col_count:
    count = len([x for x in commit_text.splitlines() if x.strip()])
    st.caption(f"{count} commit(s) entered")

generate_button = st.button(
    "✦  Generate Release Notes",
    type="primary",
    use_container_width=True
)


# -------------------- GENERATION --------------------

if generate_button:
    commits = [
        line.strip()
        for line in commit_text.splitlines()
        if line.strip()
    ]

    if not commits:
        st.warning("Please enter at least one commit message.")

    else:
        with st.spinner("AI is analysing your commits..."):
            try:
                result = generate_release_notes(commits)
                st.session_state["release_result"] = result

            except ValueError as error:
                st.error(str(error))

            except RuntimeError as error:
                st.error(str(error))

            except Exception as error:
                st.error("Something went wrong while generating release notes.")
                st.caption(str(error))


# -------------------- RESULTS --------------------

if "release_result" in st.session_state:
    result = st.session_state["release_result"]

    st.divider()

    st.markdown("""
    <div class="section-kicker">02 &nbsp; Generated Output</div>
    """, unsafe_allow_html=True)

    st.markdown(f"## {result.title}")
    st.write(result.summary)

    feature_count = sum(
        len(section.items) for section in result.sections
    )

    metric1, metric2, metric3 = st.columns(3)

    with metric1:
        st.metric("Categories", len(result.sections))

    with metric2:
        st.metric("Release updates", feature_count)

    with metric3:
        st.metric("Warnings", len(result.warnings))

    for section in result.sections:
        items_html = "".join(
            f'<div class="result-item">• {item}</div>'
            for item in section.items
        )

        st.markdown(
            f"""
            <div class="result-card">
                <div class="result-heading">
                    {section.category}
                </div>
                {items_html}
            </div>
            """,
            unsafe_allow_html=True
        )

    if result.uncertainties:
        with st.expander("View uncertainties"):
            for item in result.uncertainties:
                st.write(f"• {item}")

    if result.warnings:
        with st.expander("View warnings"):
            for item in result.warnings:
                st.write(f"• {item}")

    # -------------------- EXPORT --------------------

    st.markdown("### Export release notes")

    result_data = result.model_dump()

    markdown_output = f"# {result.title}\n\n{result.summary}\n"

    for section in result.sections:
        markdown_output += f"\n## {section.category}\n"
        for item in section.items:
            markdown_output += f"- {item}\n"

    if result.uncertainties:
        markdown_output += "\n## Uncertainties\n"
        for item in result.uncertainties:
            markdown_output += f"- {item}\n"

    if result.warnings:
        markdown_output += "\n## Warnings\n"
        for item in result.warnings:
            markdown_output += f"- {item}\n"

    export1, export2 = st.columns(2)

    with export1:
        st.download_button(
            "↓  Download Markdown",
            data=markdown_output,
            file_name="release_notes.md",
            mime="text/markdown",
            use_container_width=True
        )

    with export2:
        st.download_button(
            "↓  Download JSON",
            data=json.dumps(result_data, indent=2),
            file_name="release_notes.json",
            mime="application/json",
            use_container_width=True
        )


# -------------------- FOOTER --------------------

st.markdown("""
<div class="footer">
    RELEASE NOTE WRITER &nbsp;·&nbsp;
    Built with Python, Streamlit, Groq, Ollama and Pydantic
</div>
""", unsafe_allow_html=True)
