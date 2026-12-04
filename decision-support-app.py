import streamlit as st
import json
import os
import requests
import urllib.parse

# Set page configuration
st.set_page_config(
    page_title="EduPractice Lab: AI Scenarios for Educators & School Leaders",
    page_icon="🏫",
    layout="wide",
    initial_sidebar_state="expanded"
)


for _key, _default in {
    "crisis_text": "",
    "last_crisis_text": "",
    "last_crisis_output": None,
}.items():
    if _key not in st.session_state:
        st.session_state[_key] = _default

# Custom Styling for modern premium visual identity (Adaptive Light & Dark Mode)
st.markdown("""
<style>
    /* Hide toolbar/menu/footer while keeping mobile sidebar toggle accessible */
    #MainMenu {
        visibility: hidden;
    }
    footer {
        visibility: hidden;
        display: none !important;
    }
    [data-testid="stToolbar"] {
        display: none !important;
    }
    [data-testid="stHeader"] {
        background-color: transparent !important;
    }

    /* ================= LIGHT MODE (DEFAULT) ================= */
    [data-testid="stAppViewContainer"] {
        background-color: #f8fafc;
        background-image: radial-gradient(#cbd5e1 0.8px, transparent 0.8px), radial-gradient(#cbd5e1 0.8px, #f8fafc 0.8px);
        background-size: 24px 24px;
        background-position: 0 0, 12px 12px;
        color: #0f172a;
    }
    
    [data-testid="stSidebar"] {
        background-color: #0f172a !important;
        border-right: 1px solid #1e293b;
    }
    [data-testid="stSidebar"] .stMarkdown,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] label {
        color: #f1f5f9 !important;
    }
    [data-testid="stSidebarNav"] {
        background-color: #0f172a !important;
    }
    
    .card {
        padding: 2rem;
        border-radius: 16px;
        background-color: #ffffff;
        color: #0f172a;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.05), 0 4px 6px -2px rgba(0, 0, 0, 0.02);
        border: 1px solid #e2e8f0;
        border-left: 6px solid #2563eb;
        margin-bottom: 2rem;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    }
    .card:hover {
        transform: translateY(-4px);
        box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.08), 0 10px 10px -5px rgba(0, 0, 0, 0.03);
        border-color: #cbd5e1;
    }
    .card-title {
        font-size: 1.45rem;
        color: #1e3a8a;
        font-weight: 750;
        margin-bottom: 0.75rem;
        letter-spacing: -0.3px;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }

    
    .highlight {
        background-color: #f8fafc;
        border: 1px solid #e2e8f0;
        padding: 1.25rem;
        border-radius: 8px;
        font-family: 'JetBrains Mono', 'Fira Code', Consolas, monospace;
        font-size: 0.9rem;
        color: #334155;
    }
    
    .stExpander {
        border-radius: 12px !important;
        background-color: #ffffff !important;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.01), 0 2px 4px -1px rgba(0, 0, 0, 0.005) !important;
        border: 1px solid #e2e8f0 !important;
        margin-bottom: 0.75rem !important;
        transition: all 0.2s ease !important;
    }
    .stExpander:hover {
        border-color: #cbd5e1 !important;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.03) !important;
    }
    
    .stTabs [data-baseweb="tab-list"] {
        gap: 12px;
        background-color: #f1f5f9;
        padding: 8px;
        border-radius: 12px;
        border: 1px solid #e2e8f0;
    }
    .stTabs [data-baseweb="tab"] {
        padding: 8px 16px !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        color: #475569 !important;
        background-color: transparent !important;
        transition: all 0.2s ease !important;
        border: none !important;
    }
    .stTabs [data-baseweb="tab"]:hover {
        color: #1e3a8a !important;
        background-color: #ffffff !important;
    }
    .stTabs [aria-selected="true"] {
        background-color: #ffffff !important;
        color: #1e3a8a !important;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05) !important;
    }

    /* ================= DARK MODE OVERRIDES ================= */
    @media (prefers-color-scheme: dark) {
        [data-testid="stAppViewContainer"] {
            background-color: #0b1120 !important;
            background-image: radial-gradient(#1e293b 0.8px, transparent 0.8px), radial-gradient(#1e293b 0.8px, #0b1120 0.8px) !important;
            color: #f1f5f9 !important;
        }
        .card {
            background-color: #1e293b !important;
            color: #f1f5f9 !important;
            border: 1px solid #334155 !important;
            border-left: 6px solid #3b82f6 !important;
        }
        .card p, .card span, .card li, .card div {
            color: #cbd5e1 !important;
        }
        .card-title {
            color: #93c5fd !important;
        }
        .highlight {
            background-color: #0f172a !important;
            border-color: #334155 !important;
            color: #e2e8f0 !important;
        }
        .stExpander {
            background-color: #1e293b !important;
            border-color: #334155 !important;
        }
        .stTabs [data-baseweb="tab-list"] {
            background-color: #1e293b !important;
            border-color: #334155 !important;
        }
        .stTabs [data-baseweb="tab"] {
            color: #94a3b8 !important;
        }
        .stTabs [data-baseweb="tab"]:hover,
        .stTabs [aria-selected="true"] {
            background-color: #0f172a !important;
            color: #93c5fd !important;
        }
    }
    
    /* Spruce up Streamlit main buttons */
    div.stButton > button {
        background: linear-gradient(135deg, #1e3a8a 0%, #2563eb 100%) !important;
        color: white !important;
        border: none !important;
        padding: 0.75rem 2rem !important;
        border-radius: 10px !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
        box-shadow: 0 4px 6px -1px rgba(37, 99, 235, 0.2) !important;
        transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1) !important;
        width: 100%;
        margin-top: 0.5rem;
    }
    div.stButton > button:hover {
        background: linear-gradient(135deg, #2563eb 0%, #3b82f6 100%) !important;
        box-shadow: 0 12px 20px -3px rgba(37, 99, 235, 0.35) !important;
        transform: translateY(-2px) !important;
    }
    div.stButton > button:active {
        transform: translateY(1px) !important;
    }
</style>
""", unsafe_allow_html=True)


# Pre-baked Case Study Database (Offline Fallback)
PRE_BAKED_SCENARIOS = {
    "Case 1: The Plagiarism Plight (Teacher Prep Focus)": {
        "title": "Case 1: The Plagiarism Plight",
        "audience": "Preservice Teacher",
        "focus": "InTASC #9 (Professional Learning & Ethical Practice), ISTE #4.7 (Digital Citizen Advocate)",
        "scenario": (
            "A student in your high school chemistry class submits a highly sophisticated lab report. "
            "The vocabulary, structure, and depth are vastly superior to their previous work. When queried, "
            "the student insists they wrote it themselves but admits to using an AI writing assistant "
            "for 'rephrasing and polish.' The school district currently has no explicit policy "
            "governing Generative AI in coursework, and the grading rubric only mentions 'originality.' "
            "How do you handle the grading, and how do you turn this into a learning moment without "
            "creating an adversarial parent-student dynamic?"
        ),
        "difficulty": "Moderate",
        "questions": [
            {
                "question": "What is your immediate pedagogical next step?",
                "choices": [
                    "A) Assign a zero for plagiarism based on standard school academic honesty definitions.",
                    "B) Sit down with the student, run through the report, and ask them to explain the complex concepts in their own words to verify their actual understanding.",
                    "C) Accept the paper as-is, since the district's handbook does not explicitly ban AI writing tools.",
                    "D) Call the parents immediately and schedule a disciplinary meeting."
                ],
                "feedbacks": {
                    "A": "Incorrect. Awarding a zero in the absence of clear guidelines and proof of bad intent can alienate the student and invite severe pushback from parents.",
                    "B": "Correct! This aligns with InTASC #6 (Assessment) and #9. It prioritizes student learning and agency over punitive measures, verifying their comprehension while establishing trust.",
                    "C": "Incorrect. Ignoring the clear disparity in their work fails to address the underlying issue of academic integrity and misses a crucial teachable moment regarding digital citizenship.",
                    "D": "Incorrect. Escallating to an official disciplinary meeting prematurely without a discussion with the student first can create defensive and adversarial dynamics."
                }
            },
            {
                "question": "What is your proactive, systems-level step for future assignments?",
                "choices": [
                    "A) Ban all computers and digital devices during writing phases, forcing paper-and-pencil drafting.",
                    "B) Create a co-designed 'AI Usage Scale' for all rubrics, clarifying to students exactly what level of AI assistance (none, editing, brainstorming, co-creation) is allowed for each assignment.",
                    "C) Demand the district technology department purchase a school-wide AI detector subscription.",
                    "D) Tell students that AI is strictly banned but do not modify your rubrics."
                ],
                "feedbacks": {
                    "A": "Incorrect. Banning technology fails to align with ISTE Standards which mandate the purposeful infusion of digital tools to enrich professional and classroom practice.",
                    "B": "Correct! This aligns with ISTE #4.4 (Learning Designer) and ISTE #4.7 (Digital Citizen Advocate). Creating an AI usage framework establishes clear, transparent expectations and teaches students responsible, ethical technology use.",
                    "C" : "Incorrect. AI detectors are notoriously unreliable and frequently produce false positives, particularly for English Language Learners, creating unfairness issues.",
                    "D": "Incorrect. Vague bans with no rubric updates fail to provide transparent assessment criteria, violating InTASC #6."
                }
            }
        ]
    },
    "Case 2: The Silent Board Policy (Leadership Focus)": {
        "title": "Case 2: The Silent Board Policy",
        "audience": "Future School Leader",
        
        "focus": "KSDE Building Leadership Std 2 (Ethics & Professional Norms), KSDE Std 1 (Mission, Vision, & Improvement)",
        "scenario": (
            "As a newly appointed middle school principal, you discover teachers are highly frustrated "
            "with severe student distractions from smartphones. Your teachers collaboratively propose "
            "a strict classroom smartphone-lockbox policy. However, several school board members express "
            "grave concerns: they claim parents will feel disconnected and panic during an emergency. "
            "The superintendent advises you to tread carefully. How do you construct a policy that protects "
            "the academic learning environment while ensuring transparency, family partnerships, and board alignment?"
        ),
        "difficulty": "High",
        "questions": [
            {
                "question": "How do you build consensus with stakeholders before presenting the policy?",
                "choices": [
                    "A) Implement the lockbox policy immediately under your administrative authority and deal with complaints later.",
                    "B) Host a collaborative feedback loop—surveying parents, presenting research on cognitive load and cell phones, and establishing a clear parent emergency-contact channel to the main office.",
                    "C) Side with the school board and tell teachers to just handle cell phone distractions individually.",
                    "D) Postpone any action indefinitely to avoid political conflict."
                ],
                "feedbacks": {
                    "A": "Incorrect. Unilateral policy changes without parent and board engagement frequently backfire, undermining collaborative vision and improvement (KSDE Building Leadership Std 1, Functions 1.1 & 1.2).",
                    "B": "Correct! This directly aligns with KSDE Building Leadership Std 1 (Functions 1.1 & 1.2 — collaboratively formulating/communicating vision and leading data-informed improvement) while addressing family partnerships and student well-being.",
                    "C": "Incorrect. Leaving teachers without systemic support damages morale and classroom environments, failing to support staff capacity and school culture (KSDE Building Leadership Std 3 & Std 4).",
                    "D": "Incorrect. Indecision or avoiding necessary action conflicts with KSDE Building Leadership Std 2 (Ethics & Professional Norms — advocating for ethical decisions and student well-being)."
                }
            }
        ]
    },
    "Case 3: The Digital Literacy Gap (Collaborative Focus)": {
        "title": "Case 3: The Digital Literacy Gap",
        "audience": "Collaborative (Leader & Teacher)",
        "focus": "KSDE Building Leadership Std 3 (Student Access, Student Success, School Culture and Climate), KSDE Std 4 (Learning and Instruction), InTASC #2 (Learning Differences)",
        "scenario": (
            "Your district launches a major 1:1 laptop initiative. However, three weeks in, "
            "a teacher notes that English Language Learners (ELL) and students with special needs "
            "cannot utilize their laptops effectively at home. Their families lack high-speed "
            "internet, and the district-issued devices have software blocks that prevent parents "
            "from downloading translation tools or accessibility extensions. The administration's "
            "response is that all software must be standardized for security. How do you resolve this "
            "digital literacy gap?"
        ),
        "difficulty": "Extreme",
        "questions": [
            {
                "question": "What is the joint leadership-pedagogy solution?",
                "choices": [
                    "A) Tell the affected students to do alternative, paper-based assignments at home.",
                    "B) The teacher and principal collaboratively advocate to the IT director to whitelist and pre-install standardized accessibility extensions (e.g., text-to-speech, translation tools) and negotiate district-funded Wi-Fi hotspots for families in need.",
                    "C) Tell parents they must buy their own internet and devices if they want accessibility tools.",
                    "D) Do nothing and let students' grades suffer if they cannot complete online work."
                ],
                "feedbacks": {
                    "A": "Incorrect. Banning technology fails to align with ISTE Standards which mandate the purposeful infusion of digital tools to enrich professional and classroom practice.",
                    "B": "Correct! This aligns with ISTE #4.4 (Learning Designer) and ISTE #4.7 (Digital Citizen Advocate). Creating an AI usage framework establishes clear, transparent expectations and teaches students responsible, ethical technology use.",
                    "C" : "Incorrect. AI detectors are notoriously unreliable and frequently produce false positives, particularly for English Language Learners, creating unfairness issues.",
                    "D": "Incorrect. Vague bans with no rubric updates fail to provide transparent assessment criteria, violating InTASC #6."
                }
            }

        ]
    }
}
# Core Application Layout
st.sidebar.markdown("""
<div style="
    background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
    padding: 1.25rem;
    border-radius: 12px;
    color: white;
    margin-bottom: 1rem;
    border: 1px solid #334155;
    border-left: 5px solid #d97706;
">
    <h3 style="color: white; margin: 0; font-size: 1.15rem; font-weight: 700;">⚙️ System Configuration</h3>
    <p style="color: #94a3b8; margin: 0.25rem 0 0 0; font-size: 0.82rem; line-height: 1.4;">
        Manage your secure API integrations and framework parameters. If left blank, the platform operates in <b>Offline Practice Mode</b> using preloaded standards.
    </p>
</div>
""", unsafe_allow_html=True)

# Try to load API key from Streamlit Secrets first
api_key_default = ""
try:
    if "GEMINI_API_KEY" in st.secrets:
        api_key_default = st.secrets["GEMINI_API_KEY"]
except Exception:
    pass

api_key = st.sidebar.text_input("Google Gemini API Key", value=api_key_default, type="password")

st.sidebar.markdown("---")
st.sidebar.markdown("""
<div style="
    background: #1e293b;
    border: 1px solid #334155;
    border-radius: 12px;
    padding: 1.25rem;
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.2);
    margin-bottom: 1.5rem;
">
    <div style="display: flex; align-items: center; margin-bottom: 0.5rem;">
        <span style="font-size: 1.5rem; margin-right: 0.5rem;">🎓</span>
        <h4 style="margin: 0; color: #f8fafc; font-size: 1.05rem; font-weight: 700;">Facilitator Credentials</h4>
    </div>
    <hr style="margin: 0.5rem 0; border: 0; border-top: 1px solid #334155;" />
    <div style="font-size: 0.85rem; color: #cbd5e1; line-height: 1.6;">
        <div style="margin-bottom: 0.4rem; display: flex; align-items: center;">
            <span style="color: #3b82f6; margin-right: 0.5rem; font-size: 0.95rem;">★</span> Google Certified Champion Trainer
        </div>
        <div style="margin-bottom: 0.4rem; display: flex; align-items: center;">
            <span style="color: #10b981; margin-right: 0.5rem; font-size: 0.95rem;">★</span> ISTE Certified Ed Tech Leader
        </div>
        <div style="display: flex; align-items: center;">
            <span style="color: #f59e0b; margin-right: 0.5rem; font-size: 0.95rem;">★</span> JTATE Editorial Board Member
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# App Title and Description - Premium Hero Header
st.markdown("""
<div style="
    background: linear-gradient(135deg, #1e3a8a 0%, #1e40af 50%, #2563eb 100%);
    padding: 2.5rem;
    border-radius: 16px;
    box-shadow: 0 10px 25px -5px rgba(30, 58, 138, 0.25);
    margin-bottom: 2.5rem;
    color: white;
    position: relative;
    overflow: hidden;
    border: 1px solid rgba(255, 255, 255, 0.1);
">
        <div style="position: absolute; right: -30px; top: -30px; opacity: 0.08; font-size: 14rem; pointer-events: none;">🏫</div>
    <h1 style="color: white; margin: 0; font-size: 2.6rem; font-weight: 800; letter-spacing: -0.5px; line-height: 1.2;">
        🏫 EduPractice Lab: AI Scenarios for Educators & School Leaders
    </h1>
    <p style="color: #e0f2fe; margin-top: 0.75rem; font-size: 1.18rem; font-weight: 400; max-width: 92%; line-height: 1.55;">
        A realistic AI practice and professional development space where current and future educators and school leaders 
        can roleplay tough conversations and solve real-world school challenges—aligned with <b>ISTE</b>, <b>InTASC</b>, 
        <b>TPACK</b>, <b>CAEP</b>, and <b>PreK–12 Leadership Standards</b>. Use it anytime, anywhere—individually, in pairs, or in small groups.
    </p>
</div>
""", unsafe_allow_html=True)


# Helper Functions for Live Gemini API Integration
def query_gemini(api_key_val, prompt_val, system_instruction_val=None, json_mode_val=False):
    # API key validation helper
    key = api_key_val.strip()
    # Support both old AIza keys and new secure AQ. keys
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3.6-flash:generateContent?key={key}"
    headers = {"Content-Type": "application/json"}
    
    contents = {
        "contents": [
            {
                "parts": [
                    {"text": prompt_val}
                ]
            }
        ]
    }
    
    if system_instruction_val:
        contents["systemInstruction"] = {
            "parts": [
                {"text": system_instruction_val}
            ]
        }
        
    if json_mode_val:
        contents["generationConfig"] = {
            "responseMimeType": "application/json",
            "temperature": 0.2
        }
    else:
        contents["generationConfig"] = {
            "temperature": 0.7
        }
        
    try:
        response = requests.post(url, headers=headers, json=contents, timeout=90)
        if response.status_code == 200:
            res_json = response.json()
            text = res_json['candidates'][0]['content']['parts'][0]['text']
            return text
        else:
            st.error(f"Gemini API returned error code {response.status_code}: {response.text}")
            return None
    except Exception as e:
        st.error(f"Failed to connect to Gemini API: {str(e)}")
        return None

def parse_json_safely(text):
    if not text:
        return None
    try:
        cleaned = text.strip()
        if cleaned.startswith("```json"):
            cleaned = cleaned[7:]
        if cleaned.endswith("```"):
            cleaned = cleaned[:-3]
        return json.loads(cleaned.strip())
    except Exception as e:
        st.error(f"Failed to parse JSON response: {str(e)}")
        return None

# Set up tabs
tab_sim, tab_desk, tab_crowd, tab_standards = st.tabs([
    "🎯 Tab 1: What-If Scenario Simulator",
    "🚨 Tab 2: Just-in-Time Crisis Desk",
    "📥 Tab 3: Crowd-Sourced Scenario Bank",
    "📚 Tab 4: Standards Reference Desk"
])

# ==========================================
# TAB 1: WHAT-IF SCENARIO SIMULATOR
# ==========================================
# Initialize session state keys
if "crowdsourced_scenarios" not in st.session_state:
    st.session_state.crowdsourced_scenarios = {}
if "desk_chat_history" not in st.session_state:
    st.session_state.desk_chat_history = []
if "offline_case_selection" not in st.session_state:
    st.session_state.offline_case_selection = list(PRE_BAKED_SCENARIOS.keys())[0]
if "live_case" not in st.session_state:
    st.session_state.live_case = None
if "chat_messages" not in st.session_state:
    st.session_state.chat_messages = []
if "antagonist_name" not in st.session_state:
    st.session_state.antagonist_name = ""

with tab_sim:
    st.markdown("""
    <div class="card">
        <div class="card-title">🎯 Scenario Simulator: Practicing for the Unknown</div>
        <p style="color: #475569; font-size: 1.02rem; line-height: 1.6; margin: 0;">
            Welcome to the roleplay simulator. Here you can generate <b>dynamic, standards-aligned school scenarios on-demand</b>. 
            Select your professional parameters on the left to engineer clinical scenarios, and engage in interactive de-escalation practice with AI-driven stakeholders under customizable intensity levels.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("### Simulation Options")
        if api_key:
            sim_mode = st.radio("Choose Sandbox Mode:", ["🚀 Dynamic Roleplay Engine", "🎮 Practice Case Playroom"])
        else:
            sim_mode = "🎮 Practice Case Playroom"

        role = st.selectbox(
            "Select Your Focus Role",
            ["Preservice Teacher", "Classroom Teacher", "School Principal", "District Administrator"],
        )

        standards_mode = st.radio(
            "Standards Alignment Mode",
            ["✨ Auto-Select Relevant Standards", "🎯 Self-Select Standards"],
            horizontal=True,
            help="Auto-Select lets the AI choose the best standards for your role and scenario, or switch to Self-Select to pick specific ones.",
        )

        available_topics = [
            "Ethics & Professional Norms (KSDE Building Leadership Std 2 / InTASC #9)",
            "Student Access, Culture & Climate (KSDE Building Leadership Std 3 / InTASC #2)",
            "Learning, Instruction & Technology (KSDE Building Leadership Std 4 / ISTE Leaders & Coaches / TPACK)",
            "Mission, Vision & Continuous Improvement (KSDE Building Leadership Std 1 / CAEP R5)",
            "Program Quality & Continuous Improvement (CAEP R5 / RA5)",
        ]

        if standards_mode == "🎯 Self-Select Standards":
            selected_topics = st.multiselect(
                "Select One or More Standards Focus Areas",
                available_topics,
                default=[available_topics[0]],
            )
            topic = (
                ", ".join(selected_topics)
                if selected_topics
                else f"Auto-selected most relevant standards for a {role}"
            )
        else:
            topic = (
                f"Auto-select and align with the most relevant standards for a {role} "
                f"from: KSDE Building Leadership Standards, InTASC, ISTE, TPACK, and CAEP"
            )


        difficulty = st.select_slider("Select Simulation Difficulty", options=["Beginner", "Moderate", "High", "Extreme"])

        
        # Selectable interaction intensity/temperament
        intensity_level = "Firm & Challenging"
        if sim_mode == "🚀 Dynamic Roleplay Engine":
            intensity_level = st.selectbox(
                "Roleplay Temperament & Intensity", 
                ["Collaborative & Professional", "Firm & Challenging", "High Heat & Emotional"],
                index=1,
                key="intensity_level",
                help="Adjusts how confrontational and stressed the stakeholder is in their verbal responses."
            )
        else:
            intensity_level = "Firm & Challenging"
        
        generate_btn = st.button("🚀 Generate Case Scenario")
        
        if generate_btn:

            if not api_key:
                # Offline Practice Mode Fallback
                best_match = None
                if "Preservice" in role:
                    if "Digital Literacy" in topic or "Student Access" in topic:
                        best_match = "Case 3: The Digital Literacy Gap (Collaborative Focus)"
                    else:
                        best_match = "Case 1: The Plagiarism Plight (Teacher Prep Focus)"
                else:
                    if "Digital Literacy" in topic or "Student Access" in topic:
                        best_match = "Case 3: The Digital Literacy Gap (Collaborative Focus)"
                    else:
                        best_match = "Case 2: The Silent Board Policy (Leadership Focus)"
                
                if best_match:
                    st.session_state.offline_case_selection = best_match
                    st.toast(f"🎯 Matched with: {best_match} based on your selections!")
            else:
                # Live AI Mode Case Generation

                with st.spinner("🔮 Engineering custom scenario on demand..."):
                    system_instruction_sim = (
                        "You are an expert professor of educational leadership and teacher preparation.\n"
                        "Generate a highly realistic, challenging school crisis scenario matching the user's choices.\n"
                        "You must respond ONLY with a valid JSON object with these exact keys:\n"
                        "{\n"
                        "  \"title\": \"A short, punchy title for the crisis\",\n"
                        "  \"audience\": \"The target role matching the user's choice\",\n"
                        "  \"focus\": \"Specific standards component aligned\",\n"
                        "  \"scenario\": \"The full scenario text describing the active crisis (2-4 paragraphs). It must be emotionally charged, highly realistic, and open-ended.\",\n"
                        "  \"antagonist_name\": \"The name and role of the key person challenging the educator (e.g., 'Mrs. Gable (Angry Parent)', 'Mr. Vance (Union Rep)')\"\n"
                        "}"
                    )
                    prompt_sim = f"Role: {role}\nFocus: {topic}\nDifficulty: {difficulty}\n"
                    
                    text_sim_out = query_gemini(api_key, prompt_sim, system_instruction_sim, json_mode_val=True)
                    data_sim_parsed = parse_json_safely(text_sim_out)
                    
                    if data_sim_parsed:
                        st.session_state.live_case = data_sim_parsed
                        st.session_state.chat_messages = []
                        st.session_state.antagonist_name = data_sim_parsed.get("antagonist_name", "Angry Stakeholder")
                        st.toast("🎯 Live AI Case Engineered Successfully!")
                    else:
                        st.error("Failed to generate a custom scenario. Please try again.")

    with col2:
        if sim_mode == "🎮 Practice Case Playroom":
            if not api_key:
                st.warning("⚠️ Operating in **Offline Practice Mode** using verified pre-loaded scenarios. (Enter a Gemini API Key in the sidebar to activate the dynamic, interactive AI generator).")
            else:
                st.success("🤖 Google Gemini Online Mode Connected. Practice Playroom Active.")
                
            # Combine preloaded and crowdsourced scenarios
            available_scenarios = PRE_BAKED_SCENARIOS.copy()
            if st.session_state.crowdsourced_scenarios:
                available_scenarios.update(st.session_state.crowdsourced_scenarios)
                
            selected_case_name = st.selectbox(
                "Choose an active scenario (Pre-Loaded or Crowdsourced):", 
                list(available_scenarios.keys()),
                key="offline_case_selection"
            )
            case_data = available_scenarios[selected_case_name]
            
            st.markdown(f"#### 📖 {case_data.get('title', selected_case_name)}")
            st.markdown(f"**Target Audience:** `{case_data.get('audience', 'N/A')}` | **Focus:** `{case_data.get('focus', 'N/A')}` | **Difficulty:** `{case_data.get('difficulty', 'Moderate')}`")
            st.write(case_data.get('scenario', ''))
            
            st.markdown("---")
            st.markdown("### 📝 Sandbox Decision Checkpoints")
            
            # Interactive walkthrough of pre-baked questions
            for i, q in enumerate(case_data.get('questions', [])):
                st.markdown(f"**Question {i+1}: {q['question']}**")
                choice = st.radio(
                    f"Select your decision for Question {i+1}:", 
                    q['choices'], 
                    index=None, # Fix immediate feedback: start with nothing selected!
                    key=f"q_{i}_{selected_case_name}"
                )
                
                # Check option only if selected
                if choice is not None:
                    selected_letter = choice[0] # A, B, C, or D
                    feedback = q['feedbacks'].get(selected_letter, "")
                    
                    if "Correct!" in feedback:
                        st.success(feedback)
                    elif feedback:
                        st.error(feedback)
        else:
            # Dynamic Roleplay Engine Output
            if st.session_state.live_case:
                case_data = st.session_state.live_case
                st.success("🤖 Google Gemini Online Mode Connected. Live Simulation Active.")
                st.markdown(f"#### 📖 {case_data.get('title', 'Live Scenario')}")
                st.markdown(f"**Target Audience:** `{case_data.get('audience', role)}` | **Focus:** `{case_data.get('focus', topic)}` | **Difficulty:** `{difficulty}`")
                st.write(case_data.get("scenario", ""))
                
                st.markdown("---")
                st.markdown(f"### 💬 Roleplay Chat with {st.session_state.antagonist_name}")
                st.write("Type your response to the stakeholder below to practice your active de-escalation and leadership skills.")
                
                # Render Chat messages
                for msg in st.session_state.chat_messages:
                    with st.chat_message(msg["role"]):
                        st.write(msg["content"])
                        
                chat_input_val = st.chat_input(f"Speak to {st.session_state.antagonist_name}...")
                if chat_input_val:
                    # Append user message
                    st.session_state.chat_messages.append({"role": "user", "content": chat_input_val})
                    st.rerun()
                    
                # If last message is from user, generate AI response
                if st.session_state.chat_messages and st.session_state.chat_messages[-1]["role"] == "user":
                    user_history = ""
                    for m in st.session_state.chat_messages:
                        user_history += f"{m['role']}: {m['content']}\n"
                        
                    # Determine prompt instructions based on the selected intensity level
                    selected_intensity = st.session_state.get("intensity_level", "Firm & Challenging")
                    if selected_intensity == "Collaborative & Professional":
                        temperament_inst = (
                            "Your tone should be collaborative, constructive, and professional. "
                            "You are reasonable and willing to listen, though you still want to ensure "
                            "the core issue is resolved fairly."
                        )
                    elif selected_intensity == "Firm & Challenging":
                        temperament_inst = (
                            "Your tone should be firm, skeptical, and challenging. You push back on weak arguments, "
                            "insist on policy or student rights, and represent a realistic level of stress and "
                            "frustration, while remaining professional."
                        )
                    else:  # High Heat & Emotional
                        temperament_inst = (
                            "Your tone should be highly emotional, passionate, and upset. You are deeply stressed, "
                            "defensive, or angry. You represent a high-stakes, adversarial, 'high heat' situation "
                            "where you feel let down or targeted, forcing the educator to use extreme de-escalation skills."
                        )

                    prompt_reply = (
                        f"Scenario: {case_data.get('scenario', '')}\n\n"
                        f"Chat History:\n{user_history}\n"
                        "Generate your next response in the conversation. Keep it highly realistic and "
                        "deeply customized to the educator's actions."
                    )
                    system_instruction_reply = (
                        f"You are roleplaying as {st.session_state.antagonist_name}. Do not break character. "
                        "Respond to the user's statements in character, challenging them in a school-based scenario.\n"
                        f"Temperament guidelines: {temperament_inst}\n"
                        "CRITICAL FORMATTING RULE: Do not include any physical descriptions, body language, "
                        "scene-setting, or stage directions (no text inside asterisks like *leans in* or *narrowing eyes*, "
                        "no third-person action verbs). Write ONLY direct, spoken dialogue that a person would actually say "
                        "in a face-to-face meeting or office conversation."
                    )
                    
                    with st.spinner(f"💬 {st.session_state.antagonist_name} is typing..."):
                        reply = query_gemini(api_key, prompt_reply, system_instruction_reply)
                        if reply:
                            st.session_state.chat_messages.append({"role": "assistant", "content": reply})
                            st.rerun()
            else:
                st.info("👈 Choose your Options on the left, then click **🚀 Generate Case Scenario** to engineer a dynamic, live-roleplay AI crisis scenario!")

# ==========================================
# TAB 2: JUST-IN-TIME CRISIS DESK
# ==========================================
# Initialize session state keys for crisis desk
if "last_crisis_text" not in st.session_state:
    st.session_state.last_crisis_text = ""
if "last_crisis_output" not in st.session_state:
    st.session_state.last_crisis_output = None
with tab_desk:
    st.markdown("""
    <div class="card">
        <div class="card-title">🚨 Just-in-Time Crisis Desk: Real-World Action Plans</div>
        <p style="color: #475569; font-size: 1.02rem; line-height: 1.6; margin: 0;">
            Facing a live school-based crisis, parent grievance, or policy dilemma? 
            Describe your situation below and select your target standards. Our professional, dual-engine policy auditor 
            will instantly output a <b>structured immediate action plan, communication drafts, and legal policy audits</b> customized to your situation.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    crisis_text = st.text_area(
        "Describe the active problem you are facing (e.g. parent complaints about AI policy, school security issues, grading fairness disputes, special education resource alignment):",
        placeholder="A parent is threatening to sue because we flagged their student's paper as AI-generated, but our district handbook doesn't explicitly mention GenAI. What do I do?",
        height=150,
        key="crisis_text_input"
    )
    
    col_desk_1, col_desk_2 = st.columns([1, 1])
    with col_desk_1:
        standards_selected = st.multiselect(
            "Select standards to audit against:",
            [


                "KSDE Building Leadership Std 1: Mission, Vision, and Improvement",
                "KSDE Building Leadership Std 2: Ethics and Professional Norms",
                "KSDE Building Leadership Std 3: Student Access, Student Success, School Culture and Climate",
                "KSDE Building Leadership Std 4: Learning and Instruction",
                "KSDE Building Leadership Std 5: Community and External Leadership",
                "KSDE Building Leadership Std 6: Operations and Management",
                "KSDE Building Leadership Std 7: Building Professional Capacity",
                "InTASC Model Core Teaching Standards (#1 to #10)",
                "ISTE Standards for Students",
                "ISTE Standards for Educators",
                "ISTE Standards for Education Leaders",
                "ISTE Standards for Coaches",
                "TPACK Framework (TK, TCK, CK, PCK, PK, TPK, TPACK)",
                "CAEP 2022 Initial-Level Standards (R1 to R5)",
                "CAEP 2022 Advanced-Level Standards (RA1 to RA5)",
            ],
            default=[
                "KSDE Building Leadership Std 2: Ethics and Professional Norms",
                "ISTE Standards for Educators",
            ],
        )

    with col_desk_2:
        output_format = st.selectbox(
            "Preferred Decision Output Style",
            [
                "Superintendent Briefing & Rapid Action Plan",
                "Teacher-Parent Mediation Script & Communication Templates",
                "School Board Policy Exception Memo",
            ],
        )

    solve_btn = st.button("🛠️ Resolve Crisis & Generate Solutions")

    if solve_btn:
        crisis_text = locals().get("crisis_text", st.session_state.get("last_crisis_text", "")).strip()
        if not crisis_text:
            st.warning("Please enter some details about your active crisis before running the resolution engine.")
        else:
            st.session_state.last_crisis_text = crisis_text
            if not api_key:
                # Offline Practice Mode Fallback
                st.session_state.last_crisis_output = "offline"
            else:
                # Dynamic Online Analysis
                with st.spinner("🔮 Dual-Engine AI is analyzing active crisis and auditing professional standards..."):
                    system_instruction_desk = (
                        "You are a highly qualified school superintendent and expert educational policy consultant.\n"
                        "Your job is to analyze the user's school-based crisis and produce a structured, professional resolution plan.\n"
                        "Audit the crisis against the selected educational standards (e.g., KSDE Building Leadership Standards, InTASC, ISTE).\n"
                        "You must respond ONLY with a valid JSON object with these exact keys:\n"
                        "{\n"
                        "  \"immediate_steps_1_24_h\": \"Markdown text detailing immediate, professional, tactical steps to de-escalate and find facts in the first 24 hours.\",\n"
                        "  \"immediate_steps_2_5_d\": \"Markdown text detailing logical, supportive local resolution steps for the next 2-5 days.\",\n"
                        "  \"communication_templates\": \"Markdown text containing drafted professional emails, meeting agendas, scripts, or board memos matching the user's selected output style, customized specifically to the details of their crisis.\"\n"
                        "}"
                    )

                    prompt_desk = f"""
                    Analyze this real-world school crisis:
                    "{crisis_text}"
                    
                    Selected Standards for Alignment: {", ".join(standards_selected)}
                    Requested Style of Outputs: {output_format}
                    
                    Provide specific, robust, and highly practical solutions tailored to this exact scenario.
                    """
                    text_desk_out = query_gemini(api_key, prompt_desk, system_instruction_desk, json_mode_val=True)
                    data_desk_parsed = parse_json_safely(text_desk_out)
                    
                    if data_desk_parsed:
                        st.session_state.last_crisis_output = data_desk_parsed
                        st.session_state.desk_chat_history = [
                            {"role": "assistant", "content": "Hello! I am your AI Policy Co-Pilot. I have generated your rapid action plan, parent/staff communication templates, and standards audit above. How can I help you customize, adapt, or expand on this response? You can ask me to write alternative emails, roleplay as the parent, or analyze a 'what if' progression of this crisis."}
                        ]
                    else:
                        st.error("Failed to analyze the crisis. Please try again.")

    # Render Output Sections
    if st.session_state.last_crisis_output is not None:
        st.markdown("---")
        st.markdown("### 💡 School Decision Support Output")
        
        tab_steps, tab_comm, tab_audit = st.tabs(["📋 Immediate Action Steps", "📧 Communication Templates", "⚖️ Standards & Policy Audit"])
        
        if st.session_state.last_crisis_output == "offline":
            # STATIC PRE-BAKED CHESTNUT PLAGIARISM OUTPUT
            with tab_steps:
                st.markdown("#### 🛑 Next 1 to 24 Hours: De-escalation & Fact Finding")
                st.write("1. **Pause punitive actions:** Delay inputting any official grade penalties until you conduct an objective, diagnostic review.")
                st.write("2. **Conduct a cognitive conference:** Schedule a brief meeting with the student. Rather than accusing them, ask them to talk through the logical structure and vocabulary of the submitted essay to assess actual learning mastery.")
                st.write("3. **Notify Leadership:** Brief the assistant principal or principal on the parental objection to ensure administrative alignment and prevent administrative blindsiding.")
                
                st.markdown("#### 📅 Next 2 to 5 Days: Local Resolution")
                st.write("1. **Schedule a supportive parent-teacher conference:** Reframe the conversation away from 'cheating' and toward 'academic progress and demonstration of learning standards.'")
                st.write("2. **Offer a low-stakes reassessment option:** Let the student demonstrate subject-matter knowledge through an alternative, supervised format (e.g., in-class essay prompt or oral presentation).")
                
            with tab_comm:
                st.markdown("#### Draft Email to Parent (Reframing Conflict to Collaboration)")
                st.code(
                    "Subject: Collaborative Academic Support for [Student Name] - Chemistry Class\n\n"
                    "Dear [Parent Name],\n\n"
                    "Thank you for reaching out regarding the feedback on [Student Name]'s chemistry report. "
                    "Our goal is always to ensure that every student fully understands the scientific concepts "
                    "we cover, preparing them to succeed in college and future careers. \n\n"
                    "Because our digital landscape is evolving rapidly, we see this as an exciting opportunity to partner "
                    "with you. I would love to invite you and [Student Name] to a brief, supportive chat. "
                    "Instead of focusing on digital detection tools, I want to invite [Student Name] to share "
                    "their chemistry insights and walk through the lab report's experiments with me in person. "
                    "This will let us celebrate what they have mastered and confirm exactly where we can "
                                        "support their ongoing learning.\n\n"
                    "Please let me know if Monday after school or Tuesday morning works for a quick, 15-minute meeting.\n\n"
                    "Warm regards,\n"
                    "[Educator Name]\n"
                    "[School Name]",
                    language="markdown"
                )
                
            with tab_audit:
                st.markdown("#### ⚖️ Grounded Standards Analysis")
                st.info(
                    "**KSDE Building Leadership Standard 2 (Ethics and Professional Norms):**\n"
                    "Requires school leaders and staff to reflect on and cultivate professional dispositions (transparency, trust, fairness, collaboration). "
                    "Conducting a collaborative dialogue instead of issuing immediate disciplinary sanctions directly upholds district integrity and fosters trust.\n\n"
                    "**KSDE Building Leadership Standard 1 & Standard 4 (Mission, Vision, and Improvement / Learning and Instruction):**\n"
                    "Highlights the need to evaluate and represent district needs. A silent board policy on GenAI must not be filled by random punitive reactions. "
                    "A systemic exception or local guideline must be drafted collaboratively, advocating for board-level updates."
                )
        else:
            # LIVE AI DYNAMIC OUTPUT
            out = st.session_state.last_crisis_output
            with tab_steps:
                st.markdown("#### 🛑 Next 1 to 24 Hours: De-escalation & Fact Finding")
                st.write(out.get("immediate_steps_1_24_h", "No immediate steps found."))
                
                st.markdown("#### 📅 Next 2 to 5 Days: Local Resolution")

                st.write(out.get("immediate_steps_2_5_d", "No long-term steps found."))
                
            with tab_comm:
                st.write(out.get("communication_templates", "No templates found."))
                
            with tab_audit:
                st.markdown("#### ⚖️ Grounded Standards & Policy Analysis")
                st.info(out.get("standards_audit", "No standards audit found."))
                
        # Co-Pilot Chat integration (Active only when live online mode is connected)
        if st.session_state.last_crisis_output != "offline" and api_key:
            st.markdown("---")
            st.markdown("### 💬 Tab 2 Co-Pilot Chat")
            st.write("Need to adjust the action plan, rewrite an email, or prepare for follow-up hurdles? Ask your AI Co-Pilot below:")
            
            # Render Co-Pilot Chat history
            for msg in st.session_state.desk_chat_history:
                with st.chat_message(msg["role"]):
                    st.write(msg["content"])
                    
            desk_chat_input = st.chat_input("Ask a follow-up or request modifications (e.g. 'Translate the email into Spanish' or 'What if the parent refuses to meet?')...", key="desk_chat_input_key")
            
            if desk_chat_input:
                st.session_state.desk_chat_history.append({"role": "user", "content": desk_chat_input})
                st.rerun()
                
            # Generate AI follow-up response if the last message is from the user
            if st.session_state.desk_chat_history and st.session_state.desk_chat_history[-1]["role"] == "user":
                # Prepare history context
                chat_context = f"Original Crisis Context:\n\"{st.session_state.last_crisis_text}\"\n\nGenerated Solution Context:\n{json.dumps(st.session_state.last_crisis_output, indent=2)}\n\n"
                chat_history_str = ""
                for m in st.session_state.desk_chat_history:
                    chat_history_str += f"{m['role']}: {m['content']}\n"
                    
                prompt_followup = (
                    f"{chat_context}"
                    f"Conversational History:\n{chat_history_str}\n"
                    "Provide a helpful, professional follow-up response as an expert educational consultant. "
                    "If the user asks to modify communication templates, write new templates in full. Maintain standard-alignment and policy awareness."
                )
                system_instruction_followup = (
                    "You are a helpful, professional, and expert school superintendent and policy consultant. "
                    "Answer the user's follow-up questions regarding their active school crisis, and help them refine, modify, "
                    "or expand on their action plans or communication materials. Ground all suggestions in school leadership and teacher standards."
                )
                
                with st.spinner("💬 Co-Pilot is generating response..."):
                    reply_followup = query_gemini(api_key, prompt_followup, system_instruction_followup)
                    if reply_followup:
                        st.session_state.desk_chat_history.append({"role": "assistant", "content": reply_followup})
                        st.rerun()

# ==========================================
# ==========================================
# TAB 4: STANDARDS REFERENCE DESK
# ==========================================
with tab_standards:
    st.markdown("""
    <div class="card">
        <div class="card-title">📚 Standards Reference Library</div>
        <p style="color: #475569; font-size: 1.02rem; line-height: 1.6; margin: 0;">
            Browse the comprehensive libraries of national accrediting and practitioner standards. 
            This reference contains full text and searchable components of <b>KSDE Building Leadership, InTASC, ISTE, TPACK, and CAEP</b> to ground your daily classroom decisions and school leadership strategies in formal benchmarks.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st_cat = st.selectbox(
        "Select Framework to Browse:",
        [
            "KSDE Building Leadership Standards (PreK–12)",
            "InTASC Model Core Teaching Standards",
            "ISTE Suite (Students, Educators, Leaders, Coaches)",
            "TPACK Framework",
            "CAEP Standards (2022 Initial & Advanced)"
        ]
    )

    if st_cat == "KSDE Building Leadership Standards (PreK–12)":
        st.markdown("### 🏆 KSDE Building Leadership Standards (PreK–12)")
        st.write("*Kansas State Department of Education Building Leadership Program Standards*")
        ksde_std_data = {
            "Standard 1: Mission, Vision, and Improvement": (
                "Collaboratively lead, design, and implement a school mission, vision, and continuous "
                "improvement process informed by data, technology, student success, and community priorities."
            ),
            "Standard 2: Ethics and Professional Norms": (
                "Model and cultivate professional norms (integrity, competency, fairness, transparency, trust, "
                "democracy, digital citizenship, and the belief that each child can learn) and evaluate, "
                "communicate, and advocate for ethical and legal decisions."
            ),
            "Standard 3: Student Access, Student Success, School Culture and Climate": (
                "Develop and maintain a safe, supportive, culturally responsive school culture and climate "
                "that promotes student well-being, engagement, and fair access to learning opportunities and supports."
            ),
            "Standard 4: Learning and Instruction": (
                "Evaluate, develop, and implement coherent systems of curriculum, instruction, data systems, "
                "supports, and assessment that promote high expectations and student learning."
                        ),
            "Standard 5: Community and External Leadership": (
                "Collaboratively engage with families, community members, partners, and external constituencies "
                "around shared goals, two-way communication, and community resources."
            ),
            "Standard 6: Operations and Management": (
                "Manage school operations, resources, technology, governance systems, and legal/policy "
                "compliance to support safe, effective, and equitable school functioning."
            ),
            "Standard 7: Building Professional Capacity": (
                "Develop professional capacity, foster a collaborative professional culture, and support "
                "ongoing staff growth, communication, and leadership."
            ),
        }
        for name, text in ksde_std_data.items():
            with st.expander(name):
                st.write(text)

    elif st_cat == "ISTE Suite (Students, Educators, Leaders, Coaches)":
        st.markdown("### 🚀 International Society for Technology in Education (ISTE) Standards")
        st.write("*A comprehensive roadmap for the effective use of technology in schools worldwide*")
        
        iste_suite_data = {

            "ISTE Standards for Students (DigCit Suite)": (
                "1.1 Empowered Learner: Students leverage technology to take an active role in choosing, achieving and demonstrating competency in their learning goals, informed by the learning sciences.\n\n"
                "1.2 Digital Citizen: Students recognize the rights, responsibilities and opportunities of living, learning and working in an interconnected digital world, and they act and model in ways that are safe, legal and ethical.\n\n"
                "1.3 Knowledge Constructor: Students critically curate a variety of resources using digital tools to construct knowledge, produce creative artifacts and make meaningful learning experiences for themselves and others.\n\n"
                "1.4 Innovative Designer: Students use a variety of technologies within a design process to identify and solve problems by creating new, useful or imaginative solutions.\n\n"
                "1.5 Computational Thinker: Students develop and employ strategies for understanding and solving problems in ways that leverage the power of technological tools to test and refine solutions.\n\n"
                "1.6 Creative Communicator: Students communicate clearly and express themselves creatively for a variety of purposes using the platforms, tools, styles, formats and digital media appropriate to their goals.\n\n"
                "1.7 Global Collaborator: Students use digital tools to broaden their perspectives and enrich their learning by collaborating with others and working effectively in teams locally and globally."
            ),
            "ISTE Standards for Educators (Professional Pillars)": (
                "2.1 Learner: Educators continually improve their practice by learning from and with others and exploring proven and promising practices that leverage technology to improve student learning.\n\n"
                "2.2 Leader: Educators seek out opportunities for leadership to support student empowerment and success and to improve teaching and learning.\n\n"
                "2.3 Citizen: Educators inspire students to positively contribute to and responsibly participate in the digital world.\n\n"
                "2.4 Collaborator: Educators dedicate time to collaborate with both colleagues and students to improve practice, discover and share resources and ideas, and solve problems.\n\n"
                "2.5 Designer: Educators design authentic, learner-driven activities and environments that recognize and accommodate learner variability.\n\n"
                "2.6 Facilitator: Educators facilitate learning with technology to support student achievement of the ISTE Standards for Students.\n\n"
                "2.7 Analyst: Educators understand and use data to drive their instruction and support students in achieving their learning goals."
            ),
            "ISTE Standards for Education Leaders (Systemic Transformation)": (
                "3.1 Digital Citizenship Advocate: Leaders ensure all students engage in the active use of technology for learning and build their digital citizenship skills.\n\n"
                "3.2 Visionary Planner: Leaders engage others in establishing a vision, strategic plan and ongoing evaluation cycle for transforming learning with technology.\n\n"
                "3.3 Empowering Leader: Leaders create a culture where teachers and learners are empowered to use technology in innovative ways to enrich teaching and learning.\n\n"
                "3.4 Systems Designer: Leaders build teams and systems to implement, sustain and continually improve the use of technology to support learning.\n\n"
                "3.5 Connected Learner: Leaders model the use of technology in inclusive, healthy ways to solve problems, strengthen community, and stay up to date on emerging technology."
            ),
            "ISTE Standards for Coaches (Capacity Builders)": (
                "4.1 Change Agent: Coaches inspire educators and leaders to use technology to create equitable and ongoing access to high-quality learning, including building a shared vision and maximizing tech potential.\n\n"
                "4.2 Connected Learner: Coaches model standards and pursue professional learning to continually improve coaching and teaching practice.\n\n"
                "4.3 Collaborator: Coaches establish trusting and respectful coaching relationships to explore new instructional strategies and culturally relevant digital content.\n\n"
                "4.4 Learning Designer: Coaches model instructional design principles to create effective digital learning environments.\n\n"
                "4.5 Professional Learning Facilitator: Coaches design professional learning based on adult-learning frameworks to build the capacity of educational staff.\n\n"
                "4.6 Data-Driven Decision-Maker: Coaches model and support the use of qualitative and quantitative data to inform instruction and improve program outcome.\n\n"
                "4.7 Digital Citizen Advocate: Coaches model and promote safe, legal, and ethical use of digital tools and protect personal data and student privacy."
            )
        }
        for name, text in iste_suite_data.items():
            with st.expander(name):
                st.markdown(text)
                
    elif st_cat == "TPACK Framework":
        st.markdown("### 🧩 Technological Pedagogical Content Knowledge (TPACK) Framework")
        st.write("*FHSU Shared Values and Beliefs for Professional Educators*")
        
        tpack_data = {
            "TPACK (Technological Pedagogical and Content Knowledge)": "Candidates integrate current and emerging digital tools to collect, analyze, and present information; demonstrate proficiency in communication skills; design appropriate assessments; and incorporate theories and research to design and implement effective learning environments for all students.",
            "TK (Technological Knowledge)": "Candidates model and teach safe, legal, and ethical use of digital information and technology.",
            "TCK (Technological Content Knowledge)": "Candidates design/facilitate diverse learning activities that incorporate digital tools and resources.",
            "CK (Content Knowledge)": "Candidates design/facilitate lessons/opportunities that reflect subject content and academic knowledge; and design/facilitate and implement interdisciplinary units of study.",
            "PCK (Pedagogical Content Knowledge)": "Candidates make/facilitate curricular decisions based on data; collaborate with other professionals to design strategies and interventions; adapt lessons/opportunities to meet the diverse needs of all students; and reflect on practice to make necessary adjustments based on data.",
            "PK (Pedagogical Knowledge)": "Candidates model expected dispositions and engage in and reflect on professional learning opportunities.",
            "TPK (Technological Pedagogical Knowledge)": "Candidates communicate and collaborate using digital tools."
        }
        for name, text in tpack_data.items():
            with st.expander(name):
                st.write(text)
                
    elif st_cat == "CAEP Standards (2022 Initial & Advanced)":
        st.markdown("### 🏫 Council for the Accreditation of Educator Preparation (CAEP) Standards")
        st.write("*National benchmarks for initial and advanced educator preparation provider (EPP) quality*")
        
        caep_std_data = {
            "Standard R1: Content and Pedagogical Knowledge (Initial-Level)": "Candidates demonstrate an understanding of the 10 InTASC standards and can apply them in various classroom situations to support student learning.",
            "Standard R2: Clinical Partnerships and Practice (Initial-Level)": "EPP ensures effective partnerships and high-quality clinical experiences for candidates to develop and demonstrate professional knowledge, skills, and dispositions.",
            "Standard R3: Candidate Recruitment, Progression, and Support (Initial-Level)": "EPP establishes select recruitment and progression targets, monitoring pedagogical skills, content knowledge, and dispositions from admission through completion.",
            "Standard R4: Program Impact (Initial-Level)": "EPP documents that completers effectively contribute to P-12 student learning and growth, demonstrate professional responsibility, and are satisfied with their preparation.",
            "Standard R5: Quality Assurance System and Continuous Improvement (Initial-Level)": "EPP maintains a quality assurance system relying on valid and verifiable measures for continuous, evidence-based program improvement.",
            "Standard RA.1: Content and Pedagogical Knowledge (Advanced-Level)": "The provider ensures that candidates for advanced professional specialties develop critical concepts of their discipline and increase their practice of equity, diversity, and inclusion.",
            "Standard RA.2: Clinical Partnerships and Practice (Advanced-Level)": "EPP ensures collaborative, research-informed clinical partnerships and high-quality clinical experiences to support advanced specialist preparation.",
            "Standard RA.3: Candidate Quality and Selectivity (Advanced-Level)": "EPP recruits and supports high-quality candidates, monitoring progression, professional responsibilities, and academic competency from admission through completion.",
            "Standard RA.4: Satisfaction with Preparation (Advanced-Level)": "EPP documents completer and employer satisfaction with the relevance, applicability, and effectiveness of advanced preparation.",
            "Standard RA.5: Quality Assurance System and Continuous Improvement (Advanced-Level)": "EPP maintains a quality assurance system consisting of valid and reliable data from multiple measures to support continuous improvement."
        }
        for name, text in caep_std_data.items():
            with st.expander(name):
                st.write(text)
                
    else:
        st.markdown("### 📘 InTASC Model Core Teaching Standards")
        st.write("*Developed by the Interstate Teacher Assessment and Support Consortium (InTASC)*")
        intasc_data = {
            "Standard #1: Learner Development": "The teacher understands how learners grow and develop, designing and implementing developmentally appropriate and challenging learning experiences.",
            "Standard #2: Learning Differences": "The teacher uses understanding of individual differences and diverse cultures to ensure inclusive learning environments.",
            "Standard #3: Learning Environments": "The teacher works with others to create environments that support individual and collaborative learning.",
            "Standard #4: Content Knowledge": "The teacher understands central concepts and structures of the discipline, making the content accessible and meaningful.",
            "Standard #5: Application of Content": "The teacher connects concepts to engage learners in critical thinking, creativity, and collaborative problem-solving.",
            "Standard #6: Assessment": "The teacher understands and uses multiple methods of assessment to monitor learner progress and guide decision-making.",
            "Standard #7: Planning for Instruction": "The teacher plans instruction that supports every student in meeting rigorous learning goals based on curriculum, pedagogy, and context.",
            "Standard #8: Instructional Strategies": "The teacher understands and uses a variety of instructional strategies to develop deep understanding.",
            "Standard #9: Professional Learning and Ethical Practice": "The teacher engages in ongoing professional learning, evaluating practice and choices on others (students, families, and community).",
            "Standard #10: Collaboration and Leadership": "The teacher collaborates with learners, families, colleagues, and community members to ensure growth."
        }
        for name, text in intasc_data.items():
            with st.expander(name):
                st.write(text)

# TAB 4: CROWD-SOURCED SCENARIO BANK
# ==========================================
with tab_crowd:
    st.markdown("""
    <div class="card">
        <div class="card-title">📥 Crowdsourced Scenario Builder: Learning from Experience</div>
        <p style="color: #475569; font-size: 1.02rem; line-height: 1.6; margin: 0;">
            Enrich our professional database by contributing real-world events or dilemmas you have personally navigated. 
            The AI engine will <b>securely anonymize all personal data and school identifying marks</b>, transforming 
            raw experiential events into interactive classroom practice studies with automated feedback!
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    crowd_role = st.selectbox("Role Involved in the Incident", ["Classroom Teacher", "School Principal", "District Superintendent", "Instructional Coach"], key="crowd_role_key")
    crowd_standards = st.multiselect("Primary Standards Violated or Involved", ["InTASC Model Core Teaching Standards", "KSDE Building Leadership Standards (PreK–12)", "ISTE Standards (Students, Educators, Leaders, Coaches)", "TPACK Technology Integration Framework", "CAEP Educator Preparation Accreditation Standards" ], default=["InTASC Model Core Teaching Standards"], key="crowd_std_key")
    
    raw_event = st.text_area(
        "Describe the actual real-world event in your own words (e.g. 'Last year a 5th grade teacher took a photo of a student's project and posted it to her personal Facebook with the kid's face visible. The dad got super mad because of custody issues.'):",
        placeholder="Type or paste the raw details of the real event. Keep it candid—the AI will clean and sanitize all names and identifiers.",
        height=150,
        key="raw_event_key"
    )
    
    crowd_btn = st.button("🔒 Anonymize & Engineer Practice Case", key="crowd_btn_key")
    
    if crowd_btn:
        if not raw_event:
            st.warning("Please describe the real-world event before submitting.")
        elif not api_key:
            st.warning("⚠️ Enter a Gemini API Key in the sidebar to activate the live Crowdsourced Generator.")
        else:
            with st.spinner("🔒 Sanitizing and engineering interactive case study..."):
                system_instruction_crowd = (
                    "You are an expert professor of education and professional case study writer.\n"
                    "Your job is to take a raw, unstructured real-world incident and:\n"
                    "1. SCRUB all personal identifiable information (PII) including real names, cities, schools, and districts. Replace them with realistic but generalized descriptors.\n"
                    "2. Polish the narrative into an engaging, 2-3 paragraph professional case study.\n"
                    "3. Align the case study with educational standards (InTASC, KSDE Building Leadership Standards, or ISTE).\n"
                    "4. Generate exactly TWO challenging multiple-choice questions (Checkpoints) with 4 options each (A, B, C, D) and detailed, high-pedagogy feedback explaining why every single option is correct or incorrect based on professional ethics and standards.\n"
                    "You must respond ONLY with a valid JSON object with this exact structure:\n"
                    "{\n"
                    "  \"title\": \"A short, catchy case title (e.g., 'The Social Media Boundary Slip')\",\n"
                    "  \"audience\": \"Target audience\",\n"
                    "  \"focus\": \"Standards alignment summary\",\n"
                    "  \"scenario\": \"The polished, fully anonymized 2-3 paragraph narrative study.\",\n"
                    "  \"difficulty\": \"High\",\n"
                    "  \"questions\": [\n"
                    "    {\n"
                    "      \"question\": \"Question text for checkpoint 1\",\n"
                    "      \"choices\": [\"A) ...\", \"B) ...\", \"C) ...\", \"D) ...\"],\n"
                    "      \"feedbacks\": {\"A\": \"...\", \"B\": \"...\", \"C\": \"...\", \"D\": \"...\"}\n"
                    "    },\n"
                    "    {\n"
                    "      \"question\": \"Question text for checkpoint 2\",\n"
                    "      \"choices\": [\"A) ...\", \"B) ...\", \"C) ...\", \"D) ...\"],\n"
                    "      \"feedbacks\": {\"A\": \"...\", \"B\": \"...\", \"C\": \"...\", \"D\": \"...\"}\n"
                    "    }\n"
                    "  ]\n"
                    "}"
                )
                prompt_crowd = f"Raw Event Story: {raw_event}\nTarget Role: {crowd_role}\nStandards Base: {', '.join(crowd_standards)}\n"
                
                text_crowd_out = query_gemini(api_key, prompt_crowd, system_instruction_crowd, json_mode_val=True)
                data_crowd_parsed = parse_json_safely(text_crowd_out)
                
                if data_crowd_parsed:
                    case_title = data_crowd_parsed.get("title", "Submitted Case")
                    st.session_state.crowdsourced_scenarios[case_title] = data_crowd_parsed
                    st.success(f"🎉 Success! Real-world event securely anonymized and added to the **Crowdsourced Session Bank** as **'{case_title}'**!")
                    st.balloons()
                    
                    st.markdown("### 👁️ Preview of Your Engineered Case Study")
                    st.markdown(f"**Title:** `{case_title}`")
                    st.markdown(f"**Audience:** `{data_crowd_parsed.get('audience')}` | **Focus:** `{data_crowd_parsed.get('focus')}`")
                    st.write(data_crowd_parsed.get("scenario"))
                    
                                      # Clean export options (Download, Email, Copy, plus collapsed JSON)
                    st.markdown("---")
                    st.markdown("#### 📤 Save, Copy, or Email Your Case")

                    clean_case_lines = [
                        "EDULEAD-SIM: GENERATED CASE SCENARIO",
                        "=" * 60,
                        "",
                    ]
                    if isinstance(data_crowd_parsed, dict):
                        for k, v in data_crowd_parsed.items():
                            label = str(k).replace("_", " ").upper()
                            if isinstance(v, list):
                                formatted_val = "\n".join(f"  - {item}" for item in v)
                            else:
                                formatted_val = str(v)
                            clean_case_lines.append(f"{label}:\n{formatted_val}\n")
                    else:
                        clean_case_lines.append(str(data_crowd_parsed))

                    clean_case_text = "\n".join(clean_case_lines)

                    col_exp_1, col_exp_2 = st.columns([1, 1])
                    with col_exp_1:
                        st.download_button(
                            label="📄 Download Clean Case (.txt)",
                            data=clean_case_text,
                            file_name="EduLead_Case_Scenario.txt",
                            mime="text/plain",
                            use_container_width=True,
                        )

                    with col_exp_2:
                        subject = urllib.parse.quote("EduLead-SIM: Generated Case Scenario")
                        body = urllib.parse.quote(
                            clean_case_text[:1800]
                            + (
                                "\n\n[Truncated for email link — use 'Download Clean Case' for full text]"
                                if len(clean_case_text) > 1800
                                else ""
                            )
                        )
                        st.link_button(
                            "✉️ Open in Email App",
                            f"mailto:?subject={subject}&body={body}",
                            use_container_width=True,
                        )

                    with st.expander("📋 View / Copy Clean Text (For Webmail or Google Docs)"):
                        st.code(clean_case_text, language=None)

                    with st.expander("📥 Advanced: View Raw Shareable Case JSON"):
                        st.write("Copy this JSON to share with a facilitator or import into another session:")
                        st.json(data_crowd_parsed)
                else:
                    st.error("Failed to parse the crowdsourced case. Please check your API key or description and try again.")
