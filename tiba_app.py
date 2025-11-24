# snph_smd_app.py
import streamlit as st
from supabase import create_client
import pandas as pd
from datetime import datetime

# ---------------------------------------------
# SUPABASE CONFIG
# ---------------------------------------------
SUPABASE_URL = "https://pnpjfaalcvetdjbcuadj.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InBucGpmYWFsY3ZldGRqYmN1YWRqIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjMyMjM5NTYsImV4cCI6MjA3ODc5OTk1Nn0.5AmOhm_ATsZTX1Vkg5_XHKEytVVpBsGCfATM4dqWlOo"

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

# ---------------------------------------------
# DEGREE PROGRAMMES (unique, alphabetically sorted)
# ---------------------------------------------
DEGREE_PROGRAMMES = [
    "BSN",
    "CNDBP",
    "CNDBSN",
    "DMLS",
    "DNS",
    "DP",
    "DPMSCPH",
    "HIS",
    "MD",
    "MMEDINTMED",
    "MMEDMICRO",
    "MMEDOBGY",
    "MMEDPAEDCH",
    "MMEDPSYCH",
    "MMEDSURGERY",
    "MPPS",
    "MSCPHEPIDEMIOLOGY",
    "MSCPHNUTRITION",
]

# ---------------------------------------------
# DB helper functions (tiba_users / tiba_students)
# ---------------------------------------------
def login(username: str, password: str):
    try:
        res = (
            supabase.table("tiba_users")
            .select("*")
            .eq("username", username)
            .eq("password_hash", password)
            .limit(1)
            .execute()
        )
        if res.data and len(res.data) > 0:
            return res.data[0]
        return None
    except Exception as e:
        print("Login error:", e)
        return None


def insert_student(data: dict):
    try:
        return supabase.table("tiba_students").insert(data).execute()
    except Exception as e:
        print("Insert student error:", e)
        raise


def get_students() -> pd.DataFrame:
    try:
        res = supabase.table("tiba_students").select("*").order("id", desc=True).execute()
        rows = res.data or []
        return pd.DataFrame(rows)
    except Exception as e:
        print("Get students error:", e)
        return pd.DataFrame([])


def update_student(student_id, updates: dict):
    try:
        return supabase.table("tiba_students").update(updates).eq("id", student_id).execute()
    except Exception as e:
        print("Update error:", e)
        return None


def delete_student(student_id):
    try:
        return supabase.table("tiba_students").delete().eq("id", student_id).execute()
    except Exception as e:
        print("Delete error:", e)
        return None


# ---------------------------------------------
# STREAMLIT CONFIG & THEME
# ---------------------------------------------
st.set_page_config(page_title="SNPH & SMD Registration System", layout="wide")

st.markdown(
    """
    <style>
      .stApp { background-color: black !important; }
      h1, h2, h3, h4 { color: #ffea00 !important; }
      label, .stTextInput label, .stSelectbox label { color: white !important; font-weight: 600; }
      /* Inputs: white background, black text */
      .stTextInput>div>div>input, .stNumberInput>div>div>input, .stSelectbox>div>div {
        background-color: white !important;
        color: black !important;
        border: 2px solid #ffea00 !important;
        border-radius: 6px;
      }
      /* Buttons */
      div.stButton>button {
        background-color: #ffea00 !important;
        color: black !important;
        font-weight: bold;
        border-radius: 8px;
      }
      /* Row separators (narrow yellow line) */
      .snph-row-sep { border-bottom:1px solid #ffdf5a; padding:6px 0; color: white; }
      .snph-header-sep { border-bottom:2px solid #ffdf5a; padding-bottom:6px; font-weight:700; color:#ffea00 }
      .snph-card { background:#111; padding:12px; border:2px solid #ffea00; border-radius:8px; margin-top:8px; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------
# AUTHENTICATION (login)
# ---------------------------------------------
if "user" not in st.session_state:
    st.session_state.user = None

if not st.session_state.user:
    st.markdown("<h1 style='text-align:center;color:#ffea00;'>SNPH & SMD Registration System</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center;color:white;font-size:18px;'>Please login to continue</p>", unsafe_allow_html=True)

    c1, c2, c3 = st.columns([1, 2, 1])
    with c2:
        username = st.text_input("Username", key="login_username")
        password = st.text_input("Password", type="password", key="login_password")
        if st.button("Login", key="login_btn"):
            user = login(username.strip(), password)
            if user:
                st.session_state.user = user
                st.success("Login success!")
                st.session_state.students_cache = None
                st.rerun()
            else:
                st.error("Wrong username or password")
    st.stop()

# ---------------------------------------------
# MAIN UI AFTER LOGIN
# ---------------------------------------------
st.markdown("<h1 style='color:#ffea00;text-align:center;'>SNPH & SMD Student Registration</h1>", unsafe_allow_html=True)

tab_register, tab_records = st.tabs(["➕ Register Student", "📋 Student Records"])

# ---------------------------------------------
# TAB: Register Student
# ---------------------------------------------
with tab_register:
    st.markdown("<h3 style='color:#ffea00;'>Register Student</h3>", unsafe_allow_html=True)

    # unique keys to avoid duplicate-widget-id errors
    name = st.text_input("Full Name", key="reg_full_name")
    course = st.selectbox("Degree Programme", [""] + DEGREE_PROGRAMMES, key="reg_course")
    years = st.number_input("Years of Study", min_value=1, max_value=6, value=3, key="reg_years")
    block = st.text_input("Block", key="reg_block")

    electronic_card = st.text_input("Electronic Card Number (optional)", key="reg_electronic")
    gamba_card = st.text_input("Gamba Card Number (optional)", key="reg_gamba")

    gender = st.selectbox("Gender", ["", "Male", "Female"], key="reg_gender")
    room = st.text_input("Room Number", key="reg_room")
    phone = st.text_input("Phone Number", key="reg_phone")

    if st.button("Register Student", key="register_btn"):
        if not name.strip() or not course or not gender:
            st.error("Please fill required fields: Full Name, Degree Programme, Gender.")
        else:
            payload = {
                "full_name": name.strip(),
                "course": course,
                "years_of_study": int(years),
                "block": block.strip() if block else None,
                # store optional as None if empty
                "electronic_card": electronic_card.strip() if electronic_card else None,
                "gamba_card": gamba_card.strip() if gamba_card else None,
                "gender": gender,
                "room": room.strip() if room else None,
                "phone_number": phone.strip() if phone else None,
                "created_at": datetime.utcnow().isoformat()
            }
            try:
                insert_student(payload)
                st.success("Student registered successfully!")
                st.session_state.students_cache = None
                st.rerun()
            except Exception as e:
                st.error("Failed to register student. Check server logs.")
                print("Insert error:", e)

# ---------------------------------------------
# TAB: Student Records (search, pagination, download, edit, delete)
# ---------------------------------------------
with tab_records:
    st.markdown("<h3 style='color:#ffea00;'>Registered Students</h3>", unsafe_allow_html=True)

    # Fetch and cache students dataframe
    if "students_cache" not in st.session_state or st.session_state.students_cache is None:
        df = get_students()
        st.session_state.students_cache = df
    else:
        df = st.session_state.students_cache

    # if empty show message and metrics zero
    if df is None or df.empty:
        st.info("No students registered yet.")
        c1, c2, c3 = st.columns(3)
        c1.metric("Total Students", 0)
        c2.metric("Male", 0)
        c3.metric("Female", 0)
        st.markdown("**Year breakdown:** Year1: 0 | Year2: 0 | Year3: 0 | Year4: 0 | Year5: 0")
    else:
        # ensure columns exist
        df_columns = set(df.columns)

        # counts
        total = len(df)
        male = int((df["gender"].astype(str).str.lower() == "male").sum()) if "gender" in df_columns else 0
        female = int((df["gender"].astype(str).str.lower() == "female").sum()) if "gender" in df_columns else 0

        # year breakdown
        years_counts = {}
        for y in range(1, 6):
            if "years_of_study" in df_columns:
                years_counts[y] = int((df["years_of_study"] == y).sum())
            else:
                years_counts[y] = 0

        c1, c2, c3 = st.columns(3)
        c1.metric("Total Students", total)
        c2.metric("Male", male)
        c3.metric("Female", female)

        st.markdown("**Year breakdown:** " + " | ".join([f"Year{y}: {years_counts[y]}" for y in range(1, 6)]))

        # Search
        search = st.text_input("Search by name / course / phone", key="search_box")
        filtered = df.copy()
        if search and search.strip():
            q = search.strip().lower()
            filtered = filtered[filtered.apply(lambda r: (
                q in str(r.get("full_name", "")).lower() or
                q in str(r.get("course", "")).lower() or
                q in str(r.get("phone_number", "")).lower()
            ), axis=1)]

        # Pagination controls
        rows_per_page = st.selectbox("Rows per page", [5, 10, 15, 25], index=1, key="rows_per_page_snph")
        total_pages = max(1, (len(filtered) + rows_per_page - 1) // rows_per_page)
        page = st.number_input("Page", min_value=1, max_value=total_pages, value=1, step=1, key="page_num_snph")
        start = (page - 1) * rows_per_page
        end = start + rows_per_page
        page_df = filtered.iloc[start:end]

        # Download CSV - arrange columns
        preferred_order = [
            "id", "full_name", "course", "years_of_study", "block",
            "electronic_card", "gamba_card", "gender", "room", "phone_number", "created_at"
        ]
        cols = [c for c in preferred_order if c in df.columns] + [c for c in df.columns if c not in preferred_order]
        csv_df = df[cols] if not df.empty else df
        ts = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
        filename = f"snph_students_export_{ts}.csv"
        csv_bytes = csv_df.to_csv(index=False).encode("utf-8")
        st.download_button("Download CSV", data=csv_bytes, file_name=filename, mime="text/csv", key="download_snph")

        st.write("")  # spacer

        # Header row
        header_cols = st.columns([3, 2, 1, 1, 2, 2, 1, 1, 2, 2, 1])
        headers = ["Full Name", "Course", "Years", "Block", "Electronic Card", "Gamba Card", "Gender", "Room", "Phone", "Registered At", "Actions"]
        for col_obj, h in zip(header_cols, headers):
            col_obj.markdown(f"<div class='snph-header-sep'>{h}</div>", unsafe_allow_html=True)

        # Rows loop - using page_df
        for _, r in page_df.reset_index(drop=True).iterrows():
            # safe getters
            student_id = r.get("id", "")
            full_name = r.get("full_name", "")
            course = r.get("course", "")
            years_val = r.get("years_of_study", "")
            block = r.get("block", "")
            elec = r.get("electronic_card", "") if "electronic_card" in r.index else ""
            gamba = r.get("gamba_card", "") if "gamba_card" in r.index else ""
            gender = r.get("gender", "")
            room = r.get("room", "")
            phone = r.get("phone_number", "")
            created_at = r.get("created_at", "")

            row_cols = st.columns([3, 2, 1, 1, 2, 2, 1, 1, 2, 2, 1])

            row_cols[0].markdown(f"<div class='snph-row-sep'>{full_name}</div>", unsafe_allow_html=True)
            row_cols[1].markdown(f"<div class='snph-row-sep'>{course}</div>", unsafe_allow_html=True)
            row_cols[2].markdown(f"<div class='snph-row-sep'>{years_val}</div>", unsafe_allow_html=True)
            row_cols[3].markdown(f"<div class='snph-row-sep'>{block}</div>", unsafe_allow_html=True)
            row_cols[4].markdown(f"<div class='snph-row-sep'>{elec}</div>", unsafe_allow_html=True)
            row_cols[5].markdown(f"<div class='snph-row-sep'>{gamba}</div>", unsafe_allow_html=True)
            row_cols[6].markdown(f"<div class='snph-row-sep'>{gender}</div>", unsafe_allow_html=True)
            row_cols[7].markdown(f"<div class='snph-row-sep'>{room}</div>", unsafe_allow_html=True)
            row_cols[8].markdown(f"<div class='snph-row-sep'>{phone}</div>", unsafe_allow_html=True)
            row_cols[9].markdown(f"<div class='snph-row-sep'>{created_at}</div>", unsafe_allow_html=True)

            # Actions stacked nicely
            with row_cols[10]:
                if st.button("✏ Edit", key=f"edit_{student_id}"):
                    st.session_state.edit_id = student_id
                if st.button("🗑 Delete", key=f"del_{student_id}"):
                    delete_student(student_id)
                    st.success("Student deleted.")
                    st.session_state.students_cache = None
                    st.rerun()

            # Edit panel inline (unique widget keys)
            if "edit_id" in st.session_state and st.session_state.edit_id == student_id:
                st.markdown("<div class='snph-card'>", unsafe_allow_html=True)
                st.markdown(f"<h4 style='color:#ffea00'>Edit: {full_name}</h4>", unsafe_allow_html=True)

                new_name = st.text_input("Full Name", value=full_name, key=f"name_{student_id}")
                new_course = st.selectbox(
                    "Degree Programme",
                    [""] + DEGREE_PROGRAMMES,
                    index=(([""] + DEGREE_PROGRAMMES).index(course) if course in DEGREE_PROGRAMMES else 0),
                    key=f"course_{student_id}"
                )
                new_years = st.number_input(
                    "Years", min_value=1, max_value=6,
                    value=int(years_val) if (str(years_val).isdigit()) else 3,
                    key=f"years_{student_id}"
                )
                new_block = st.text_input("Block", value=block, key=f"block_{student_id}")
                new_elec = st.text_input("Electronic Card Number (optional)", value=elec, key=f"elec_{student_id}")
                new_gamba = st.text_input("Gamba Card Number (optional)", value=gamba, key=f"gamba_{student_id}")
                new_gender = st.selectbox(
                    "Gender", ["", "Male", "Female"],
                    index=(["", "Male", "Female"].index(gender) if gender in ["Male", "Female"] else 0),
                    key=f"gender_{student_id}"
                )
                new_room = st.text_input("Room Number", value=room, key=f"room_{student_id}")
                new_phone = st.text_input("Phone Number", value=phone, key=f"phone_{student_id}")

                s1, s2 = st.columns(2)
                if s1.button("Save Changes", key=f"save_{student_id}"):
                    updates = {
                        "full_name": new_name.strip(),
                        "course": new_course,
                        "years_of_study": int(new_years),
                        "block": new_block.strip() if new_block else None,
                        "electronic_card": new_elec.strip() if new_elec else None,
                        "gamba_card": new_gamba.strip() if new_gamba else None,
                        "gender": new_gender,
                        "room": new_room.strip() if new_room else None,
                        "phone_number": new_phone.strip() if new_phone else None,
                    }
                    update_student(student_id, updates)
                    st.success("Updated successfully.")
                    st.session_state.edit_id = None
                    st.session_state.students_cache = None
                    st.rerun()
                if s2.button("Cancel", key=f"cancel_{student_id}"):
                    st.session_state.edit_id = None
                    st.rerun()

                st.markdown("</div>", unsafe_allow_html=True)

# ---------------------------------------------
# Logout (global)
# ---------------------------------------------
if st.button("Logout", key="logout_btn"):
    st.session_state.user = None
    st.session_state.students_cache = None
    st.session_state.edit_id = None
    st.rerun()
