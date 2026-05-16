import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="CateringOS Pro Demo",
    page_icon="🍽️",
    layout="centered",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Heebo:wght@300;400;500;600;700;800;900&display=swap');

html, body, [class*="css"] {
    direction: rtl;
    text-align: right;
    font-family: 'Heebo', sans-serif !important;
}

.stApp {
    background:
        radial-gradient(circle at top right, rgba(217,164,65,0.12), transparent 30%),
        radial-gradient(circle at bottom left, rgba(79,120,255,0.12), transparent 34%),
        #070b10;
    color: #f5f5f5;
}

.block-container {
    padding: 16px 13px 145px 13px !important;
    max-width: 440px !important;
}

section[data-testid="stSidebar"],
[data-testid="collapsedControl"],
#MainMenu, footer, header {
    display: none !important;
    visibility: hidden !important;
}

h1,h2,h3,p { margin-top: 0; }

.top {
    display:flex;
    align-items:center;
    justify-content:space-between;
    gap:10px;
    margin-bottom: 16px;
}
.logo-wrap { text-align:center; }
.logo {
    font-size: 24px;
    letter-spacing: 2.5px;
    font-weight: 600;
    line-height: 1;
    white-space: nowrap;
}
.gold { color:#d9a441; }
.pro {
    color:#d9a441;
    letter-spacing: 6px;
    font-size: 11px;
    margin-top: 5px;
}
.icon, .pill {
    min-width: 48px;
    height: 46px;
    border-radius: 15px;
    border: 1px solid rgba(255,255,255,0.10);
    background: rgba(14,20,29,0.86);
    display:flex;
    align-items:center;
    justify-content:center;
}
.pill {
    padding:0 12px;
    font-size:13px;
    color:#d8dde6;
    white-space: nowrap;
}
.dot {
    width:8px;
    height:8px;
    background:#4ed06f;
    border-radius:999px;
    display:inline-block;
    margin-left:6px;
}

.hero {
    margin: 8px 0 15px 0;
}
.hero h1 {
    font-size: 38px;
    line-height: 1.05;
    letter-spacing: -1px;
    font-weight: 900;
    margin:0 0 8px 0;
}
.hero p {
    color:#9aa4b2;
    font-size: 15px;
    line-height:1.45;
}

.card, .lead, .quote {
    background: rgba(14,20,29,0.93);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 22px;
    padding: 16px;
    margin-bottom: 13px;
    box-shadow: 0 16px 36px rgba(0,0,0,0.22);
}
.card h2, .card h3, .lead h2 { margin: 0 0 10px 0; }

.radar {
    border: 1px solid rgba(217,164,65,0.25);
    background:
        radial-gradient(circle at center, rgba(217,164,65,0.18), transparent 45%),
        rgba(14,20,29,0.94);
}
.big-num {
    font-size: 38px;
    font-weight:900;
    line-height:1;
}
.sub {
    color:#9aa4b2;
    font-size: 13px;
}
.grid2 {
    display:grid;
    grid-template-columns: 1fr 1fr;
    gap: 11px;
}
.metric {
    background: rgba(255,255,255,0.035);
    border: 1px solid rgba(255,255,255,0.075);
    border-radius: 18px;
    padding: 14px;
    min-height: 112px;
}
.metric-title { font-size:15px; font-weight:800; }
.metric-num { font-size:31px; font-weight:900; margin-top:8px; }

.task {
    display:flex;
    gap:12px;
    align-items:center;
    padding: 13px 0;
    border-bottom:1px solid rgba(255,255,255,0.07);
}
.task:last-child { border-bottom:none; }
.ico {
    width:46px;
    height:46px;
    border-radius:15px;
    display:flex;
    align-items:center;
    justify-content:center;
    flex:0 0 46px;
    font-size:21px;
}
.red { background:rgba(255,93,102,0.15); color:#ff5d66; }
.green { background:rgba(78,208,111,0.15); color:#4ed06f; }
.goldbg { background:rgba(217,164,65,0.16); color:#d9a441; }
.blue { background:rgba(91,140,255,0.15); color:#5b8cff; }
.purple { background:rgba(165,108,255,0.15); color:#a56cff; }
.task-title { font-size:16px; font-weight:850; }
.task-sub { color:#9aa4b2; font-size:13px; margin-top:3px; }
.arrow { margin-right:auto; color:#9aa4b2; font-size:24px; }

.badge {
    display:inline-block;
    padding:5px 10px;
    border-radius:999px;
    font-size:12px;
    font-weight:850;
    border:1px solid rgba(255,255,255,0.12);
}
.b-hot { color:#ffce75; background:rgba(217,164,65,0.13); }
.b-new { color:#4ed06f; background:rgba(78,208,111,0.12); }
.b-wait { color:#7ea1ff; background:rgba(91,140,255,0.12); }
.b-danger { color:#ff7b82; background:rgba(255,93,102,0.12); }

.row {
    display:flex;
    justify-content:space-between;
    gap:12px;
    align-items:flex-start;
}
.avatar {
    width:52px;
    height:52px;
    border-radius:16px;
    background:rgba(255,255,255,0.055);
    display:flex;
    align-items:center;
    justify-content:center;
    font-size:24px;
    flex:0 0 52px;
}
.ai-box {
    margin-top:12px;
    padding:13px;
    border-radius:16px;
    background:rgba(78,208,111,0.08);
    border:1px solid rgba(78,208,111,0.28);
    color:#dfffe7;
    font-size:14px;
    line-height:1.45;
}
.warn-box {
    margin-top:12px;
    padding:13px;
    border-radius:16px;
    background:rgba(217,164,65,0.08);
    border:1px solid rgba(217,164,65,0.25);
    color:#ffe6aa;
    font-size:14px;
    line-height:1.45;
}
.actions {
    display:grid;
    grid-template-columns: 1fr 1fr;
    gap:9px;
    margin-top:12px;
}
.action {
    border:1px solid rgba(255,255,255,0.10);
    background:rgba(255,255,255,0.035);
    border-radius:15px;
    padding:12px 8px;
    text-align:center;
    font-weight:850;
    font-size:14px;
}
.chat-client, .chat-ai {
    padding: 13px;
    border-radius: 17px;
    margin: 9px 0;
    font-size: 14.5px;
    line-height: 1.45;
}
.chat-client { background: rgba(255,255,255,0.07); }
.chat-ai { background: rgba(25,130,65,0.34); }
.price {
    font-size:42px;
    font-weight:900;
    color:#d9a441;
    line-height:1;
}
.small-list {
    margin: 0;
    padding-right: 18px;
    color:#d8dde6;
    line-height:1.75;
    font-size:14.5px;
}
.nav-card {
    position: sticky;
    bottom: 82px;
    z-index: 50;
    background: rgba(7,11,16,0.96);
    border: 1px solid rgba(255,255,255,0.10);
    border-radius: 22px;
    padding: 10px;
    margin-top: 18px;
    box-shadow: 0 14px 35px rgba(0,0,0,0.35);
    backdrop-filter: blur(12px);
}
.nav-title {
    color:#9aa4b2;
    font-size:12px;
    text-align:center;
    margin-bottom:8px;
}
.stButton > button {
    width: 100%;
    border-radius: 15px;
    height: 45px;
    font-weight: 850;
    background: rgba(14,20,29,0.92);
    color: #f5f5f5;
    border: 1px solid rgba(255,255,255,0.10);
}
[data-testid="stDataFrame"] {
    border-radius: 18px;
    overflow: hidden;
}
textarea, input {
    direction: rtl !important;
}
</style>
""", unsafe_allow_html=True)

if "page" not in st.session_state:
    st.session_state.page = "בית"

def set_page(p):
    st.session_state.page = p

def top():
    st.markdown("""
    <div class="top">
        <div class="pill"><span class="dot"></span>AI פעיל</div>
        <div class="logo-wrap">
            <div class="logo">CATERING<span class="gold">OS</span></div>
            <div class="pro">PRO DEMO</div>
        </div>
        <div class="icon">☰</div>
    </div>
    """, unsafe_allow_html=True)

def nav():
    st.markdown('<div class="nav-card"><div class="nav-title">ניווט דמו מהיר</div>', unsafe_allow_html=True)
    c1,c2,c3 = st.columns(3)
    with c1: st.button("בית", on_click=set_page, args=("בית",), key="n1")
    with c2: st.button("לידים", on_click=set_page, args=("לידים",), key="n2")
    with c3: st.button("ליד בודד", on_click=set_page, args=("ליד בודד",), key="n3")
    c4,c5,c6 = st.columns(3)
    with c4: st.button("AI", on_click=set_page, args=("AI WhatsApp",), key="n4")
    with c5: st.button("הצעה", on_click=set_page, args=("הצעת מחיר",), key="n5")
    with c6: st.button("עוד", on_click=set_page, args=("עוד",), key="n6")
    st.markdown('</div>', unsafe_allow_html=True)

def home():
    top()
    st.markdown('<div class="hero"><h1>רדאר העסק<br><span class="gold">של היום</span></h1><p>המערכת מזהה מה דחוף, מה חם, ומה יכול להפוך לכסף.</p></div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="card radar">
        <div class="row">
            <div>
                <h2>הזדמנות חמה עכשיו</h2>
                <div class="sub">ליד חינה 150 אורחים שאל על הצעה</div>
            </div>
            <div class="big-num gold">₪8.4K</div>
        </div>
        <div class="ai-box">✨ המלצת AI: לא לשלוח תפריט. קודם לאבחן מה חשוב לה: שפע, סדר, זמן הגעה, ומה קיבלה בהצעות אחרות.</div>
    </div>
    <div class="grid2">
        <div class="metric"><div class="metric-title">לידים חמים</div><div class="metric-num" style="color:#4ed06f">8</div><div class="sub">3 דורשים מענה</div></div>
        <div class="metric"><div class="metric-title">הצעות פתוחות</div><div class="metric-num" style="color:#d9a441">5</div><div class="sub">₪32,600 פתוח</div></div>
        <div class="metric"><div class="metric-title">אירועים החודש</div><div class="metric-num" style="color:#5b8cff">7</div><div class="sub">2 דורשים טיפול</div></div>
        <div class="metric"><div class="metric-title">קניות חסרות</div><div class="metric-num" style="color:#ff7b82">4</div><div class="sub">לפני אירוע קרוב</div></div>
    </div>
    <div class="card">
        <h2>מה דורש טיפול</h2>
        <div class="task"><div class="ico red">💬</div><div><div class="task-title">לקוח מחכה לתשובה</div><div class="task-sub">18 דקות — חינה 150 איש</div></div><div class="arrow">›</div></div>
        <div class="task"><div class="ico goldbg">₪</div><div><div class="task-title">הצעה לאישור</div><div class="task-sub">ה־AI הכין טיוטה, לא נשלחה</div></div><div class="arrow">›</div></div>
        <div class="task"><div class="ico green">🛒</div><div><div class="task-title">קניות לאירוע</div><div class="task-sub">חסר אורז, שתייה ועגבניות</div></div><div class="arrow">›</div></div>
    </div>
    """, unsafe_allow_html=True)

def leads():
    top()
    st.markdown('<div class="hero"><h1>לידים</h1><p>כל פנייה מקבלת סטטוס, כאב לקוח וצעד הבא.</p></div>', unsafe_allow_html=True)
    data = [
        ("מור ביטון","חדש","חינה","150","31.05","מפחדת שלא יהיה מספיק אוכל","לאבחן לפני מחיר","b-new"),
        ("דניאל כהן","חם","בר מצווה","220","22.06","קיבל הצעה זולה יותר","להסביר ערך ושקט","b-hot"),
        ("יעל שטיינר","ממתין","אירוע חברה","80","05.06","צריכה סדר ואחריות","פולואפ רגוע","b-wait"),
        ("רועי לוי","דחוף","שבת חתן","120","מחר","קניות לא סגורות","להעביר לבעל העסק","b-danger"),
    ]
    for name,status,etype,guests,date,pain,next_step,badge in data:
        st.markdown(f"""
        <div class="lead">
            <div class="row">
                <div>
                    <span class="badge {badge}">{status}</span>
                    <h2 style="margin:8px 0 4px 0">{name}</h2>
                    <div class="sub">{etype} • {guests} אורחים • {date}</div>
                </div>
                <div class="avatar">👤</div>
            </div>
            <div class="warn-box">כאב לקוח: {pain}</div>
            <div class="ai-box">✨ צעד הבא: {next_step}</div>
            <div class="actions"><div class="action">פתח ליד</div><div class="action">WhatsApp</div></div>
        </div>
        """, unsafe_allow_html=True)

def single_lead():
    top()
    st.markdown('<div class="hero"><h1>מור ביטון</h1><p>חינה • 150 אורחים • פתח תקווה • 31.05</p></div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="card">
        <h2>סיכום ליד</h2>
        <div class="grid2">
            <div class="metric"><div class="metric-title">רמת חום</div><div class="metric-num" style="color:#d9a441">92</div><div class="sub">חם מאוד</div></div>
            <div class="metric"><div class="metric-title">שווי משוער</div><div class="metric-num" style="color:#4ed06f">₪8.4K</div><div class="sub">לפני אישור</div></div>
        </div>
    </div>
    <div class="card">
        <h2>מה ה־AI הבין</h2>
        <div class="task"><div class="ico red">♡</div><div><div class="task-title">כאב מרכזי</div><div class="task-sub">פחד שלא יהיה מספיק אוכל ושהאירוע לא ייראה מכובד</div></div></div>
        <div class="task"><div class="ico goldbg">★</div><div><div class="task-title">מה חשוב לה</div><div class="task-sub">שפע, סדר, הגעה בזמן, בלי התעסקות ביום האירוע</div></div></div>
        <div class="task"><div class="ico blue">?</div><div><div class="task-title">מה חסר</div><div class="task-sub">האם יש הצעה מתחרה ומה כלול בה</div></div></div>
    </div>
    <div class="ai-box">✨ המלצת AI: לשלוח הודעת אבחון קצרה, לא תפריט ולא מחיר. להבין מה היא קיבלה בהצעה אחרת ואז לבנות הצעה סביב שקט ואחריות.</div>
    <div class="actions"><div class="action">צור הצעה</div><div class="action">שלח הודעה</div><div class="action">סגור ליד</div><div class="action">העבר אליי</div></div>
    """, unsafe_allow_html=True)

def ai_page():
    top()
    st.markdown('<div class="hero"><h1>AI WhatsApp</h1><p>ה־AI מנהל שיחה לפי שיטת המכירה — אבל מחיר ותפריט דורשים אישור.</p></div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="card">
        <h2>שיחת לקוח</h2>
        <div class="chat-client">היי, אני צריכה חינה ל־150 איש. אפשר לקבל תפריט ומחיר?</div>
        <div class="chat-ai">בשמחה 🙏 כדי לדייק לך הצעה שבאמת תתאים, אשאל קודם כמה דברים קצרים: איפה האירוע, באיזו שעה, ומה הכי חשוב לך — שפע, נראות, מחיר או מינימום התעסקות?</div>
        <div class="chat-client">הכי חשוב לי שלא יחסר אוכל ושזה ייראה מכובד. קיבלתי כבר הצעה אחת.</div>
        <div class="chat-ai">מעולה, זה בדיוק מסוג הדברים שכדאי לדייק מראש. מה היה כלול בהצעה שקיבלת, והאם היה שם גם סידור/פריסה וליווי ביום האירוע?</div>
    </div>
    <div class="card">
        <h2>אבחון מכירה</h2>
        <div class="task"><div class="ico green">✓</div><div><div class="task-title">נאסף</div><div class="task-sub">חינה, 150 איש, פתח תקווה, ערב</div></div></div>
        <div class="task"><div class="ico red">♡</div><div><div class="task-title">כאב</div><div class="task-sub">פחד מחוסר אוכל ונראות לא מכובדת</div></div></div>
        <div class="task"><div class="ico goldbg">!</div><div><div class="task-title">גבול AI</div><div class="task-sub">לא לשלוח מחיר או תפריט בלי אישור</div></div></div>
    </div>
    """, unsafe_allow_html=True)
    st.text_area("תשובה מוצעת לאישור", "מור, מעולה שהדגשת את זה 🙏 אצלנו הדגש הוא לא רק האוכל עצמו, אלא שהכול מגיע מסודר, בזמן, בשפע ועם אחריות — כדי שאת לא תתעסקי ביום האירוע. אני אכין לך סיכום מסודר שמתאים לחינה של 150 איש, ורק אחרי אישור נשלח הצעה מסודרת.", height=145)
    c1,c2 = st.columns(2)
    with c1: st.button("אשר ושלח")
    with c2: st.button("ערוך לפני שליחה")
    st.button("עצור AI לשיחה זו")

def quote():
    top()
    st.markdown('<div class="hero"><h1>הצעת מחיר</h1><p>טיוטה מוכנה — לא נשלחת בלי אישור בעל העסק.</p></div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="quote">
        <span class="badge b-hot">ממתין לאישור</span>
        <h2 style="margin-top:10px">חינה משפחת ביטון</h2>
        <div class="sub">150 אורחים • פתח תקווה • 31.05 • 19:00</div>
        <div style="height:14px"></div>
        <div class="price">₪8,400</div>
        <div class="sub">מחיר ללקוח לפני אישור סופי</div>
    </div>
    <div class="card">
        <h2>מה ההצעה מוכרת</h2>
        <ul class="small-list">
            <li>כיבוד שמגיע מסודר ובזמן</li>
            <li>שפע שמוריד פחד מחוסר אוכל</li>
            <li>פריסה מכובדת מול האורחים</li>
            <li>ליווי ואחריות כדי שהלקוחה לא תתעסק</li>
        </ul>
    </div>
    <div class="grid2">
        <div class="metric"><div class="metric-title">עלות קניות</div><div class="metric-num" style="color:#a56cff">₪2.45K</div><div class="sub">משוער</div></div>
        <div class="metric"><div class="metric-title">רווח משוער</div><div class="metric-num" style="color:#4ed06f">₪5.95K</div><div class="sub">לפני עבודה</div></div>
    </div>
    <div class="ai-box">✨ ניסוח AI: “ההצעה מותאמת לאופי האירוע, עם דגש על שפע, סדר ואפס התעסקות ביום החינה.”</div>
    <div class="actions"><div class="action">אשר ושלח</div><div class="action">ערוך מחיר</div><div class="action">צור PDF</div><div class="action">שמור טיוטה</div></div>
    """, unsafe_allow_html=True)

def events():
    top()
    st.markdown('<div class="hero"><h1>אירועים</h1><p>לוח חודשי שמראה מה מוכן ומה דורש טיפול.</p></div>', unsafe_allow_html=True)
    for day,title,status,cls in [
        ("12","משפחת ביטון — חינה","קניות חסרות • הצעה אושרה","goldbg"),
        ("18","משפחת כהן — בר מצווה","מוכן לביצוע","green"),
        ("24","אירוע חברה","תשלום פתוח • דורש טיפול","red"),
    ]:
        st.markdown(f"""
        <div class="lead">
            <div class="row">
                <div class="ico {cls}">{day}</div>
                <div style="flex:1">
                    <h2 style="margin:0 0 4px 0">{title}</h2>
                    <div class="sub">{status}</div>
                </div>
                <div class="arrow">›</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

def shopping():
    top()
    st.markdown('<div class="hero"><h1>קניות</h1><p>ה־AI מחשב כמויות ועלויות לפי אירוע, תפריט ומחירי מוצרים.</p></div>', unsafe_allow_html=True)
    st.selectbox("בחר אירוע", ["חינה משפחת ביטון — 150 אורחים", "בר מצווה משפחת כהן — 220 אורחים"])
    st.markdown("""
    <div class="grid2">
        <div class="metric"><div class="metric-title">עלות כוללת</div><div class="metric-num" style="color:#a56cff">₪2,450</div><div class="sub">קניות משוערות</div></div>
        <div class="metric"><div class="metric-title">חוסרים</div><div class="metric-num" style="color:#ff7b82">3</div><div class="sub">לפני סגירה</div></div>
    </div>
    """, unsafe_allow_html=True)
    df = pd.DataFrame([
        ["אורז פרסי","12 ק״ג","₪8.90","חסר"],
        ["עגבניות","18 ק״ג","₪7.50","הוזמן"],
        ["שתייה 1.5L","30 יח׳","₪5.90","נקנה"],
        ["בצל יבש","10 ק״ג","₪8.90","חסר"],
        ["חמוצים","8 ק״ג","₪12.00","לבדיקה"],
    ], columns=["מוצר","כמות","מחיר","סטטוס"])
    st.dataframe(df, use_container_width=True, hide_index=True)
    st.markdown('<div class="warn-box">AI: מחיר העגבניות עלה ב־18%. כדאי לבדוק ספק נוסף לפני סגירה.</div>', unsafe_allow_html=True)

def more():
    top()
    st.markdown('<div class="hero"><h1>עוד מסכים</h1><p>מסכים משלימים לדמו ולמפתח.</p></div>', unsafe_allow_html=True)
    st.button("אירועים", on_click=set_page, args=("אירועים",), key="m1")
    st.button("קניות", on_click=set_page, args=("קניות",), key="m2")
    st.button("תפריטים", on_click=set_page, args=("תפריטים",), key="m3")
    st.button("הגדרות AI", on_click=set_page, args=("הגדרות AI",), key="m4")
    st.button("פרופיל עסק", on_click=set_page, args=("פרופיל עסק",), key="m5")

def simple(title, subtitle, html):
    top()
    st.markdown(f'<div class="hero"><h1>{title}</h1><p>{subtitle}</p></div>', unsafe_allow_html=True)
    st.markdown(f'<div class="card">{html}</div>', unsafe_allow_html=True)

page = st.session_state.page
if page == "בית": home()
elif page == "לידים": leads()
elif page == "ליד בודד": single_lead()
elif page == "AI WhatsApp": ai_page()
elif page == "הצעת מחיר": quote()
elif page == "אירועים": events()
elif page == "קניות": shopping()
elif page == "עוד": more()
elif page == "תפריטים":
    simple("תפריטים", "התפריטים מאושרים על ידי בעל העסק. AI לא משנה לבד.", """
    <h2>חינה פרימיום</h2>
    <ul class="small-list">
        <li>מתאים ל־100–250 אורחים</li>
        <li>מחיר לאורח: ₪56</li>
        <li>סטטוס: פעיל</li>
        <li>AI רשאי להמליץ, לא לערוך</li>
    </ul>
    """)
elif page == "הגדרות AI":
    simple("הגדרות AI", "מה אוטומטי, מה דורש אישור ומה אסור.", """
    <div class="task"><div class="ico green">✓</div><div><div class="task-title">אוטומטי</div><div class="task-sub">אבחון, סיכום, פולואפ, פתיחת ליד, קניות</div></div></div>
    <div class="task"><div class="ico goldbg">!</div><div><div class="task-title">דורש אישור</div><div class="task-sub">הצעת מחיר, תפריט, התחייבות, בקשה מיוחדת</div></div></div>
    <div class="task"><div class="ico red">×</div><div><div class="task-title">אסור</div><div class="task-sub">להמציא מחיר, לסגור עסקה לבד, למחוק מידע</div></div></div>
    """)
elif page == "פרופיל עסק":
    simple("פרופיל עסק", "מקור האמת של ה־AI.", """
    <h2>CateringOS Demo Business</h2>
    <ul class="small-list">
        <li>לוגו / תמונת פרופיל</li>
        <li>אזורי שירות</li>
        <li>טון דיבור</li>
        <li>הבטחת שירות</li>
        <li>תנאי תשלום וביטול</li>
        <li>דברים שאסור להבטיח</li>
    </ul>
    """)
else:
    home()

nav()
