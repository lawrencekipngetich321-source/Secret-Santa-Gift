from pathlib import Path
import streamlit as st

HERE = Path(__file__).parent
SANTA_NAME = "Your Secret Santa"  # change the sign-off if you like

# (question, [(answer, points 0-3), ...])
COFFEE = [
    ("The office is buzzing and everyone needs HR at once. What powers your calm?",
     [("A strong cup of coffee", 3), ("A quick cappuccino, then action", 2), ("A cup of tea", 1), ("A long drink of water", 0)]),
    ("You've just helped a colleague grow. How do you celebrate that win?",
     [("With my favourite coffee", 3), ("With a creamy latte", 2), ("With a sweet treat", 1), ("With a chilled drink", 0)]),
    ("Before a big people decision, what helps you think clearly?",
     [("A quiet moment with coffee", 3), ("Coffee and my notebook", 2), ("A chat with a trusted teammate", 1), ("A glass of water and fresh air", 0)]),
    ("Which strength do you most love bringing to your team?",
     [("Warmth that makes people open up, like a good brew", 3), ("Energy that gets everyone started", 2),
      ("Balance when things get busy", 1), ("Freshness that keeps everyone going", 0)]),
]
WATER = [
    ("What's always beside you at your desk?",
     [("My water bottle, obviously", 3), ("A glass I keep refilling", 2), ("A forgotten glass", 1), ("A coffee mug", 0)]),
    ("Your ideal December afternoon?",
     [("A hike or workout", 3), ("A road trip", 2), ("Window shopping", 1), ("Curled up with a hot drink", 0)]),
    ("How do you feel about a straw?",
     [("Sipping is a lifestyle", 3), ("Very handy", 2), ("Take it or leave it", 1), ("Not in my cappuccino", 0)]),
    ("Halfway through a busy day, you reach for…",
     [("Ice-cold water", 3), ("Lemon or cucumber water", 2), ("Juice", 1), ("Espresso", 0)]),
]
TIE = ("A tie! One gift box, one last choice: which sounds lovelier right now?",
       [("A warm mug between cold hands", "coffee"), ("A cool, refreshing sip", "water")])

# Alternate the two sets so she can't guess the scoring
QUESTIONS = [(kind, q) for pair in zip(COFFEE, WATER) for kind, q in zip(("coffee", "water"), pair)]

GIFTS = {
    "coffee": {
        "title": "You're a coffee soul ☕",
        "image": "coffee.jpeg",
        "notes": [
            "You help people grow. May this cup remind you how far your impact reaches.",
            "Behind many confident teammates is an HR manager who listened. Thank you for being that person.",
            "Your strength steadies the team, even on the busiest days.",
            "Here's to a new year of purpose, proud moments and coffee that stays warm.",
        ],
    },
    "water": {
        "title": "You're a hydration queen 💧",
        "image": "bottles.jpeg",
        "notes": [
            "You pour so much into others. This is your reminder to refill, too.",
            "Three bottles, zero excuses: one for work, one for play, one for big days.",
            "Like water, you're refreshing, essential and quietly powerful.",
            "Take a sip, take a breath. You're doing better than you think.",
        ],
    },
}

st.set_page_config(page_title="Secret Santa", page_icon="🎄", layout="centered")
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Mountains+of+Christmas:wght@700&family=Nunito:wght@400;700&display=swap');
.stApp {background: radial-gradient(circle at 50% 0%, #1f5c44, #0c2b21 70%); font-family:'Nunito',sans-serif;}
header[data-testid="stHeader"] {background:transparent;}
.stApp p, .stApp label {color:#fff8ea; font-family:'Nunito',sans-serif;}
h1.hero, h2.hero {font-family:'Mountains of Christmas',serif !important; color:#fff8ea; text-align:center;}
h1.hero {font-size:3.4rem;} h2.hero {font-size:2.1rem;}
.lights {height:14px; background:radial-gradient(circle, #ffcf5c 4px, transparent 5px) 0 0/44px 14px,
         radial-gradient(circle, #e0364c 4px, transparent 5px) 22px 0/44px 14px;}
.center {text-align:center;}
.stButton, .stButton button {width:100%;}
.stButton button {background:#fff8ea; border:2px solid #d9a93e; border-radius:40px; padding:.7rem;}
.stButton button p {color:#14402f !important; font-weight:700;}
.stButton button:hover, .stButton button:focus-visible {background:#b3203a; border-color:#ffcf5c;}
.stButton button:hover p, .stButton button:focus-visible p {color:#fff !important;}
.gift {position:relative; width:170px; height:140px; margin:70px auto 30px; background:#b3203a; border-radius:8px;
       box-shadow:0 22px 40px #0008;}
.gift:before {content:""; position:absolute; left:72px; width:26px; height:100%; background:#ffcf5c;}
.lid {position:absolute; top:-30px; left:-12px; width:194px; height:36px; background:#d52b47; border-radius:6px;
      border-bottom:5px solid #8f1830;}
.lid:before {content:"🎀"; position:absolute; top:-48px; left:66px; font-size:52px;}
.note {background:#fff8ea; border:3px double #b3203a; border-radius:14px; padding:1rem 1.2rem; margin:.7rem 0;
       text-align:center;}
.stApp .note, .stApp .note p {color:#14402f;}
[data-testid="stImage"] img {border-radius:18px; border:4px solid #d9a93e;}
</style>
<div class="lights"></div>
""", unsafe_allow_html=True)

s = st.session_state
s.setdefault("stage", "welcome")
s.setdefault("answers", [])
s.setdefault("choice", None)


def heading(text, tag="h2"):
    st.markdown(f'<{tag} class="hero">{text}</{tag}>', unsafe_allow_html=True)


def go(stage):
    s.stage = stage


def answer(kind, points):
    s.answers.append((kind, points))
    if len(s.answers) == len(QUESTIONS):
        coffee = sum(p for k, p in s.answers if k == "coffee")
        water = sum(p for k, p in s.answers if k == "water")
        if coffee == water:
            s.stage = "tie"
        else:
            s.choice = "coffee" if coffee > water else "water"
            s.stage = "box"


def pick(kind):
    s.choice, s.stage = kind, "box"


def restart():
    s.stage, s.answers, s.choice = "welcome", [], None


if s.stage == "welcome":
    heading("Santa has a secret for you 🎅", "h1")
    st.markdown('<div class="gift"><div class="lid"></div></div>'
                '<p class="center">Answer 8 little questions. Your answers decide what\'s inside the box.</p>',
                unsafe_allow_html=True)
    st.button("Start the magic ✨", on_click=go, args=("quiz",))

elif s.stage == "quiz":
    i = len(s.answers)
    kind, (question, options) = QUESTIONS[i]
    st.progress(i / len(QUESTIONS), text=f"Question {i + 1} of {len(QUESTIONS)} 🎄")
    heading(question)
    for n, (label, points) in enumerate(options):
        st.button(label, key=f"q{i}_{n}", on_click=answer, args=(kind, points))

elif s.stage == "tie":
    heading(TIE[0])
    for label, kind in TIE[1]:
        st.button(label, on_click=pick, args=(kind,))

elif s.stage == "box":
    heading("Your gift is ready 🎁")
    st.markdown('<div class="gift"><div class="lid"></div></div>'
                '<p class="center">Take a deep breath. No peeking until you press the button.</p>',
                unsafe_allow_html=True)
    st.button("Open my gift box", on_click=go, args=("reveal",))

else:
    gift = GIFTS[s.choice]
    st.snow()
    st.balloons()
    heading(gift["title"], "h1")
    st.image(str(HERE / gift["image"]))
    for note in gift["notes"]:
        st.markdown(f'<div class="note">{note}</div>', unsafe_allow_html=True)
    heading(f"Merry Christmas!<br>With love, {SANTA_NAME} 🎄")
    st.button("Play again", on_click=restart)
