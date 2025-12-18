import streamlit as st
import streamlit.components.v1 as components

# 1. Config ya Streamlit iwe Wide na kuanza bila sidebar ya Streamlit
st.set_page_config(page_title="CCM Dashboard", layout="wide", initial_sidebar_state="collapsed")

# 2. CSS ya Streamlit kufanya iframe iwe Full Screen na kuficha UI za Streamlit
st.markdown("""
    <style>
        header {visibility: hidden;}
        footer {visibility: hidden;}
        #root > div:nth-child(1) > div > div > div > div > section > div {padding: 0;}
        .block-container {
            padding-top: 0rem;
            padding-bottom: 0rem;
            padding-left: 0rem;
            padding-right: 0rem;
        }
        iframe {
            display: block;
            width: 100vw;
            height: 100vh;
            border: none;
        }
    </style>
""", unsafe_allow_html=True)

# 3. Kodi yako kamili ya HTML na marekebisho ya rangi ya maandishi (Placeholder Color)
html_code = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Dashboard ya Wanachama | CCM Sexy Version</title>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.0/css/all.min.css"/>
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2/dist/umd/supabase.js"></script>

<style>
:root {
    --ccm-green: #014f2b;
    --ccm-light-green: #00a859;
    --ccm-yellow: #ffee32;
    --ccm-dark: #002f18;
    --card-shadow: 0 10px 20px rgba(0,0,0,0.5);
    --transition-speed: 0.35s;
}

body {
    margin:0;
    font-family: 'Segoe UI', sans-serif;
    background: linear-gradient(160deg, #014f2b, #00a859, #002f18);
    background-size: 400% 400%;
    animation: gradientBG 15s ease infinite;
    color:white;
    min-height: 100vh; 
}

@keyframes gradientBG {
    0%{background-position:0% 50%}
    50%{background-position:100% 50%}
    100%{background-position:0% 50%}
}

*{box-sizing:border-box;}
.sidebar {
    width:250px;
    background:rgba(1,79,43,0.95);
    position:fixed;
    height:100%;
    padding-top:20px;
    left:-250px;
    transition:left var(--transition-speed) ease;
    z-index:1000;
    box-shadow:0 4px 15px rgba(0,0,0,0.5);
}
.sidebar.show{left:0;}
.sidebar-header{color:var(--ccm-yellow); text-align:center; font-size:1.6em; margin-bottom:30px;}
.sidebar nav button{
    background:none; border:none; color:white; padding:15px 20px;
    width:100%; text-align:left; font-size:17px; cursor:pointer;
    display:flex; align-items:center; gap:15px; transition: all var(--transition-speed);
}
.sidebar nav button:hover{ background: var(--ccm-yellow); color: var(--ccm-dark); font-weight:bold;}

.topbar{
    width:100%; position:fixed; top:0; left:0; z-index:999;
    display:flex; justify-content:space-between; align-items:center;
    background:rgba(0,0,0,0.35); padding:10px 20px; box-shadow:0 4px 10px rgba(0,0,0,0.5);
}
.menu-icon{font-size:26px; cursor:pointer;}
.user-info{ display:flex; align-items:center; gap:10px; font-weight:bold; cursor:pointer;}
.user-info i{font-size:36px; color:var(--ccm-yellow);}

.main{
    margin-left:0; padding:80px 40px 40px 40px;
    transition: margin-left var(--transition-speed);
    overflow-y:auto; height:100vh;
}
.main.shift{margin-left:250px;}

.section-header{ font-size:2em; margin-bottom:20px; border-bottom:2px solid var(--ccm-yellow); padding-bottom:10px; }

#summary-cards{ display:flex; flex-wrap:wrap; gap:20px; margin-bottom:30px; }
.card{
    background:rgba(0,0,0,0.25); border:2px solid var(--ccm-yellow);
    border-radius:15px; padding:20px; flex: 0 0 250px; height:140px; 
    display:flex; flex-direction:column; align-items:center; justify-content:center;
    text-align:center; box-shadow:var(--card-shadow); transition:all var(--transition-speed);
    backdrop-filter: blur(5px);
}
.card:hover{ transform:translateY(-8px); background:rgba(1,79,43,0.85); }
.card h2{font-size:3em;margin:0;color:var(--ccm-yellow);}

.form-section{
    background: rgba(0,0,0,0.25); padding:30px; border-radius:15px;
    border:2px solid var(--ccm-yellow); max-width:900px; margin:0 auto;
    display: grid; grid-template-columns: repeat(2, 1fr); gap: 20px;
    backdrop-filter: blur(5px);
}
.input-container{position:relative;}
.input-container input, .input-container select{
    width:100%; padding:15px 45px 15px 15px; border:2px solid var(--ccm-yellow);
    border-radius:8px; background:rgba(255,255,255,0.05); color:white; font-size:16px;
}

/* HII SEHEMU INAFANYA PLACEHOLDERS KUWA MEUPE */
.input-container input::placeholder {
    color: white !important;
    opacity: 1; /* Inahakikisha rangi haijififishi */
}

.input-container i{position:absolute; top:50%; transform:translateY(-50%); right:15px; color:var(--ccm-yellow);}

button.submit-btn{
    grid-column: 1 / -1; background: var(--ccm-yellow); color: var(--ccm-dark);
    border:none; padding:15px; border-radius:8px; cursor:pointer; font-weight:bold; font-size:1.1em;
}

.table-container{ overflow-x:auto; margin-top:20px; border:2px solid var(--ccm-yellow); border-radius:8px; }
table{ width:100%; border-collapse:collapse; min-width:1500px; }
th,td{ padding:12px; text-align:left; border-bottom:1px solid rgba(255,255,255,0.2); white-space: nowrap; }
th{ background:linear-gradient(90deg,var(--ccm-green),var(--ccm-light-green)); color:var(--ccm-yellow); }

.tab{display:none;}
#dashboard-tab{display:block;}
</style>
</head>
<body>
<aside class="sidebar" id="sidebar">
    <div class="sidebar-header">Mfumo wa Wanachama</div>
    <nav>
        <button onclick="showTab('dashboard')"><i class="fas fa-chart-line"></i> Dashboard</button>
        <button onclick="showTab('register')"><i class="fas fa-user-plus"></i> Sajili Mwanachama</button>
        <button onclick="showTab('records')"><i class="fas fa-table"></i> Kumbukumbu</button>
    </nav>
</aside>

<header class="topbar">
    <i class="fas fa-bars menu-icon" onclick="toggleSidebar()"></i>
    <div class="user-info">
        <i class="fas fa-user-circle"></i> <span id="username-display">Jina La Kiongozi</span>
    </div>
</header>

<main class="main" id="main-content">
    <section id="dashboard-tab" class="tab">
        <h1 class="section-header">Dashboard ya Wanachama</h1>
        <div id="summary-cards">
            <div class="card"><h2 id="count-total">0</h2><p>Jumla ya Wanachama</p></div>
            <div class="card"><h2 id="count-male">0</h2><p>Wanaume</p></div>
            <div class="card"><h2 id="count-female">0</h2><p>Wanawake</p></div>
        </div>
        <div style="max-width:350px; border:2px solid var(--ccm-yellow); border-radius:8px;">
            <table id="year-summary-table" style="min-width:100%">
                <thead style="background:var(--ccm-dark)"><tr><th>Mwaka</th><th>Idadi</th></tr></thead>
                <tbody></tbody>
            </table>
        </div>
    </section>

    <section id="register-tab" class="tab">
        <h1 class="section-header">Sajili Mwanachama Mpya</h1>
        <form class="form-section" id="register-form" onsubmit="return false;">
            <div class="input-container"><input type="text" id="member-name" placeholder="Jina Kamili" required><i class="fas fa-user"></i></div>
            <div class="input-container"><input type="text" id="member-id" placeholder="Namba ya Uanachama" required><i class="fas fa-id-card"></i></div>
            <div class="input-container"><input type="email" id="member-email" placeholder="Barua Pepe" required><i class="fas fa-envelope"></i></div>
            <div class="input-container"><input type="text" id="member-phone" placeholder="Namba ya Simu" required><i class="fas fa-phone"></i></div>
            <div class="input-container">
                <select id="member-gender" required>
                    <option value="" disabled selected>Chagua Jinsia</option>
                    <option value="Me">Me</option><option value="Ke">Ke</option>
                </select><i class="fas fa-venus-mars"></i>
            </div>
            <div class="input-container">
                <select id="member-year" required>
                    <option value="" disabled selected>Mwaka wa Masomo</option>
                    <option value="1">Mwaka wa 1</option><option value="2">Mwaka wa 2</option><option value="3">Mwaka wa 3</option><option value="4">Mwaka wa 4</option><option value="5">Mwaka wa 5</option>
                </select><i class="fas fa-calendar-alt"></i>
            </div>
            <div class="input-container"><input type="text" id="member-block" placeholder="Block Namba" required><i class="fas fa-building"></i></div>
            <div class="input-container"><input type="text" id="member-room" placeholder="Room Namba" required><i class="fas fa-door-open"></i></div>
            <div class="input-container"><input type="text" id="member-card-no" placeholder="Card Namba" required><i class="fas fa-credit-card"></i></div>
            <div class="input-container">
                <select id="member-branch" required onchange="updatePrograms()">
                    <option value="" disabled selected>Chagua Tawi</option>
                    <option value="cive">cive</option><option value="chss">chss</option><option value="ids and ci">ids and ci</option><option value="cobe & sols">cobe & sols</option><option value="cnms">cnms</option><option value="coed">coed</option><option value="tiba">tiba</option>
                </select><i class="fas fa-leaf"></i>
            </div>
            <div class="input-container" style="grid-column: 1 / -1;">
                <select id="member-program" required><option value="" disabled selected>Chagua Degree Programme</option></select>
                <i class="fas fa-graduation-cap"></i>
            </div>
            <button type="button" id="submit-btn" class="submit-btn" onclick="registerMember()">Sajili Mwanachama</button>
        </form>
    </section>

    <section id="records-tab" class="tab">
        <h1 class="section-header">Kumbukumbu</h1>
        <div class="table-container">
            <table id="members-table">
                <thead><tr><th>Jina</th><th>Email</th><th>Simu</th><th>ID</th><th>Jinsia</th><th>Mwaka</th><th>Block</th><th>Room</th><th>Card</th><th>Tawi</th><th>Program</th></tr></thead>
                <tbody></tbody>
            </table>
        </div>
    </section>
</main>

<script>
const SUPABASE_URL = "https://pnpjfaalcvetdjbcuadj.supabase.co";
const SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InBucGpmYWFsY3ZldGRqYmN1YWRqIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjMyMjM5NTYsImV4cCI6MjA3ODc5OTk1Nn0.5AmOhm_ATsZTX1Vkg5_XHKEytVVpBsGCfATM4dqWlOo";
const sb = supabase.createClient(SUPABASE_URL, SUPABASE_KEY);

const programmesByBranch = {
    "cive": ["CSDFE","BIS","MSCISA","MTA","IS","SE","CNISE","MSCIT","TE","CS","DCEBE","IDIT","CE","ITBA","DET","DIPCSDF","MSCCS","DICT","MSCTE","PGDIT"],
    "cobe & sols": ["MSCAC$FIN","BBA","BAEC","MBAFT","BCOMIB","BCOMPLM","BAES","BCOMMKT","BCOMAS","BCOMIM","BAEEP","MAEC","BCOMTHM","BECOMRM","BAEST","BECOMENTR","MBAEVENING"],
    "coed": ["EDU General","Special Needs","Early Childhood"],
    "cnms": ["EDU","ACTUARIAL","BIOLOGY","CHEM","AAQ","STAT","MSCANALLY","MATH","PHY","BB","DFS","MATH$STAT","MSCBDC","DFMNC","APHY","MSCPHY","MSCSTAT","MSCMATH"],
    "chss": ["General Arts","Language Studies","History"],
    "ids and ci": ["IDS General Programme","CI Studies"],
    "tiba": ["MD","Nursing","Pharmacy"]
};

let members = [];

function toggleSidebar(){ document.getElementById('sidebar').classList.toggle('show'); document.getElementById('main-content').classList.toggle('shift'); }
function showTab(tab){
    document.querySelectorAll('.tab').forEach(t=>t.style.display='none');
    document.getElementById(tab+'-tab').style.display='block';
    if(tab==='dashboard') updateDashboard();
    if(tab==='records') updateMembersTable();
}

function updatePrograms() {
    const branch = document.getElementById('member-branch').value;
    const programSelect = document.getElementById('member-program');
    programSelect.innerHTML = '<option value="" disabled selected>Chagua Degree Programme</option>';
    if(programmesByBranch[branch]) {
        programmesByBranch[branch].forEach(p => {
            let opt = document.createElement('option'); opt.value = p; opt.textContent = p; programSelect.appendChild(opt);
        });
    }
}

async function loadMembersFromDB(){
    const { data, error } = await sb.from('members').select('*').order('created_at', { ascending: false });
    if (!error) { members = data; updateDashboard(); updateMembersTable(); }
}

async function registerMember(){
    const idVal = document.getElementById('member-id').value.trim();
    const btn = document.getElementById('submit-btn');
    btn.disabled = true;

    const { data: existing } = await sb.from('members').select('admission_number').eq('admission_number', idVal).maybeSingle();
    if (existing) { alert("mwanachama amekwisha sajiliwa"); btn.disabled = false; return; }

    const payload = {
        full_name: document.getElementById('member-name').value,
        admission_number: idVal,
        email: document.getElementById('member-email').value,
        phone: document.getElementById('member-phone').value,
        gender: document.getElementById('member-gender').value,
        study_year: parseInt(document.getElementById('member-year').value),
        block: document.getElementById('member-block').value,
        room: document.getElementById('member-room').value,
        card_number: document.getElementById('member-card-no').value,
        branch: document.getElementById('member-branch').value,
        degree_program: document.getElementById('member-program').value
    };

    const { error } = await sb.from('members').insert([payload]);
    if (!error) { alert('Mwanachama amesajiliwa!'); document.getElementById('register-form').reset(); loadMembersFromDB(); }
    btn.disabled = false;
}

function updateMembersTable(){
    const tbody = document.querySelector('#members-table tbody');
    tbody.innerHTML = members.map(m => `<tr><td>${m.full_name}</td><td>${m.email}</td><td>${m.phone}</td><td>${m.admission_number}</td><td>${m.gender}</td><td>${m.study_year}</td><td>${m.block}</td><td>${m.room}</td><td>${m.card_number}</td><td>${m.branch}</td><td>${m.degree_program}</td></tr>`).join('');
}

function updateDashboard(){
    document.getElementById('count-total').textContent = members.length;
    document.getElementById('count-male').textContent = members.filter(m=>m.gender==='Me').length;
    document.getElementById('count-female').textContent = members.filter(m=>m.gender==='Ke').length;
    const yBody = document.querySelector('#year-summary-table tbody');
    yBody.innerHTML = '';
    for(let i=1; i<=5; i++) {
        const count = members.filter(m => m.study_year == i).length;
        yBody.innerHTML += `<tr><td>Mwaka wa ${i}</td><td>${count}</td></tr>`;
    }
}
loadMembersFromDB();
</script>
</body>
</html>
"""

components.html(html_code, height=1200, scrolling=True)
