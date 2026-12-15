import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Mubara Saleem | Portfolio",
    page_icon="∑",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Portfolio links supplied by Mubara Saleem
LINKS = {
    "linkedin": "https://www.linkedin.com/in/mubara-saleem-70504a310",
    "github": "https://github.com/Mubara-saleem",
    "email": "mailto:mubarasaleem55@gmail.com",
    "quiz": "https://quize-management--system-chyytpogiixwhrp7cufd9q.streamlit.app/",
    "ai_studio": "https://ai.studio/apps/39241396-657a-4427-afd2-4353942b10c9",
    "secure_messaging": "https://secure-messaging-application.vercel.app/",
    "crypto_ai": "https://ai.studio/apps/e9f66693-3cc8-4acd-a44f-9b5638901309?fullscreenApplet=true",
    "n8n_1": "https://mubarasaleem-1.app.n8n.cloud/assistant/8ab8c3b6-1c36-4a36-b160-fb26adeb03b8",
    "n8n_2": "https://mubarasaleem-1.app.n8n.cloud/assistant/7b3fcd2a-bd9e-4f3e-ae3b-aa5eac4b4698",
    "n8n_3": "https://mubarasaleem-1.app.n8n.cloud/assistant/19db1ba9-5b6c-4b9c-8688-d494fe8daf96",
    "n8n_4": "https://mubara1.app.n8n.cloud/assistant/cf6e6005-70d5-44a8-bbee-9a6e4aa6a15a",
    "zapier": "https://zapier.com/editor/388199176/published",
}

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
:root { color-scheme: dark; }
.stApp { background: #0b1020; color: #f4f6ff; font-family: 'DM Sans', sans-serif; }
header[data-testid="stHeader"] { background: rgba(11,16,32,.8); }
.block-container { max-width: 1120px; padding-top: 1.4rem; padding-bottom: 3rem; }
h1,h2,h3 { font-family: 'Manrope', sans-serif !important; letter-spacing: -.7px; }
.hero { padding: 5rem 0 4rem; }
.eyebrow { color:#aa98ff; font-size:.72rem; letter-spacing:2px; font-weight:700; }
.hero h1 { font-size: clamp(3rem,7vw,5.3rem); line-height:1.05; margin:.35rem 0 1rem; }
.gradient { background:linear-gradient(100deg,#b9a4ff,#7a9cff 65%,#78d8d0); -webkit-background-clip:text; color:transparent; }
.hero-sub { color:#dce1f2; font-size:1.35rem; font-weight:600; max-width:680px; }
.muted { color:#aab3ca; }
.panel { background:linear-gradient(145deg,#171f38,#11182a); border:1px solid #ffffff18; border-radius:16px; padding:1.25rem; height:100%; }
.project-art { border-radius:12px; padding:1.3rem; min-height:135px; display:flex; flex-direction:column; justify-content:center; align-items:center; margin-bottom:1rem; }
.purple {background:radial-gradient(circle at 70% 25%,#7257bf,#28214c 65%,#17172f);}
.blue {background:radial-gradient(circle at 70% 25%,#367aa2,#172f50 70%);}
.green {background:radial-gradient(circle at 70% 25%,#438b7a,#173b3a 70%);}
.project-art b {font:800 2.1rem 'Manrope';}
.project-art small {font-size:.65rem;letter-spacing:2px;color:#ffffffb5;}
.tag {display:inline-block;background:#ffffff12;border:1px solid #ffffff12;color:#c7cde0;border-radius:20px;padding:.22rem .55rem;font-size:.68rem;margin:.2rem .2rem .2rem 0;}
a { color:#c2b3ff !important; text-decoration:none !important; font-weight:600; }
a:hover { color:white !important; }
hr { border-color:#ffffff20 !important; }
div[data-testid="stMetric"] {background:#ffffff08;padding:1rem;border:1px solid #ffffff15;border-radius:12px;}
div.stButton > button {border-radius:9px;border:1px solid #a18bff66;background:#8c6cff;color:white;font-weight:700;}
footer {visibility:hidden;}
</style>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="hero">
  <div class="eyebrow">MATHEMATICS · AI · TECHNOLOGY</div>
  <div style="color:#aeb6ce;margin-top:1.4rem;">Hello, I'm</div>
  <h1>Mubara <span class="gradient">Saleem.</span></h1>
  <div class="hero-sub">Connecting mathematical thinking with <span class="gradient">practical technology.</span></div>
  <p class="muted" style="max-width:720px;margin-top:1rem;">
  I’m a final-year BS Mathematics student interested in mathematical modelling, artificial intelligence,
  data analysis, cryptography and building useful digital applications.
  </p>
</div>
""", unsafe_allow_html=True)

c1,c2,c3 = st.columns(3)
with c1: st.metric("Academic focus", "Mathematics")
with c2: st.metric("Technology interests", "AI & Data")
with c3: st.metric("Location", "Multan, Pakistan")

st.divider()
st.markdown('<div class="eyebrow">01 / ABOUT ME</div><h2>Curious by nature. <span class="gradient">Analytical by approach.</span></h2>', unsafe_allow_html=True)
left,right = st.columns([1.6,1])
with left:
    st.write("I enjoy exploring how mathematical concepts can help explain real-world problems and support better decisions.")
    st.write("My BS Mathematics studies have introduced me to optimization theory, game theory, cryptography and mathematical modelling. Alongside my academic work, I am developing practical skills in Python, data analysis, SQL, machine learning and AI-powered application building.")
    st.write("I value clear problem-solving, continuous learning and projects that connect academic knowledge with practical needs.")
with right:
    st.markdown("""<div class="panel"><div class="eyebrow">EDUCATION</div><h3>BS Mathematics</h3>
    <p>Bahauddin Zakariya University</p><p class="muted">Multan, Pakistan · Final-year student</p>
    <hr><span style="color:#86d9b5;font-size:.72rem;letter-spacing:1.5px;">CURRENTLY STUDYING</span></div>""", unsafe_allow_html=True)

st.divider()
st.markdown('<div class="eyebrow">02 / SKILLS & INTERESTS</div><h2>What I’m <span class="gradient">exploring.</span></h2>', unsafe_allow_html=True)
skill_data = [
    ("∑","Mathematical Modelling","Representing real-world systems using mathematical relationships."),
    ("◇","Optimization Theory","Exploring effective solutions under constraints."),
    ("♟","Game Theory","Studying strategic decisions and interactions."),
    ("⌁","Machine Learning","Learning how models identify patterns in data."),
    ("⟡","Cryptography","Exploring finite fields and encryption concepts."),
    ("▦","Data & Programming","Developing skills in Python, SQL and data analysis."),
]
cols = st.columns(3)
for i,(icon,title,desc) in enumerate(skill_data):
    with cols[i%3]:
        st.markdown(f'<div class="panel" style="margin-bottom:1rem;"><div style="font-size:1.8rem;color:#b9a4ff;">{icon}</div><h3>{title}</h3><p class="muted">{desc}</p></div>', unsafe_allow_html=True)

st.divider()
st.markdown('<div class="eyebrow">03 / ACADEMIC & TECHNICAL WORK</div><h2>Selected <span class="gradient">projects.</span></h2><p class="muted">Project summaries distinguish concepts, academic work and learning projects.</p>', unsafe_allow_html=True)
projects = [
    ("purple","AI & DATA","DataSense AI","An AI-assisted data analysis concept designed to help users explore datasets, identify patterns and communicate insights through a dashboard.",["Data Analysis","AI","Dashboard"],"Project concept / development"),
    ("blue","MATHEMATICS","Finite Fields & Cryptography","An exploration of finite-field arithmetic, polynomial operations and mathematical ideas used in cryptography.",["Finite Fields","Polynomials","Cryptography"],"Academic exploration"),
    ("green","MACHINE LEARNING","Stockout Risk Prediction","A data-driven study of classification methods for estimating stockout risk using inventory-related features.",["Logistic Regression","Data","Prediction"],"Learning project"),
]
pc = st.columns(3)
for col,(color,category,title,desc,tags,status) in zip(pc,projects):
    with col:
        tag_html = "".join(f'<span class="tag">{t}</span>' for t in tags)
        st.markdown(f'<div class="panel"><div class="project-art {color}"><small>{category}</small><b>{title.split()[0]}</b><small>PROJECT PORTFOLIO</small></div><div class="eyebrow">{category}</div><h3>{title}</h3><p class="muted">{desc}</p>{tag_html}<p style="color:#86d9b5;font-size:.75rem;margin-top:.7rem;">{status}</p></div>', unsafe_allow_html=True)

st.divider()
st.markdown('<div class="eyebrow">04 / LIVE APPLICATIONS</div><h2>Explore my <span class="gradient">applications.</span></h2><p class="muted">Open a live demo to explore each application. Some services may require sign-in.</p>', unsafe_allow_html=True)
apps = [
    ("Quiz Management System","Streamlit application for managing quiz-related activities.",LINKS["quiz"],"STREAMLIT APPLICATION"),
    ("AI Studio Project","An AI application prototype shared through Google AI Studio.",LINKS["ai_studio"],"GOOGLE AI STUDIO"),
    ("Secure Messaging Application","A web-based messaging interface focused on a simple communication experience.",LINKS["secure_messaging"],"WEB APPLICATION"),
    ("Cryptography AI Application","An interactive learning experiment connecting AI tools with cryptography concepts.",LINKS["crypto_ai"],"AI · CRYPTOGRAPHY"),
]
ac = st.columns(2)
for i,(title,desc,url,kind) in enumerate(apps):
    with ac[i%2]:
        st.markdown(f'<div class="panel" style="margin-bottom:1rem;"><div class="eyebrow">{kind}</div><h3>{title}</h3><p class="muted">{desc}</p><a href="{url}" target="_blank">Open application ↗</a></div>', unsafe_allow_html=True)

st.divider()
st.markdown('<div class="eyebrow">05 / AUTOMATION & WORKFLOWS</div><h2>Workflow <span class="gradient">experiments.</span></h2><p class="muted">A separate space for workflow assistants and automation experiments.</p>', unsafe_allow_html=True)
workflows = [
    ("n8n Assistant 01",LINKS["n8n_1"],"n8n · ASSISTANT 01"),
    ("n8n Assistant 02",LINKS["n8n_2"],"n8n · ASSISTANT 02"),
    ("n8n Assistant 03",LINKS["n8n_3"],"n8n · ASSISTANT 03"),
    ("n8n Assistant 04",LINKS["n8n_4"],"n8n · ASSISTANT 04"),
    ("Zapier Published Workflow",LINKS["zapier"],"ZAPIER · PUBLISHED WORKFLOW"),
]
wc = st.columns(3)
for i,(title,url,kind) in enumerate(workflows):
    with wc[i%3]:
        st.markdown(f'<div class="panel" style="margin-bottom:1rem;"><div class="eyebrow">{kind}</div><h3>{title}</h3><a href="{url}" target="_blank">Open workflow ↗</a></div>', unsafe_allow_html=True)

st.divider()
st.markdown('<div class="eyebrow">06 / CONTACT</div><h2>Let’s connect and <span class="gradient">collaborate.</span></h2><p class="muted">Open to academic conversations, learning opportunities and project collaborations.</p>', unsafe_allow_html=True)
c1,c2,c3 = st.columns(3)
with c1: st.markdown(f'**Email**  \\n[{ "mubarasaleem55@gmail.com" }]({LINKS["email"]})')
with c2: st.markdown(f'**GitHub**  \\n[github.com/Mubara-saleem]({LINKS["github"]})')
with c3: st.markdown(f'**LinkedIn**  \\n[Professional profile]({LINKS["linkedin"]})')
st.caption("© " + str(__import__("datetime").datetime.now().year) + " Mubara Saleem · Personal portfolio")
