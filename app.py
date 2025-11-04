import streamlit as st
from datetime import datetime

# ------------------------------------------------------------------
# TERJEMAHAN LENGKAP (ID & EN)
# ------------------------------------------------------------------
TRANSLATE = {
    "id": {
        "page_title": "Portofolio | M Feby Khoiru Sidqi",
        "hello": "Halo, Saya {}",
        "subtitle": "{} | {}",
        "about": "Tentang Saya",
        "about_desc": """
- Lahir: {}
- Pendidikan: {} - {} ({})
- Sedang belajar: {}
- Fun fact: Saya bisa {}!""",
        "experience": "Pengalaman Kerja",
        "education": "Pendidikan",
        "skills": "Keterampilan",
        "tech": "Teknis",
        "soft": "Soft Skills",
        "projects": "Proyek Unggulan",
        "contact": "Hubungi Saya",
        "download_cv": "Unduh CV (PDF)",
        "footer": "© {} M Feby Khoiru Sidqi • Dibuat dengan ❤️ Streamlit"
    },
    "en": {
        "page_title": "Portfolio | M Feby Khoiru Sidqi",
        "hello": "Hi, I'm {}",
        "subtitle": "{} | {}",
        "about": "About Me",
        "about_desc": """
- Born: {}
- Education: {} - {} ({})
- Currently learning: {}
- Fun fact: I can {}!""",
        "experience": "Work Experience",
        "education": "Education",
        "skills": "Skills",
        "tech": "Technical",
        "soft": "Soft Skills",
        "projects": "Featured Projects",
        "contact": "Contact Me",
        "download_cv": "Download CV (PDF)",
        "footer": "© {} M Feby Khoiru Sidqi • Built with ❤️ Streamlit"
    }
}

# ------------------------------------------------------------------
# DATA PRIBADI
# ------------------------------------------------------------------
DATA = {
    "name": "M Feby Khoiru Sidqi",
    "profession_id": "Software Engineer",
    "profession_en": "Software Engineer",
    "location": "Jakarta, Indonesia",
    "birth": "15 Februari 1998",
    "university": "Universitas Indonesia",
    "major_id": "Teknik Informatika",
    "major_en": "Computer Science",
    "grad_year": "2023",
    "learning": "Machine Learning, Cloud, DevOps",
    "fun_fact_id": "menyelesaikan Rubik 3×3 < 30 detik",
    "fun_fact_en": "solve 3×3 Rubik's cube in < 30s",
    "email": "mfebykhoirus@gmail.com",
    "linkedin": "https://linkedin.com/in/mfebykhoirus",
    "github": "https://github.com/mfebykhoirus",
    "cv_file": "CV_MFebyKhoiruSidqi.pdf"
}

# ------------------------------------------------------------------
# PILIH BAHASA & TEMA
# ------------------------------------------------------------------
lang = st.sidebar.selectbox(
    "Bahasa / Language",
    options=["id", "en"],
    format_func=lambda x: "Indonesia" if x == "id" else "English"
)
_ = TRANSLATE[lang]

# Dark mode toggle
dark_mode = st.sidebar.checkbox("Dark Mode", value=True)

# ------------------------------------------------------------------
# CUSTOM CSS – DESAIN MODERN & RESPONSIF
# ------------------------------------------------------------------
st.markdown(f"""
<style>
    .main {{
        padding: 2rem;
        background: {'#0e1117' if dark_mode else '#ffffff'};
        color: {'#fafafa' if dark_mode else '#1e1e1e'};
    }}
    .stApp {{
        background: {'#0e1117' if dark_mode else '#f8f9fa'};
    }}
    .header-title {{
        font-size: 2.8rem;
        font-weight: 700;
        background: linear-gradient(90deg, #00D4B2, #0078D4);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    }}
    .subtitle {{
        font-size: 1.3rem;
        color: {'#aaaaaa' if dark_mode else '#666666'};
        margin-bottom: 1rem;
    }}
    .section {{
        background: {'#1a1d24' if dark_mode else '#ffffff'};
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        margin-bottom: 1.5rem;
        border: 1px solid {'#2d2d2d' if dark_mode else '#e0e0e0'};
    }}
    .skill-bar {{
        background: {'#2d2d2d' if dark_mode else '#e0e0e0'};
        border-radius: 8px;
        height: 8px;
    }}
    .stProgress .st-bo {{
        background: linear-gradient(90deg, #00D4B2, #0078D4);
    }}
    .contact-link {{
        color: #00D4B2 !important;
        font-weight: 500;
    }}
    .footer {{
        text-align: center;
        padding: 2rem;
        color: {'#666' if dark_mode else '#999'};
        font-size: 0.9rem;
    }}
</style>
""", unsafe_allow_html=True)

# ------------------------------------------------------------------
# KONFIGURASI HALAMAN
# ------------------------------------------------------------------
st.set_page_config(
    page_title=_.get("page_title"),
    page_icon="rocket",
    layout="centered"
)

# ------------------------------------------------------------------
# HEADER
# ------------------------------------------------------------------
col1, col2 = st.columns([1, 3])
with col1:
    st.image("sidqi-profil.png", width=130)
with col2:
    st.markdown(f"<div class='header-title'>{_.get('hello').format(DATA['name'])}</div>", unsafe_allow_html=True)
    profession = DATA["profession_en"] if lang == "en" else DATA["profession_id"]
    st.markdown(f"<div class='subtitle'>{_.get('subtitle').format(profession, DATA['location'])}</div>", unsafe_allow_html=True)
    desc = "Saya adalah pengembang perangkat lunak yang suka membangun solusi kreatif dan terus belajar teknologi baru." if lang == "id" else "I'm a software developer passionate about building creative solutions and learning new tech."
    st.write(desc)

st.markdown("---")

# ------------------------------------------------------------------
# TENTANG SAYA
# ------------------------------------------------------------------
with st.container():
    st.markdown(f"<div class='section'><h3>{_.get('about')}</h3>", unsafe_allow_html=True)
    st.write(
        _.get("about_desc").format(
            DATA["birth"],
            DATA["university"],
            DATA["major_en"] if lang == "en" else DATA["major_id"],
            DATA["grad_year"],
            DATA["learning"],
            DATA["fun_fact_en"] if lang == "en" else DATA["fun_fact_id"]
        )
    )
    
    # Download CV
    if DATA["cv_file"]:
        try:
            with open(DATA["cv_file"], "rb") as f:
                st.download_button(
                    label=f"Download CV (PDF)",
                    data=f,
                    file_name=DATA["cv_file"],
                    mime="application/pdf",
                    help="Klik untuk mengunduh CV dalam format PDF"
                )
        except:
            st.warning("File CV tidak ditemukan. Letakkan CV_MFebyKhoiruSidqi.pdf di folder yang sama.")
    st.markdown("</div>", unsafe_allow_html=True)

# ------------------------------------------------------------------
# PENGALAMAN KERJA
# ------------------------------------------------------------------
st.markdown(f"<div class='section'><h3>{_.get('experience')}</h3>", unsafe_allow_html=True)
exp_list = [
    {
        "job_id": "Software Engineer", "job_en": "Software Engineer",
        "company": "PT. Teknologi Maju",
        "period_id": "2023 – Sekarang", "period_en": "2023 – Present",
        "desc_id": ["Membangun aplikasi web Django + React", "Optimasi performa backend 40%"],
        "desc_en": ["Built Django + React web apps", "Improved backend performance by 40%"]
    },
    {
        "job_id": "Data Analyst Intern", "job_en": "Data Analyst Intern",
        "company": "Startup XYZ",
        "period_id": "2022 – 2023", "period_en": "2022 – 2023",
        "desc_id": ["Analisis data penjualan", "Dashboard interaktif Tableau"],
        "desc_en": ["Sales data analysis", "Interactive Tableau dashboards"]
    }
]

for exp in exp_list:
    job = exp["job_en"] if lang == "en" else exp["job_id"]
    period = exp["period_en"] if lang == "en" else exp["period_id"]
    desc = exp["desc_en"] if lang == "en" else exp["desc_id"]
    
    st.markdown(f"**{job}**")
    st.caption(f"*{exp['company']} • {period}*")
    for d in desc:
        st.write(f"• {d}")
    st.markdown("---")
st.markdown("</div>", unsafe_allow_html=True)

# ------------------------------------------------------------------
# PENDIDIKAN
# ------------------------------------------------------------------
st.markdown(f"<div class='section'><h3>{_.get('education')}</h3>", unsafe_allow_html=True)
major = DATA["major_en"] if lang == "en" else DATA["major_id"]
st.write(f"**S1 {major}**  \n{ DATA['university'] }  \n2019 – { DATA['grad_year'] }  \nGPA: 3.85/4.00")
st.markdown("</div>", unsafe_allow_html=True)

# ------------------------------------------------------------------
# KETERAMPILAN
# ------------------------------------------------------------------
st.markdown(f"<div class='section'><h3>{_.get('skills')}</h3>", unsafe_allow_html=True)
st.write(f"**{_.get('tech')}**")
skills = {"Python": 90, "JavaScript": 75, "SQL": 80, "Streamlit": 85, "Git": 88}
cols = st.columns(len(skills))
for i, (skill, level) in enumerate(skills.items()):
    with cols[i]:
        st.write(f"**{skill}**")
        st.progress(level / 100)

soft = "Public Speaking, Teamwork, Problem Solving" if lang == "en" else "Public Speaking, Kerja Tim, Pemecahan Masalah"
st.write(f"**{_.get('soft')}:** {soft}")
st.markdown("</div>", unsafe_allow_html=True)

# ------------------------------------------------------------------
# PROYEK
# ------------------------------------------------------------------
st.markdown(f"<div class='section'><h3>{_.get('projects')}</h3>", unsafe_allow_html=True)
projects = [
    {
        "name_id": "TodoSync App", "name_en": "TodoSync App",
        "desc_id": "Aplikasi todo real-time dengan Streamlit + SQLite", 
        "desc_en": "Real-time todo app using Streamlit + SQLite",
        "link": "https://github.com/mfebykhoirus/todo-app"
    },
    {
        "name_id": "Sentiment Analyzer", "name_en": "Sentiment Analyzer",
        "desc_id": "NLP untuk analisis ulasan produk", 
        "desc_en": "NLP for product review sentiment analysis",
        "link": "https://github.com/mfebykhoirus/sentiment"
    }
]

for p in projects:
    name = p["name_en"] if lang == "en" else p["name_id"]
    desc = p["desc_en"] if lang == "en" else p["desc_id"]
    st.markdown(f"**[{name}]({p['link']})**")
    st.caption(desc)
st.markdown("</div>", unsafe_allow_html=True)

# ------------------------------------------------------------------
# KONTAK (TANPA FORM – LEBIH STABIL)
# ------------------------------------------------------------------
st.markdown(f"<div class='section'><h3>{_.get('contact')}</h3>", unsafe_allow_html=True)
st.markdown(f"""
<span class='contact-link'>Email</span>: [{DATA['email']}](mailto:{DATA['email']})  
<span class='contact-link'>LinkedIn</span>: [{DATA['linkedin']}]({DATA['linkedin']})  
<span class='contact-link'>GitHub</span>: [{DATA['github']}]({DATA['github']})
""")
st.markdown("</div>", unsafe_allow_html=True)

# ------------------------------------------------------------------
# FOOTER
# ------------------------------------------------------------------
year = datetime.now().year
st.markdown(f"<div class='footer'>{_.get('footer').format(year)}</div>", unsafe_allow_html=True)