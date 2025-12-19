import streamlit as st
import streamlit.components.v1 as components

# 1. Config ya Streamlit
st.set_page_config(page_title="CCM Dashboard", layout="wide", initial_sidebar_state="collapsed")

# 2. CSS ya Streamlit kuficha UI za juu na kufanya iframe iwe kubwa
st.markdown("""
    <style>
        header {visibility: hidden;}
        footer {visibility: hidden;}
        #root > div:nth-child(1) > div > div > div > div > section > div {padding: 0;}
        .block-container { padding: 0rem; }
        iframe { display: block; width: 100vw; height: 100vh; border: none; }
    </style>
""", unsafe_allow_html=True)

# 3. HTML Code iliyoboreshwa (Responsive)
html_code = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>CCM Dashboard | Responsive</title>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.0/css/all.min.css"/>
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2/dist/umd/supabase.js"></script>

<style>
:root {
    --ccm-green: #014f2b;
    --ccm-light-green: #00a859;
    --ccm-yellow: #ffee32;
    --ccm-dark: #002f18;
    --transition-speed: 0.4s;
}

body {
    margin:0; font-family: 'Segoe UI', sans-serif;
    background: linear-gradient(160deg, #014f2b, #00a859, #002f18);
    background-size: 400% 400%;
    animation: gradientBG 15s ease infinite;
    color:white; min-height: 100vh;
}

@keyframes gradientBG { 0%{background-position:0% 50%} 50%{background-position:100% 50%} 100%{background-position:0% 50%} }

*{box-sizing:border-box;}

/* SIDEBAR RESPONSIVE */
.sidebar {
    width:260px; background:rgba(0, 47, 24, 0.98);
    position:fixed; height:100%; left:-260px;
    transition: left var(--transition-speed) ease;
    z-index:1001; box-shadow:5px 0 15px rgba(0,0,0,0.5);
    padding-top: 60px;
}
.sidebar.show { left: 0; }

.sidebar-header { color: var(--ccm-yellow); text-align: center; font-size: 1.4em; font-weight: bold; margin-bottom: 20px; }

.sidebar nav button {
    background:none; border:none; color:white; padding:15px 25px;
    width:100%; text-align:left; font-size:16px; cursor:pointer;
    display:flex; align-items:center; gap:15px; transition: 0.3s;
}
.sidebar nav button:hover { background: var(--ccm-yellow); color: var(--ccm-dark); font-weight:bold; }

/* TOPBAR */
.topbar {
    width:100%; position:fixed; top:0; left:0; z-index:1000;
    display:flex; justify-content:space-between; align-items:center;
    background:rgba(0,0,0,0.4); padding:10px 20px; backdrop-filter: blur(10px);
    box-shadow: 0 2px 10px rgba(0,0,0,0.3);
}

.main {
    padding: 80px 20px 40px 20px;
    transition: margin-left var(--transition-speed);
}
.main.shift { margin-left: 260px; }

/* DASHBOARD CARDS */
#summary-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 15px; margin-bottom: 30px; }
.card {
    background:rgba(0,0,0,0.25); border:2px solid var(--ccm-yellow);
    border-radius:15px; padding:20px; text-align:center;
    backdrop-filter: blur(5px); transition: 0.3s;
}
.card:hover { transform: translateY(-5px); }
.card h2 { font-size: 2.5em; margin: 0; color: var(--ccm-yellow); }

/* FORM SECTION RESPONSIVE */
.form-section {
    background: rgba(0,0,0,0.25); padding: 30px; border-radius: 15px;
    border: 2px solid var(--ccm-yellow); max-width: 900px; margin: 0 auto;
    display: grid; grid-template-columns: repeat(2, 1fr); gap: 20px;
    backdrop-filter: blur(5px);
}

@media (max-width: 768px) {
    .form-section { grid-template-columns: 1fr; padding: 20px; }
    .main.shift { margin-left: 0; }
    .sidebar { width: 80%; } /* Sidebar inakuwa pana zaidi kwenye simu */
}

.input-container { position: relative; }
.input-container input, .input-container select {
    width: 100%; padding: 12px 40px 12px 12px; border: 1px solid var(--ccm-yellow);
    border-radius: 8px; background: rgba(255,255,255,0.1); color: white;
}
.input-container i { position: absolute; right: 15px; top: 50%; transform: translateY(-50%); color: var(--ccm-yellow); }
.input-container input::placeholder { color: #eee !important; opacity: 1; }

.submit-btn {
    grid-column: 1 / -1; background: var(--ccm-yellow); color: var(--ccm-dark);
    border: none; padding: 15px; border-radius: 8px; font-weight: bold; cursor: pointer; font-size: 1em;
}

/* TABLE CONTAINER */
.table-container { overflow-x: auto; margin-top: 20px; border: 1px solid var(--ccm-yellow); border-radius: 8px; }
table { width: 100%; border-collapse: collapse; min-width: 800px; }
th, td { padding: 12px; text-align: left; border-bottom: 1px solid rgba(255,255,255,0.1); white-space: nowrap; }
th { background: var(--ccm-dark); color: var(--ccm-yellow); }

.tab { display: none; }
#dashboard-tab { display: block; }
</style>
</head>
<body>

<aside class="sidebar" id="sidebar">
    <div class="sidebar-header">Mfumo wa CCM</div>
    <nav>
        <button onclick="showTab('dashboard')"><i class="fas fa-chart-pie"></i> Dashboard</button>
        <button onclick="showTab('register')"><i class="fas fa-user-plus"></i> Sajili Mwanachama</button>
        <button onclick="showTab('records')"><i class="fas fa-database"></i> Kumbukumbu</button>
    </nav>
</aside>

<header class="topbar">
    <i class="fas fa-bars" style="font-size: 24px; cursor: pointer;" onclick="toggleSidebar()"></i>
    <div style="font-weight: bold;"><i class="fas fa-user-circle"></i> Kiongozi</div>
</header>

<main class="main" id="main-content">
    <section id="dashboard-tab" class="tab">
        <h1 style="border-bottom: 2px solid var(--ccm-yellow); padding-bottom: 10px;">Dashboard</h1>
        <div id="summary-cards">
            <div class="card"><h2 id="count-total">0</h2><p>Wanachama</p></div>
            <div class="card"><h2 id="count-male">0</h2><p>Wanaume</p></div>
            <div class="card"><h2 id="count-female">0</h2><p>Wanawake</p></div>
        </div>
    </section>

    <section id="register-tab" class="tab">
        <h1 style="text-align: center;">Sajili Mwanachama</h1>
        <form class="form-section" id="register-form" onsubmit="return false;">
            <div class="input-container"><input type="text" id="member-name" placeholder="Jina Kamili" required><i class="fas fa-user"></i></div>
            <div class="input-container"><input type="text" id="member-id" placeholder="Namba ya Kitambulisho" required><i class="fas fa-id-card"></i></div>
            <div class="input-container">
                <select id="member-gender" required>
                    <option value="" disabled selected>Jinsia</option>
                    <option value="Me">Me</option><option value="Ke">Ke</option>
                </select><i class="fas fa-venus-mars"></i>
            </div>
            <div class="input-container">
                <select id="member-branch" required onchange="updatePrograms()">
                    <option value="" disabled selected>Chagua Tawi</option>
                    <option value="cive">CIVE</option><option value="chss">CHSS</option><option value="tiba">TIBA</option>
                </select><i class="fas fa-building"></i>
            </div>
            <div class="input-container" style="grid-column: 1 / -1;">
                <select id="member-program" required><option value="" disabled selected>Degree Programme</option></select>
                <i class="fas fa-graduation-cap"></i>
            </div>
            <button type="button" id="submit-btn" class="submit-btn" onclick="registerMember()">Sajili Sasa</button>
        </form>
    </section>

    <section id="records-tab" class="tab">
        <h1>Orodha ya Wanachama</h1>
        <div class="table-container">
            <table id="members-table">
                <thead><tr><th>Jina</th><th>ID</th><th>Jinsia</th><th>Tawi</th><th>Program</th></tr></thead>
                <tbody></tbody>
            </table>
        </div>
    </section>
</main>

<script>
// --- LOGIC YA SUPABASE (IMEBAKI KAMA ILIVYOKUWA) ---
const SUPABASE_URL = "https://pnpjfaalcvetdjbcuadj.supabase.co";
const SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InBucGpmYWFsY3ZldGRqYmN1YWRqIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjMyMjM5NTYsImV4cCI6MjA3ODc5OTk1Nn0.5AmOhm_ATsZTX1Vkg5_XHKEytVVpBsGCfATM4dqWlOo";
const sb = supabase.createClient(SUPABASE_URL, SUPABASE_KEY);

const programmesByBranch = {
    "cive": ["CSDFE","BIS","IS","SE","TE","CS","ITBA","DET","DICT"],
    "chss": ["General Arts","Language Studies","History"],
    "tiba": ["MD","Nursing","Pharmacy"]
};

let members = [];

// --- LOGIC YA SIDEBAR NA TABS ---
function toggleSidebar(){
    document.getElementById('sidebar').classList.toggle('show');
    if(window.innerWidth > 768) {
        document.getElementById('main-content').classList.toggle('shift');
    }
}

function showTab(tabName) {
    document.querySelectorAll('.tab').forEach(t => t.style.display = 'none');
    document.getElementById(tabName + '-tab').style.display = 'block';

    // LOGIC: Ikiwa ni tab ya 'register', ondoa sidebar ili kutoa nafasi
    const sidebar = document.getElementById('sidebar');
    const main = document.getElementById('main-content');
    
    sidebar.classList.remove('show');
    main.classList.remove('shift');

    if(tabName==='dashboard') updateDashboard();
    if(tabName==='records') updateMembersTable();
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
    if (!error) { members = data; updateDashboard(); }
}

async function registerMember(){
    const btn = document.getElementById('submit-btn');
    btn.disabled = true;
    btn.textContent = "Inatuma...";
    
    const payload = {
        full_name: document.getElementById('member-name').value,
        admission_number: document.getElementById('member-id').value,
        gender: document.getElementById('member-gender').value,
        branch: document.getElementById('member-branch').value,
        degree_program: document.getElementById('member-program').value
    };

    const { error } = await sb.from('members').insert([payload]);
    if (!error) { 
        alert('Mwanachama amesajiliwa!'); 
        document.getElementById('register-form').reset(); 
        loadMembersFromDB(); 
        showTab('dashboard'); // Rudi dashboard baada ya kusajili
    } else {
        alert('Hitilafu: ' + error.message);
    }
    btn.disabled = false;
    btn.textContent = "Sajili Sasa";
}

function updateDashboard(){
    document.getElementById('count-total').textContent = members.length;
    document.getElementById('count-male').textContent = members.filter(m=>m.gender==='Me').length;
    document.getElementById('count-female').textContent = members.filter(m=>m.gender==='Ke').length;
}

function updateMembersTable(){
    const tbody = document.querySelector('#members-table tbody');
    tbody.innerHTML = members.map(m => `<tr><td>${m.full_name}</td><td>${m.admission_number}</td><td>${m.gender}</td><td>${m.branch}</td><td>${m.degree_program}</td></tr>`).join('');
}

loadMembersFromDB();
</script>
</body>
</html>
"""

components.html(html_code, height=1200, scrolling=True)
