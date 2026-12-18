import streamlit as st
import json
import os
import random
import uuid
import re
import urllib.request
import urllib.error
from datetime import date, datetime, timedelta

st.set_page_config(page_title="LAQ", page_icon="📚", layout="wide")

# ---------- THEME ----------
st.markdown("""
<style>
:root{--bg:#100d18;--panel:#1c1728;--panel2:#251d35;--soft:#302542;--lav:#b69aff;--pink:#ee9bd7;--text:#f7f1ff;--muted:#b9adc9;--line:#45365d}
.stApp{background:radial-gradient(ellipse at 8% -5%,rgba(151,103,255,.24),transparent 34%),radial-gradient(ellipse at 94% 12%,rgba(235,125,207,.10),transparent 29%),linear-gradient(145deg,#100d18,#151020 52%,#100d18);color:var(--text)}
.block-container{max-width:1320px;padding-top:1.8rem;padding-bottom:3.5rem}
[data-testid="stSidebar"]{background:linear-gradient(180deg,#1a1426,#171321 70%,#1d162b);border-right:1px solid #3b2c51}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p{color:#ded2f1}
[data-testid="stSidebar"] [data-testid="stImage"]{padding:4px 18px 0}
h1,h2,h3,h4,p,label{color:var(--text)}
h2{letter-spacing:-.025em} h3{letter-spacing:-.02em}
[data-testid="stMetric"]{background:linear-gradient(145deg,#29203a,#1e192b);border:1px solid #4a3964;border-radius:19px;padding:18px 18px 15px;box-shadow:0 10px 28px #0003}
[data-testid="stMetricLabel"]{color:#c9b9df}
[data-testid="stMetricValue"]{color:#c5aaff;font-weight:800}
.stButton>button,.stFormSubmitButton>button,.stDownloadButton>button{border-radius:13px;border:1px solid #604b80;background:linear-gradient(145deg,#342845,#292137);color:#f7f1ff;min-height:2.75rem;font-weight:700;transition:all .18s ease;box-shadow:0 5px 16px #0002}
.stButton>button:hover,.stDownloadButton>button:hover{border-color:#c3a7ff;background:linear-gradient(145deg,#49335f,#362747);color:white;transform:translateY(-1px)}
.stButton>button[kind="primary"],.stFormSubmitButton>button[kind="primary"],.stDownloadButton>button[kind="primary"]{background:linear-gradient(110deg,#b99aff,#e1a5ed);color:#1a1225;border:1px solid #d8baff;box-shadow:0 7px 22px #a67bdf35}
[data-testid="stTextInput"] input,[data-testid="stTextArea"] textarea,[data-testid="stSelectbox"] div[data-baseweb="select"]>div,[data-testid="stDateInput"] input{background:#211a2e;color:var(--text);border:1px solid #4a3a60;border-radius:12px}
[data-testid="stTabs"] button{color:#c7b8d9;font-weight:700}
[data-testid="stTabs"] button[aria-selected="true"]{color:#e2cfff;border-bottom-color:#b99aff}
[data-testid="stExpander"]{background:linear-gradient(145deg,#211a2e,#1a1625);border:1px solid #423353;border-radius:15px}
[data-testid="stAlert"]{border-radius:14px}
.laq-hero{position:relative;overflow:hidden;background:radial-gradient(circle at 90% 10%,rgba(205,154,255,.24),transparent 28%),linear-gradient(118deg,#38264f 0%,#241b36 48%,#21182d 100%);border:1px solid #624b7e;border-radius:25px;padding:27px 30px;margin:4px 0 26px;box-shadow:0 18px 48px #0005,inset 0 1px #ffffff12}
.laq-hero:after{content:"✦";position:absolute;right:6%;top:-28px;font-size:145px;color:#e8d6ff;opacity:.09;transform:rotate(14deg);pointer-events:none}
.laq-hero small{color:#d9c4ff;letter-spacing:.16em;font-weight:900;font-size:.72rem}
.laq-hero h1{margin:.4rem 0 .55rem;font-size:2.35rem;letter-spacing:-.045em}
.laq-hero p{color:#d2c4e3;margin:0;font-size:1.02rem}
.laq-brand{font-size:1.25rem;font-weight:900;letter-spacing:-.04em;color:#f3eaff;margin:0 0 2px}
.laq-brand span{color:#c3a4ff}
.laq-kicker{color:#c7b4df;font-size:.78rem;letter-spacing:.13em;font-weight:800;text-transform:uppercase}
.laq-panel{background:linear-gradient(145deg,#282039,#1d1829);border:1px solid #49375f;border-radius:18px;padding:19px 20px;box-shadow:0 10px 26px #0002;height:100%}
.laq-panel h3{margin-top:0}
.laq-premium{background:radial-gradient(circle at 90% 10%,#a96be655,transparent 30%),linear-gradient(125deg,#38204c,#241a35 62%,#30203c);border:1px solid #9c70bd;border-radius:23px;padding:25px;box-shadow:0 16px 38px #0004}
.laq-premium h2{margin:.25rem 0 .5rem}
.laq-pill{display:inline-block;border:1px solid #8d70ad;background:#4a3263;color:#f3e5ff;border-radius:999px;padding:5px 11px;font-size:.72rem;font-weight:900;letter-spacing:.09em}
.laq-tip{background:linear-gradient(110deg,#2d2340,#251d34);border:1px solid #59446f;border-left:4px solid var(--lav);border-radius:13px;padding:14px 17px}
[data-testid="stProgressBar"]>div>div{background:linear-gradient(90deg,#9873ed,#d5a6f4,#eea7d8)}
hr{border-color:#40314f}
footer{visibility:hidden}
@media(max-width:700px){.block-container{padding:1rem}.laq-hero{padding:20px}.laq-hero h1{font-size:1.75rem}.laq-premium{padding:19px}}
</style>
""", unsafe_allow_html=True)


# ---------- STORAGE (keeps the original JSON files and formats) ----------
NOTES_FILE = "notes.json"
FLASH_FILE = "flashcards.json"
QUIZ_FILE = "quizzes.json"
HISTORY_FILE = "quiz_history.json"
TASK_FILE = "study_tasks.json"
SETTINGS_FILE = "study_settings.json"
PAYMENTS_FILE = "payment_requests.json"
UPI_ID = "umabasvoju@oksbi"
PREMIUM_PRICE = 20

def load_data(filename, default):
    if not os.path.exists(filename):
        return default
    try:
        with open(filename, "r", encoding="utf-8") as f:
            value = json.load(f)
        return value if isinstance(value, type(default)) else default
    except (json.JSONDecodeError, OSError, TypeError):
        return default

def save_data(filename, data):
    temp = filename + ".tmp"
    with open(temp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.replace(temp, filename)

def groq_request(prompt, system, max_tokens=2500):
    try:
        api_key = st.secrets["GROQ_API_KEY"]
    except Exception:
        return None, "Groq API key not found. Check .streamlit/secrets.toml. Your non-AI features still work."
    payload = {
        "model": "openai/gpt-oss-20b",
        "messages": [{"role":"system","content":system},{"role":"user","content":prompt}],
        "temperature": 0.35,
        "max_tokens": max_tokens
    }
    request = urllib.request.Request(
        "https://api.groq.com/openai/v1/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={"User-Agent":"LAQ/2.2","Authorization":f"Bearer {api_key}","Content-Type":"application/json"},
        method="POST"
    )
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            result = json.loads(response.read().decode("utf-8"))
        return result["choices"][0]["message"]["content"], None
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        try:
            detail = json.loads(body).get("error", {}).get("message", body)
        except Exception:
            detail = body
        return None, f"Groq returned HTTP {e.code}: {detail}"
    except urllib.error.URLError as e:
        return None, f"Couldn't reach Groq. Check your internet connection. ({e.reason})"
    except Exception as e:
        return None, f"AI request failed: {e}"

def parse_json_response(text):
    if not text:
        raise ValueError("The AI returned an empty response.")
    cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", text.strip(), flags=re.I)
    start = cleaned.find("{")
    end = cleaned.rfind("}")
    if start >= 0 and end > start:
        cleaned = cleaned[start:end+1]
    return json.loads(cleaned)

def ai_questions(title, content, count, difficulty):
    prompt = f"""Create {count} multiple-choice questions using ONLY this note.
Difficulty: {difficulty}. Return JSON only:
{{"questions":[{{"question":"...","options":{{"A":"...","B":"...","C":"...","D":"..."}},"correct":"A","explanation":"..."}}]}}
Each question must have four distinct options, exactly one correct answer, and a short explanation.
TITLE: {title}
NOTE: {content[:10000]}"""
    raw, error = groq_request(prompt, "You are a careful study-question writer. Never invent facts beyond the note.", 3000)
    if error:
        return [], error
    try:
        data = parse_json_response(raw)
        out = []
        for q in data.get("questions", []):
            opts = q.get("options", {})
            correct = str(q.get("correct", "")).upper()
            if str(q.get("question", "")).strip() and all(str(opts.get(k, "")).strip() for k in "ABCD") and correct in "ABCD" and len(correct) == 1:
                out.append({"question":str(q["question"]).strip(),"options":{k:str(opts[k]).strip() for k in "ABCD"},"correct":correct,"explanation":str(q.get("explanation","")).strip(),"topic":title})
        return out[:count], None if out else "AI response did not contain valid questions. Try again."
    except Exception as e:
        return [], f"Couldn't read the AI questions: {e}"

def ai_flashcards(title, content, count):
    prompt = f"""Create {count} useful question-and-answer flashcards based ONLY on this note.
Return JSON only: {{"cards":[{{"question":"...","answer":"..."}}]}}
Keep answers concise but meaningful. TITLE: {title}
NOTE: {content[:10000]}"""
    raw, error = groq_request(prompt, "You create accurate active-recall flashcards. Never add facts not in the note.", 3000)
    if error:
        return [], error
    try:
        data = parse_json_response(raw)
        cards = []
        for c in data.get("cards", []):
            q, a = str(c.get("question","")).strip(), str(c.get("answer","")).strip()
            if q and a:
                cards.append({"question":q,"answer":a,"topic":title,"created":date.today().isoformat(),"reviewed":0,"due":date.today().isoformat()})
        return cards[:count], None if cards else "No valid cards came back. Try again."
    except Exception as e:
        return [], f"Couldn't read the AI flashcards: {e}"

def ai_summary(title, content):
    return groq_request(f"Create a clear, exam-focused summary of this note. Include key ideas, definitions, and a short 'check yourself' section. Do not add outside facts.\nTITLE: {title}\nNOTE: {content[:12000]}",
                        "You are a concise and accurate study tutor.", 1800)

def ensure_card_fields(cards):
    changed = False
    for card in cards:
        if isinstance(card, dict):
            for key, value in [("reviewed",0),("due",date.today().isoformat()),("created",date.today().isoformat()),("topic","General")]:
                if key not in card:
                    card[key] = value
                    changed = True
    if changed:
        save_data(FLASH_FILE, cards)
    return cards

def hero(eyebrow, heading, subtitle):
    left, right = st.columns([5,1])
    with left:
        st.markdown(f'<div class="laq-hero"><small>{eyebrow}</small><h1>{heading}</h1><p>{subtitle}</p></div>', unsafe_allow_html=True)
    with right:
        logo_path = os.path.join(os.path.dirname(__file__), "laqstudy_logo.png")
        if os.path.exists(logo_path):
            st.image(logo_path, width=125)

def playful_line():
    lines = ["Tiny progress still counts. Unlike that one tab you've had open for three weeks. 😭",
             "One focused session beats five hours of pretending to study.",
             "Your future self called. They said thanks for showing up.",
             "No academic comeback happens by osmosis. Open the notes. 💜"]
    st.caption(random.choice(lines))


def get_settings():
    return load_data(SETTINGS_FILE, {"demo_premium": False})

def premium_active():
    return bool(get_settings().get("demo_premium", False))

def set_demo_premium(enabled):
    settings = get_settings()
    settings["demo_premium"] = bool(enabled)
    save_data(SETTINGS_FILE, settings)

def brand_sidebar():
    logo_path = os.path.join(os.path.dirname(__file__), "laqstudy_logo.png")
    if os.path.exists(logo_path):
        st.sidebar.image(logo_path, width=150)
    st.sidebar.markdown('<div class="laq-brand">LAQ</div><div class="laq-kicker">Make learning click.</div>', unsafe_allow_html=True)
    st.sidebar.markdown(" ")
    if st.session_state.get("laq_premium_active", False):
        st.sidebar.markdown('<span class="laq-pill">✦ PREMIUM ACTIVE</span>', unsafe_allow_html=True)
    else:
        st.sidebar.caption("Your little corner for big comebacks.")

# ---------- DASHBOARD ----------
def dashboard():
    notes = load_data(NOTES_FILE,{})
    cards = ensure_card_fields(load_data(FLASH_FILE,[]))
    quizzes = load_data(QUIZ_FILE,[])
    history = load_data(HISTORY_FILE,[])
    tasks = load_data(TASK_FILE,[])
    due = sum(1 for c in cards if c.get("due",date.today().isoformat()) <= date.today().isoformat())
    done_tasks = sum(1 for t in tasks if t.get("done"))
    total_tasks = len(tasks)
    hero("YOUR PERSONAL STUDY SPACE","📚 LAQ","A calmer, smarter place to get that academic comeback going.")
    if st.session_state.get("laq_premium_active", False):
        st.markdown('<div class="laq-tip">✦ <b>LAQ Premium is active.</b> Your extra study tools are ready. Go cause an academic comeback.</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="laq-tip">🌙 <b>Little steps, big results.</b> Your study space is ready. Premium demo is available whenever you want to preview the extras.</div>', unsafe_allow_html=True)
    cols = st.columns(4)
    cols[0].metric("📝 Notes",len(notes))
    cols[1].metric("🧠 Flashcards",len(cards))
    cols[2].metric("🎯 Questions",len(quizzes))
    cols[3].metric("🏆 Quiz attempts",len(history))
    st.subheader("Your progress")
    a,b,c = st.columns(3)
    avg = sum(float(x.get("percentage",0)) for x in history)/len(history) if history else 0
    a.metric("Average quiz score",f"{avg:.1f}%")
    b.metric("Cards due today",due)
    c.metric("Tasks completed",f"{done_tasks}/{total_tasks}")
    if total_tasks:
        st.progress(done_tasks/total_tasks)
    st.subheader("Today's study plan")
    today_tasks = [t for t in tasks if t.get("date")==date.today().isoformat()]
    if today_tasks:
        for t in today_tasks:
            st.write(("☑️ " if t.get("done") else "▫️ ")+t.get("title","Study task"))
    else:
        st.info("No tasks planned for today. Add a small goal in Study Planner.")
    st.subheader("Quick actions")
    x,y,z = st.columns(3)
    x.markdown("**📝 Build your notes**\n\nSave material and turn it into revision tools.")
    y.markdown("**🧠 Review flashcards**\n\nPractise active recall and revisit due cards.")
    z.markdown("**🎯 Test yourself**\n\nTake a quiz and track your progress.")
    playful_line()

# ---------- NOTES ----------
def notes_page():
    notes = load_data(NOTES_FILE,{})
    hero("SAVE WHAT YOU LEARN","📝 Notes Library","Your knowledge base. Keep it tidy; future-you has enough problems.")
    with st.expander("＋ Create a new note",expanded=not bool(notes)):
        with st.form("new_note",clear_on_submit=True):
            title = st.text_input("Note title",placeholder="e.g. Biology — Cell Structure")
            content = st.text_area("Study material",height=190,placeholder="Write or paste your notes here...")
            submitted = st.form_submit_button("Save note",type="primary",use_container_width=True)
        if submitted:
            if title.strip() and content.strip():
                if title.strip() in notes:
                    st.warning("A note with that title already exists. Rename it or edit the existing note.")
                else:
                    notes[title.strip()] = content.strip()
                    save_data(NOTES_FILE,notes)
                    st.success("Note saved. Look at you being organised. 💜")
                    st.rerun()
            else:
                st.warning("Add both a title and some content.")
    if not notes:
        st.info("Your library is empty. Create your first note above.")
        return
    search = st.text_input("🔎 Search notes",placeholder="Find a topic...")
    filtered = [n for n in notes if search.lower() in n.lower() or search.lower() in notes[n].lower()]
    selected = st.selectbox("Choose a note",filtered) if filtered else None
    if not selected:
        st.warning("No matching notes.")
        return
    st.markdown(f"### {selected}")
    tab_read,tab_edit,tab_ai = st.tabs(["Read","Edit","AI Study Tools"])
    with tab_read:
        st.text(notes[selected])
        st.download_button("⬇️ Download this note",notes[selected],file_name=re.sub(r"[^A-Za-z0-9_-]+","_",selected)+".txt")
    with tab_edit:
        with st.form("edit_note"):
            new_title = st.text_input("Title",value=selected)
            new_content = st.text_area("Content",value=notes[selected],height=240)
            save = st.form_submit_button("Save changes",type="primary")
        if save:
            if new_title.strip() and new_content.strip():
                if new_title.strip()!=selected and new_title.strip() in notes:
                    st.error("That title is already in use.")
                else:
                    del notes[selected]
                    notes[new_title.strip()] = new_content.strip()
                    save_data(NOTES_FILE,notes)
                    st.success("Changes saved.")
                    st.rerun()
            else:
                st.warning("Title and content cannot be empty.")
        if st.button("🗑️ Delete this note",key="delete_note"):
            st.session_state["delete_note_target"] = selected
        if st.session_state.get("delete_note_target")==selected:
            st.warning("This permanently deletes the note. Continue?")
            yes,no = st.columns(2)
            if yes.button("Yes, delete",type="primary"):
                del notes[selected]
                save_data(NOTES_FILE,notes)
                st.session_state.pop("delete_note_target",None)
                st.rerun()
            if no.button("Cancel"):
                st.session_state.pop("delete_note_target",None)
                st.rerun()
    with tab_ai:
        st.caption("AI features use your existing Groq API key. Review generated material for accuracy.")
        count = st.slider("Number of flashcards",3,15,8,key="note_ai_card_count")
        if st.button("🧠 Generate flashcards",type="primary",use_container_width=True):
            with st.spinner("Turning your note into active-recall cards..."):
                generated,error = ai_flashcards(selected,notes[selected],count)
            if error: st.error(error)
            else:
                cards = load_data(FLASH_FILE,[])
                cards.extend(generated)
                save_data(FLASH_FILE,cards)
                st.success(f"Added {len(generated)} flashcards to your deck.")
        qcount = st.slider("Number of quiz questions",3,10,5,key="note_ai_quiz_count")
        difficulty = st.selectbox("Quiz difficulty",["Easy","Medium","Hard"],index=1,key="note_ai_difficulty")
        if st.button("🎯 Generate quiz questions",use_container_width=True):
            with st.spinner("Building your quiz..."):
                generated,error = ai_questions(selected,notes[selected],qcount,difficulty)
            if error: st.error(error)
            else:
                quizzes = load_data(QUIZ_FILE,[])
                quizzes.extend(generated)
                save_data(QUIZ_FILE,quizzes)
                st.success(f"Added {len(generated)} questions to Quiz Zone.")
        if st.button("✨ Create an exam-focused summary",use_container_width=True):
            with st.spinner("Summarising your note..."):
                summary,error = ai_summary(selected,notes[selected])
            if error: st.error(error)
            else: st.markdown(summary)

# ---------- FLASHCARDS ----------
def flashcards_page():
    cards = ensure_card_fields(load_data(FLASH_FILE,[]))
    hero("ACTIVE RECALL","🧠 Flashcard Studio","Don't just reread. Try to remember. That's where the learning happens.")
    create_tab,study_tab,manage_tab = st.tabs(["＋ Create","▶ Study deck","🗂️ Manage"])
    with create_tab:
        with st.form("create_flashcard",clear_on_submit=True):
            q = st.text_area("Front — question or prompt",placeholder="What is...")
            a = st.text_area("Back — answer",placeholder="The answer is...")
            topic = st.text_input("Topic / subject",value="General")
            submit = st.form_submit_button("Add flashcard",type="primary",use_container_width=True)
        if submit:
            if q.strip() and a.strip():
                cards.append({"question":q.strip(),"answer":a.strip(),"topic":topic.strip() or "General","created":date.today().isoformat(),"reviewed":0,"due":date.today().isoformat()})
                save_data(FLASH_FILE,cards)
                st.success("Card added. Your brain has homework now.")
                st.rerun()
            else: st.warning("Fill in both sides of the card.")
    with study_tab:
        if not cards:
            st.info("Create a card or generate cards from a note first.")
        else:
            topics = ["All topics"]+sorted(set(c.get("topic","General") for c in cards))
            chosen_topic = st.selectbox("Filter deck",topics)
            deck = [c for c in cards if chosen_topic=="All topics" or c.get("topic","General")==chosen_topic]
            due_only = st.checkbox("Study only cards due today",value=False)
            if due_only:
                deck = [c for c in deck if c.get("due",date.today().isoformat())<=date.today().isoformat()]
            if not deck:
                st.success("Nothing due in this filtered deck. Suspiciously responsible of you. 💜")
            else:
                if "flash_idx" not in st.session_state: st.session_state.flash_idx=0
                if "flash_reveal" not in st.session_state: st.session_state.flash_reveal=False
                idx = st.session_state.flash_idx % len(deck)
                card = deck[idx]
                st.caption(f"CARD {idx+1} OF {len(deck)} · {card.get('topic','General')}")
                st.progress((idx+1)/len(deck))
                with st.container(border=True):
                    st.markdown("#### FRONT")
                    st.markdown(f"### {card.get('question','')}")
                    if st.session_state.flash_reveal:
                        st.divider()
                        st.caption("BACK")
                        st.markdown(card.get("answer",""))
                    if st.button("🙈 Hide answer" if st.session_state.flash_reveal else "👀 Reveal answer",type="primary",use_container_width=True):
                        st.session_state.flash_reveal=not st.session_state.flash_reveal
                        st.rerun()
                if st.session_state.flash_reveal:
                    st.write("How well did you remember?")
                    r1,r2,r3 = st.columns(3)
                    def review_card(days):
                        card["reviewed"]=int(card.get("reviewed",0))+1
                        card["due"]=(date.today()+timedelta(days=days)).isoformat()
                        save_data(FLASH_FILE,cards)
                        st.session_state.flash_idx=(st.session_state.flash_idx+1)%len(deck)
                        st.session_state.flash_reveal=False
                        st.rerun()
                    r1.button("Again · 1 day",on_click=review_card,args=(1,),use_container_width=True)
                    r2.button("Good · 3 days",on_click=review_card,args=(3,),use_container_width=True)
                    r3.button("Easy · 7 days",on_click=review_card,args=(7,),use_container_width=True)
                else:
                    p,n = st.columns(2)
                    if p.button("← Previous",use_container_width=True):
                        st.session_state.flash_idx=(st.session_state.flash_idx-1)%len(deck); st.session_state.flash_reveal=False; st.rerun()
                    if n.button("Next →",use_container_width=True):
                        st.session_state.flash_idx=(st.session_state.flash_idx+1)%len(deck); st.session_state.flash_reveal=False; st.rerun()
    with manage_tab:
        if not cards: st.info("No flashcards yet.")
        else:
            st.metric("Total cards",len(cards))
            for i,card in enumerate(cards):
                with st.expander(f"{i+1}. {card.get('question','Untitled')}"):
                    st.write("**Answer:**",card.get("answer",""))
                    st.caption(f"Topic: {card.get('topic','General')} · Reviewed: {card.get('reviewed',0)} · Due: {card.get('due','—')}")
                    if st.button("Delete card",key=f"del_card_{i}"):
                        cards.pop(i); save_data(FLASH_FILE,cards); st.rerun()

# ---------- QUIZZES ----------
def quizzes_page():
    quizzes = load_data(QUIZ_FILE,[])
    history = load_data(HISTORY_FILE,[])
    hero("PRACTISE UNDER PRESSURE","🎯 Quiz Zone","Build a question bank, take a test, learn from mistakes.")
    build,take,past = st.tabs(["＋ Build","▶ Take a quiz","🏆 Results"])
    with build:
        saved_notes = load_data(NOTES_FILE,{})
        if saved_notes:
            st.subheader("AI question generator")
            note = st.selectbox("Source note",list(saved_notes),key="quiz_note_source")
            count = st.slider("Questions to generate",3,10,5,key="quiz_gen_count")
            diff = st.selectbox("Difficulty",["Easy","Medium","Hard"],key="quiz_gen_diff")
            if st.button("✨ Generate with AI",type="primary",use_container_width=True):
                with st.spinner("Creating questions from your note..."):
                    made,error = ai_questions(note,saved_notes[note],count,diff)
                if error: st.error(error)
                else:
                    quizzes.extend(made); save_data(QUIZ_FILE,quizzes); st.success(f"Added {len(made)} questions."); st.rerun()
        else: st.info("Add notes to unlock AI quiz generation.")
        st.divider()
        st.subheader("Create a question manually")
        with st.form("manual_question",clear_on_submit=True):
            question = st.text_area("Question")
            aa,bb = st.columns(2)
            with aa: A=st.text_input("Option A"); C=st.text_input("Option C")
            with bb: B=st.text_input("Option B"); D=st.text_input("Option D")
            correct=st.selectbox("Correct answer",list("ABCD"))
            explanation=st.text_area("Explanation (optional)")
            save=st.form_submit_button("Save question",type="primary")
        if save:
            if all(x.strip() for x in [question,A,B,C,D]):
                quizzes.append({"question":question.strip(),"options":{"A":A.strip(),"B":B.strip(),"C":C.strip(),"D":D.strip()},"correct":correct,"explanation":explanation.strip(),"topic":"Manual"})
                save_data(QUIZ_FILE,quizzes); st.success("Question saved."); st.rerun()
            else: st.warning("Complete the question and all four options.")
        st.divider()
        st.subheader(f"Question bank · {len(quizzes)} questions")
        if quizzes:
            for i,q in enumerate(quizzes):
                with st.expander(f"{i+1}. {q.get('question','Untitled')}"):
                    for k,v in q.get("options",{}).items(): st.write(f"**{k}.** {v}")
                    st.caption(f"Correct: {q.get('correct','—')} · {q.get('topic','General')}")
                    if q.get("explanation"): st.write(q["explanation"])
                    if st.button("Delete question",key=f"del_question_{i}"):
                        quizzes.pop(i); save_data(QUIZ_FILE,quizzes); st.rerun()
    with take:
        if not quizzes: st.info("Add some questions first.")
        else:
            if "quiz_active" not in st.session_state: st.session_state.quiz_active=False
            if "quiz_done" not in st.session_state: st.session_state.quiz_done=False
            if st.button("🔄 Start a new quiz",type="primary",use_container_width=True):
                amount=st.selectbox("How many questions?",[min(5,len(quizzes)),min(10,len(quizzes)),len(quizzes)],key="quiz_amount_select") if False else min(10,len(quizzes))
                st.session_state.quiz_pool=random.sample(quizzes,amount)
                st.session_state.quiz_pos=0; st.session_state.quiz_score=0; st.session_state.quiz_active=True; st.session_state.quiz_done=False; st.session_state.quiz_checked=False; st.session_state.quiz_run=st.session_state.get("quiz_run",0)+1
                st.rerun()
            if st.session_state.quiz_active and not st.session_state.quiz_done:
                pool=st.session_state.quiz_pool; pos=st.session_state.quiz_pos
                q=pool[pos]
                st.caption(f"QUESTION {pos+1} OF {len(pool)}")
                st.progress((pos+1)/len(pool))
                with st.container(border=True):
                    st.markdown(f"### {q['question']}")
                    chosen=st.radio("Choose one",list(q["options"]),format_func=lambda k:f"{k}. {q['options'][k]}",key=f"quiz_{st.session_state.quiz_run}_{pos}",disabled=st.session_state.quiz_checked)
                    if not st.session_state.quiz_checked:
                        if st.button("Check answer",type="primary",use_container_width=True):
                            st.session_state.quiz_checked=True
                            if chosen==q["correct"]: st.session_state.quiz_score+=1
                            st.rerun()
                    else:
                        if chosen==q["correct"]: st.success("Correct! Your brain is online. ✨")
                        else: st.error(f"Not quite. Correct answer: {q['correct']}. {q['options'][q['correct']]}")
                        if q.get("explanation"): st.info(q["explanation"])
                        if st.button("Next question →",use_container_width=True):
                            st.session_state.quiz_pos+=1; st.session_state.quiz_checked=False
                            if st.session_state.quiz_pos>=len(pool):
                                score=st.session_state.quiz_score; total=len(pool); pct=score/total*100
                                history.append({"score":score,"total":total,"percentage":pct,"date":datetime.now().isoformat(timespec="minutes")})
                                save_data(HISTORY_FILE,history); st.session_state.quiz_done=True; st.session_state.quiz_active=False
                            st.rerun()
            if st.session_state.quiz_done:
                score=st.session_state.quiz_score; total=len(st.session_state.quiz_pool); pct=score/total*100
                st.success("Quiz complete. Nice work!")
                x,y=st.columns(2); x.metric("Score",f"{score}/{total}"); y.metric("Result",f"{pct:.1f}%")
                st.progress(pct/100)
                st.write("Keep going." if pct>=80 else "Review the tricky bits and give it another go.")
    with past:
        if not history: st.info("Your completed quiz attempts will appear here.")
        else:
            avg=sum(float(h.get("percentage",0)) for h in history)/len(history)
            a,b=st.columns(2); a.metric("Attempts",len(history)); b.metric("Average",f"{avg:.1f}%")
            st.line_chart([h.get("percentage",0) for h in history],y_label="Score (%)")
            for i,h in enumerate(reversed(history),1):
                with st.container(border=True):
                    st.write(f"**Attempt {i}** · {h.get('date','')}")
                    st.write(f"{h.get('score',0)} / {h.get('total',0)} · {h.get('percentage',0):.1f}%")
                    st.progress(min(max(float(h.get("percentage",0))/100,0),1))

# ---------- STUDY PLANNER ----------
def planner_page():
    tasks=load_data(TASK_FILE,[])
    hero("MAKE A PLAN, THEN MAKE IT HAPPEN","📅 Study Planner","Small, realistic tasks. No 14-hour fantasy schedules.")
    with st.form("add_task",clear_on_submit=True):
        title=st.text_input("Study task",placeholder="e.g. Revise photosynthesis")
        due=st.date_input("Planned date",value=date.today())
        subject=st.text_input("Subject (optional)")
        submitted=st.form_submit_button("＋ Add to plan",type="primary",use_container_width=True)
    if submitted:
        if title.strip():
            tasks.append({"id":datetime.now().strftime("%Y%m%d%H%M%S%f"),"title":title.strip(),"subject":subject.strip(),"date":due.isoformat(),"done":False})
            save_data(TASK_FILE,tasks); st.success("Added to your plan."); st.rerun()
        else: st.warning("Give the task a name.")
    if not tasks:
        st.info("Your planner is empty. Add one manageable task.")
        return
    st.subheader("Your tasks")
    filter_mode=st.selectbox("Show",["All","Upcoming","Completed"])
    shown=tasks
    if filter_mode=="Upcoming": shown=[t for t in tasks if not t.get("done")]
    elif filter_mode=="Completed": shown=[t for t in tasks if t.get("done")]
    for task in sorted(shown,key=lambda t:t.get("date","")):
        with st.container(border=True):
            left,right=st.columns([5,1])
            with left:
                st.write(("~~"+task.get("title","")+"~~") if task.get("done") else f"**{task.get('title','')}**")
                st.caption(f"{task.get('subject','General')} · {task.get('date','')}")
            with right:
                new=st.checkbox("Done",value=task.get("done",False),key=f"task_{task.get('id')}")
                if new!=task.get("done",False):
                    task["done"]=new; save_data(TASK_FILE,tasks); st.rerun()
    if st.button("Delete all completed tasks"):
        tasks=[t for t in tasks if not t.get("done")]; save_data(TASK_FILE,tasks); st.rerun()

# ---------- PREMIUM / MANUAL UPI ----------
def premium_page():
    settings = get_settings()
    payments = load_data(PAYMENTS_FILE, [])
    active = bool(st.session_state.get("laq_premium_active", False))
    st.markdown('<div class="laq-premium"><span class="laq-pill">✦ LAQ PREMIUM</span><h2>Unlock the extra study power.</h2><p style="color:#e0d0f1">One simple payment. A little less procrastination, a little more progress.</p></div>', unsafe_allow_html=True)
    st.write("")
    if active:
        st.success("Premium is active in this browser session. 💜")
    else:
        st.markdown(f"### ₹{PREMIUM_PRICE} · Premium access")
        st.write("Pay using any UPI app. After paying, submit the UPI transaction reference. LAQ's owner will verify the payment and approve access.")
        upi_link = f"upi://pay?pa={UPI_ID}&pn=LAQ&am={PREMIUM_PRICE}&cu=INR&tn=LAQ%20Premium"
        st.markdown(f"**UPI ID:** `{UPI_ID}`")
        st.link_button("Open UPI app to pay ₹20", upi_link, type="primary", use_container_width=True)
        st.caption("If the button does not open an app, copy the UPI ID above and pay ₹20 manually in Google Pay, PhonePe, Paytm or another UPI app.")
        with st.form("laq_payment_request", clear_on_submit=True):
            customer = st.text_input("Your name or email", placeholder="How should we identify your request?")
            utr = st.text_input("UPI transaction reference / UTR", placeholder="Enter it after completing payment")
            submitted = st.form_submit_button("Submit payment for verification", type="primary", use_container_width=True)
        if submitted:
            if not customer.strip() or not utr.strip():
                st.warning("Enter your name/email and the UPI reference number.")
            elif any(str(p.get("utr", "")).strip().lower() == utr.strip().lower() for p in payments):
                st.error("That transaction reference has already been submitted.")
            else:
                request_id = "LAQ-" + uuid.uuid4().hex[:10].upper()
                payments.append({"request_id":request_id,"customer":customer.strip(),"utr":utr.strip(),"amount":PREMIUM_PRICE,"status":"pending","created":datetime.now().isoformat(timespec="minutes")})
                save_data(PAYMENTS_FILE, payments)
                st.success("Request submitted. Save this request code:")
                st.code(request_id)
                st.info("Premium will not activate until the payment is checked and approved.")
        st.divider()
        st.subheader("Already submitted a payment?")
        request_code = st.text_input("Enter your LAQ request code", key="laq_check_request")
        if st.button("Check approval", use_container_width=True):
            match = next((p for p in payments if p.get("request_id", "").upper() == request_code.strip().upper()), None)
            if match and match.get("status") == "approved":
                st.session_state["laq_premium_active"] = True
                st.success("Payment approved! Premium unlocked. 💜")
                st.rerun()
            elif match:
                st.info("Your request is still pending verification.")
            else:
                st.error("Request code not found. Check it and try again.")

    st.subheader("What's inside Premium")
    features = [
        ("📈","Deep-dive analytics","See quiz performance, study activity, and revision progress in one place."),
        ("🎯","Exam readiness snapshot","Get a quick overview of your notes, question bank, flashcards, and unfinished tasks."),
        ("🗓️","Focus sprint","Turn your existing study tasks into a short, manageable study session."),
        ("🌌","Exclusive LAQ identity","A special Premium status and a richer study dashboard experience."),
    ]
    cols=st.columns(2)
    for i,(emoji,title,desc) in enumerate(features):
        with cols[i%2]:
            st.markdown(f'<div class="laq-panel"><div style="font-size:1.65rem">{emoji}</div><h3>{title}</h3><p style="color:#c6b8d8">{desc}</p></div>',unsafe_allow_html=True)
    st.caption("Manual UPI workflow: a submitted reference is not proof of payment. The owner must verify the money arrived before approving it.")


def payment_admin_page():
    st.title("LAQ · Payment approvals")
    st.caption("Private owner area. Never share your admin PIN.")
    try:
        admin_pin = str(st.secrets.get("LAQ_ADMIN_PIN", ""))
    except Exception:
        admin_pin = ""
    if not admin_pin:
        st.warning("Admin approval is not configured yet. Add LAQ_ADMIN_PIN to your Streamlit app Secrets before using this page.")
        st.code('LAQ_ADMIN_PIN = "choose-a-long-private-pin"')
        return
    entered = st.text_input("Admin PIN", type="password")
    if entered != admin_pin:
        st.info("Enter the admin PIN to view payment requests.")
        return
    payments = load_data(PAYMENTS_FILE, [])
    pending = [p for p in payments if p.get("status") == "pending"]
    st.metric("Pending requests", len(pending))
    if not pending:
        st.success("No pending payment requests.")
    for p in pending:
        with st.container(border=True):
            st.write(f"**{p.get('customer','Customer')}** · ₹{p.get('amount', PREMIUM_PRICE)}")
            st.write(f"UPI reference: `{p.get('utr','')}`")
            st.caption(f"Request: {p.get('request_id','')} · {p.get('created','')}")
            if st.button("Approve after checking bank receipt", key=f"approve_{p.get('request_id')}", type="primary"):
                p["status"] = "approved"
                p["approved_at"] = datetime.now().isoformat(timespec="minutes")
                save_data(PAYMENTS_FILE, payments)
                st.success("Approved. The customer can now enter their LAQ request code to activate Premium.")
                st.rerun()
    approved = [p for p in payments if p.get("status") == "approved"]
    st.caption(f"Approved requests: {len(approved)}")


# ---------- SETTINGS / BACKUP ----------
def settings_page():
    hero("YOUR DATA, YOUR CONTROL","⚙️ Settings & Backup","Keep your study work safe. Make backups now, not after disaster.")
    st.subheader("Download a complete backup")
    files={NOTES_FILE:load_data(NOTES_FILE,{}),FLASH_FILE:load_data(FLASH_FILE,[]),QUIZ_FILE:load_data(QUIZ_FILE,[]),HISTORY_FILE:load_data(HISTORY_FILE,[]),TASK_FILE:load_data(TASK_FILE,[]),SETTINGS_FILE:load_data(SETTINGS_FILE,{"demo_premium":False})}
    backup=json.dumps({"app":"LAQ","version":"2.2","exported":datetime.now().isoformat(),"data":files},ensure_ascii=False,indent=2)
    st.download_button("⬇️ Download all LAQ data",backup,file_name=f"laq-backup-{date.today().isoformat()}.json",mime="application/json",type="primary",use_container_width=True)
    st.caption("This includes notes, flashcards, quizzes, quiz history and planner tasks. Keep the backup somewhere safe.")
    st.divider()
    st.subheader("Restore a backup")
    upload=st.file_uploader("Choose an LAQ backup JSON file",type=["json"])
    if upload and st.button("Restore backup",type="primary"):
        try:
            data=json.loads(upload.getvalue().decode("utf-8"))["data"]
            expected={NOTES_FILE:dict,FLASH_FILE:list,QUIZ_FILE:list,HISTORY_FILE:list,TASK_FILE:list,SETTINGS_FILE:dict}
            for filename,kind in expected.items():
                value=data.get(filename,kind())
                if not isinstance(value,kind): raise ValueError(f"Invalid data for {filename}")
            for filename,value in data.items():
                if filename in expected: save_data(filename,value)
            st.success("Backup restored. Reloading your workspace."); st.rerun()
        except Exception as e: st.error(f"Couldn't restore that backup: {e}")
    st.divider()
    st.subheader("AI connection")
    try:
        has_key=bool(st.secrets.get("GROQ_API_KEY",""))
    except Exception: has_key=False
    st.write("Groq API key:", "Connected in secrets.toml" if has_key else "Not configured")
    st.caption("The app's notes, manual flashcards, quizzes and planner work without AI. Never share your API key.")

# ---------- NAVIGATION ----------
pages=[
    st.Page(dashboard,title="Dashboard",icon="🏠",default=True),
    st.Page(notes_page,title="Notes",icon="📝"),
    st.Page(flashcards_page,title="Flashcards",icon="🧠"),
    st.Page(quizzes_page,title="Quizzes",icon="🎯"),
    st.Page(planner_page,title="Study Planner",icon="📅"),
    st.Page(premium_page,title="Premium",icon="✨"),
    st.Page(payment_admin_page,title="Payment Admin",icon="🔒"),
    st.Page(settings_page,title="Settings & Backup",icon="⚙️")
]
navigation=st.navigation(pages)
brand_sidebar()
navigation.run()
