# ====================================================
# Crypto Ambassador Console - Final Clean Python Version
# ====================================================

import streamlit as st
import sqlite3
import subprocess
import os

# -----------------------------
# Database Setup
# -----------------------------
DB_FILE = "ambassador.db"

def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS clients (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT,
                    email TEXT,
                    language TEXT,
                    status TEXT,
                    notes TEXT
                )''')
    c.execute('''CREATE TABLE IF NOT EXISTS referrals (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    client_id INTEGER,
                    referred_name TEXT,
                    commission REAL,
                    FOREIGN KEY(client_id) REFERENCES clients(id)
                )''')
    conn.commit()
    conn.close()

init_db()

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.title("Crypto Ambassador Console")
menu = st.sidebar.radio("Menu", ["Clients", "Referrals", "Consultations", "Marketing Orders", "Reports", "Settings"])

# -----------------------------
# Clients Section
# -----------------------------
if menu == "Clients":
    st.header("Clients")
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    
    # Add client
    with st.form("Add Client"):
        st.subheader("Add New Client")
        name = st.text_input("Name")
        email = st.text_input("Email")
        language = st.selectbox("Language", ["English", "Hindi", "Urdu"])
        status = st.selectbox("Status", ["Active", "Inactive"])
        notes = st.text_area("Notes")
        submitted = st.form_submit_button("Add Client")
        if submitted:
            c.execute("INSERT INTO clients (name,email,language,status,notes) VALUES (?,?,?,?,?)",
                      (name,email,language,status,notes))
            conn.commit()
            st.success(f"Client {name} added successfully!")

    # View clients
    st.subheader("All Clients")
    c.execute("SELECT * FROM clients")
    data = c.fetchall()
    for row in data:
        st.write(row)
    
    conn.close()

# -----------------------------
# Referrals Section
# -----------------------------
elif menu == "Referrals":
    st.header("Referrals")
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    
    with st.form("Add Referral"):
        st.subheader("Add New Referral")
        client_id = st.number_input("Client ID", min_value=1, step=1)
        referred_name = st.text_input("Referred Person Name")
        commission = st.number_input("Commission Amount ($)")
        submitted = st.form_submit_button("Add Referral")
        if submitted:
            c.execute("INSERT INTO referrals (client_id,referred_name,commission) VALUES (?,?,?)",
                      (client_id,referred_name,commission))
            conn.commit()
            st.success("Referral added successfully!")
    
    st.subheader("All Referrals")
    c.execute("SELECT * FROM referrals")
    data = c.fetchall()
    for row in data:
        st.write(row)
    
    conn.close()

# -----------------------------
# Consultations Section
# -----------------------------
elif menu == "Consultations":
    st.header("Consultations")
    st.info("You can conduct Zoom/office consultations here.")
    zoom_link = st.text_input("Zoom Link")
    duration = st.number_input("Duration (minutes)", min_value=10, max_value=180)
    st.button("Start Consultation")

# -----------------------------
# Marketing Orders Section
# -----------------------------
elif menu == "Marketing Orders":
    st.header("Marketing Orders")
    st.info("Order flyers, posters, and company mugs here.")
    item = st.text_input("Item Name")
    quantity = st.number_input("Quantity", min_value=1)
    cost = st.number_input("Total Cost ($)")
    st.button("Place Order")

# -----------------------------
# Reports Section
# -----------------------------
elif menu == "Reports":
    st.header("Reports")
    st.info("Export CSV reports")
    st.button("Export Clients CSV")
    st.button("Export Referrals CSV")

# -----------------------------
# Settings Section
# -----------------------------
elif menu == "Settings":
    st.header("Settings")
    st.info("Configure default paths and languages here.")
    
    # -----------------------------
    # Example: Running another Python script safely
    # -----------------------------
    st.subheader("Run Script")
    # Commented out VBA style line:
    # ' Open Change Log
    pythonExe = r"C:\Users\Shaharyar Gujjar\AppData\Local\Programs\Python\Python311\python.exe"
    scriptPath = r"C:\Users\Shaharyar Gujjar\Desktop\Medicine\budget_mapping_tool.py"
    budgetFile = r"C:\Users\Shaharyar Gujjar\Desktop\Medicine\budget.xlsx"
    country = "Pakistan"
    
    if st.button("Run Budget Script"):
        cmd = f'"{pythonExe}" "{scriptPath}" "{budgetFile}" "{country}"'
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, shell=True)
            st.subheader("Output")
            st.code(result.stdout)
            if result.stderr:
                st.subheader("Errors")
                st.code(result.stderr)
        except Exception as e:
            st.error(f"Error running script: {str(e)}")
