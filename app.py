import streamlit as st

st.set_page_config(page_title="Web Server Log Analyzer")

st.title("📊 Web Server Log Analyzer")
st.write("Upload a server log file to analyze request statistics.")

uploaded_file = st.file_uploader("Upload log file", type=["log", "txt"])

if uploaded_file is not None:
    total = 0
    malformed = 0
    status_codes = {}

    for line in uploaded_file:
        try:
            line = line.decode("utf-8")
            parts = line.split()
            status = int(parts[8])
            status_codes[status] = status_codes.get(status, 0) + 1
            total += 1
        except:
            malformed += 1

    st.subheader("✅ Analysis Result")
    st.write(f"**Total Valid Requests:** {total}")
    st.write(f"**Malformed Lines:** {malformed}")

    st.subheader("📌 Status Code Distribution")
    for code, count in status_codes.items():
        st.write(f"{code} → {count}")
