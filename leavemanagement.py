import streamlit as st
import pandas as pd
from datetime import date
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

st.set_page_config(page_title="MakeMarket Leave", layout="wide", page_icon="📅")

# ====================== DATA ======================
if 'employees' not in st.session_state:
    st.session_state.employees = [
        {"id": 1, "name": "Vijay Arumugam", "email": "vijay@makemarket.com", "role": "Manager", "manager": "Self", "location": "Chennai", "leave_balance": 32, "status": "Active"},
        {"id": 2, "name": "Manoj Kumar", "email": "manoj@makemarket.com", "role": "Manager", "manager": "Self", "location": "Chennai", "leave_balance": 28, "status": "Active"},
        {"id": 3, "name": "Thiru Murugan", "email": "thiru@makemarket.com", "role": "Manager", "manager": "Self", "location": "Chennai", "leave_balance": 25, "status": "Active"},
        {"id": 4, "name": "Dharaneetharan", "email": "dharaneetharan@makemarket.com", "role": "Manager", "manager": "Self", "location": "Chennai", "leave_balance": 30, "status": "Active"},
        {"id": 5, "name": "Priya Sharma", "email": "priya@makemarket.com", "role": "Employee", "manager": "Vijay Arumugam", "location": "Chennai", "leave_balance": 22, "status": "Active"},
        {"id": 6, "name": "Rahul Singh", "email": "rahul@makemarket.com", "role": "Employee", "manager": "Manoj Kumar", "location": "Bangalore", "leave_balance": 18, "status": "Active"},
        {"id": 7, "name": "Sneha Patel", "email": "sneha@makemarket.com", "role": "Employee", "manager": "Thiru Murugan", "location": "Hyderabad", "leave_balance": 24, "status": "Active"},
        {"id": 8, "name": "Karthik Raj", "email": "karthik@makemarket.com", "role": "Employee", "manager": "Dharaneetharan", "location": "Chennai", "leave_balance": 20, "status": "Active"},
        {"id": 9, "name": "Ananya Iyer", "email": "ananya@makemarket.com", "role": "Employee", "manager": "Vijay Arumugam", "location": "Chennai", "leave_balance": 26, "status": "Active"},
        {"id": 10, "name": "Ravi Kumar", "email": "ravi@makemarket.com", "role": "Employee", "manager": "Manoj Kumar", "location": "Bangalore", "leave_balance": 19, "status": "Active"},
    ]
    st.session_state.leaves = []
    st.session_state.holidays = ["26 Jun 2026 - Muharram", "15 Aug 2026 - Independence Day", "02 Oct 2026 - Gandhi Jayanti"]

# ====================== REAL EMAIL ======================
def send_email(to_email, subject, body):
    try:
        sender_email = "consultwithvijay@gmail.com"
        sender_password = "your_app_password_here"   # ← Put your 16-char Gmail App Password here

        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = to_email
        msg['Subject'] = subject
        msg.attach(MIMEText(body, 'plain'))

        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(sender_email, sender_password)
        server.send_message(msg)
        server.quit()
        return True
    except:
        return False

# ====================== STYLING (Leavely-like) ======================
st.markdown("""
<style>
    .main {background-color: #f8f9fa;}
    .stButton>button {background-color: #0d6efd; color: white; border-radius: 8px; font-weight: bold;}
    .sidebar .stButton>button {background-color: #dc143c;}
    .metric-card {background-color: white; padding: 20px; border-radius: 12px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);}
</style>
""", unsafe_allow_html=True)

st.title("MakeMarket Leave Management")
st.markdown("**Leave, planned beautifully.** ❤️")

# ====================== LOGIN ======================
if 'current_user' not in st.session_state:
    st.session_state.current_user = None

if st.session_state.current_user is None:
    col1, col2, col3 = st.columns([1,2,1])
    with col2:
        st.subheader("Sign In")
        email = st.text_input("Email", "manoj@makemarket.com")
        password = st.text_input("Password", "password123", type="password")
        if st.button("Sign In", type="primary"):
            for emp in st.session_state.employees:
                if emp["email"] == email:
                    st.session_state.current_user = emp.copy()
                    st.rerun()
            st.error("Invalid credentials")
else:
    user = st.session_state.current_user
    st.sidebar.success(f"Welcome, {user['name']} 👋")

    # Dark Sidebar Menu (Leavely style)
    page = st.sidebar.radio("MENU", [
        "🏠 Dashboard", "📝 Apply Leave", "📋 My Requests", 
        "✅ Approve Leave", "👥 Employees", "🎉 Holidays", "📊 Analytics"
    ])

    if st.sidebar.button("🚪 Logout"):
        st.session_state.current_user = None
        st.rerun()

    # ====================== DASHBOARD ======================
    if page == "🏠 Dashboard":
        st.header(f"Welcome back, {user['name']} 👋")
        
        col1, col2, col3 = st.columns(3)
        col1.metric("Remaining Balance", f"{user.get('leave_balance', 30)} days")
        col2.metric("Leaves This Month", "3")
        col3.metric("Team On Leave", "2")

        st.subheader("🕐 Office Hours")
        st.info("**Monday – Friday: 10:00 AM – 6:00 PM**")

    # ====================== APPLY LEAVE ======================
    elif page == "📝 Apply Leave":
        st.header("📝 Apply for Leave")
        c1, c2 = st.columns(2)
        with c1: start = st.date_input("Start Date", date.today())
        with c2: end = st.date_input("End Date", date.today())
        leave_type = st.selectbox("Leave Type", ["Casual", "Sick", "Earned", "Floating"])
        reason = st.text_area("Reason")
        if st.button("Submit Leave Request", type="primary"):
            days = (end - start).days + 1
            new_leave = {"employee": user['name'], "email": user.get('email'), "start": str(start), 
                        "end": str(end), "days": days, "type": leave_type, "reason": reason, "status": "Pending"}
            st.session_state.leaves.append(new_leave)
            st.success("✅ Leave Submitted Successfully!")

    # ====================== MY REQUESTS ======================
    elif page == "📋 My Requests":
        st.header("📋 My Leave Requests")
        my_leaves = [l for l in st.session_state.leaves if l["email"] == user.get('email')]
        if my_leaves:
            st.dataframe(pd.DataFrame(my_leaves), use_container_width=True)
        else:
            st.info("No leave requests yet.")

    # ====================== APPROVE LEAVE ======================
    elif page == "✅ Approve Leave":
        st.header("✅ Approve Leave Requests")
        pending = [l for l in st.session_state.leaves if l["status"] == "Pending"]
        for idx, leave in enumerate(pending):
            with st.expander(f"{leave['employee']} - {leave['start']} to {leave['end']}"):
                st.write(f"Type: {leave['type']} | Days: {leave.get('days', 1)}")
                st.write(f"Reason: {leave['reason']}")
                c1, c2 = st.columns(2)
                if c1.button("✅ Approve", key=f"a{idx}"):
                    leave['status'] = "Approved"
                    for emp in st.session_state.employees:
                        if emp["name"] == leave['employee']:
                            emp["leave_balance"] = max(0, emp["leave_balance"] - leave.get('days', 1))
                            send_email(emp["email"], "Leave Approved", f"Your leave from {leave['start']} to {leave['end']} has been approved.")
                            break
                    st.success("Approved & Email Sent!")
                    st.rerun()
                if c2.button("❌ Reject", key=f"r{idx}"):
                    leave['status'] = "Rejected"
                    st.error("Rejected")
                    st.rerun()

    # ====================== EMPLOYEES ======================
    elif page == "👥 Employees":
        st.header("👥 Employee Management")
        
        if st.button("➕ Add New Employee", type="primary"):
            with st.form("add_emp"):
                name = st.text_input("Full Name")
                email = st.text_input("Email")
                role = st.selectbox("Role", ["Employee", "Manager"])
                manager = st.selectbox("Reports To", [e["name"] for e in st.session_state.employees])
                if st.form_submit_button("Create Employee"):
                    st.session_state.employees.append({
                        "id": len(st.session_state.employees)+1, "name": name, "email": email,
                        "role": role, "manager": manager, "location": "Chennai", "leave_balance": 20, "status": "Active"
                    })
                    st.success(f"✅ {name} added successfully!")
                    st.rerun()

        st.subheader("Current Employees")
        df = pd.DataFrame(st.session_state.employees)
        st.dataframe(df, use_container_width=True)

    # ====================== HOLIDAYS ======================
    elif page == "🎉 Holidays":
        st.header("🎉 Holiday Calendar 2026")
        for h in st.session_state.holidays:
            st.success(h)

    # ====================== ANALYTICS ======================
    elif page == "📊 Analytics":
        st.header("📊 Team Analytics")
        st.bar_chart({"Casual":12, "Sick":8, "Earned":15, "Floating":5})

    st.sidebar.info("MakeMarket Leave Management © 2026")