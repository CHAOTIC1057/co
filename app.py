import streamlit as st

st.title("Corridor of the Whispering Tomb")

if "stage" not in st.session_state:
    st.session_state.stage = "start"

# ---------- START ----------
if st.session_state.stage == "start":
    st.write("You enter a cursed corridor with your team of three explorers.")
    st.write("The air feels wrong.")

    if st.button("Follow the glowing footprints"):
        st.session_state.stage = "death1"

    if st.button("Open the golden chest"):
        st.session_state.stage = "treasure1"

    if st.button("Investigate the eerie silence"):
        st.session_state.stage = "dead_team1"


# ---------- DEATH ----------
elif st.session_state.stage == "death1":
    st.error("Poison darts fire from the walls. Your team collapses. Game Over 💀")


# ---------- TREASURE PATH ----------
elif st.session_state.stage == "treasure1":
    st.write("Inside the chest you find a glowing gem and a hidden passage.")

    if st.button("Take the spiral staircase"):
        st.success("You discover a chamber filled with gold. Victory! 💰")

    if st.button("Crawl through the narrow tunnel"):
        st.error("The tunnel collapses. You are trapped forever. Game Over 💀")


# ---------- DEAD TEAM PATH ----------
elif st.session_state.stage == "dead_team1":
    st.write("You turn around. Your teammates are gone. Only silence remains.")

    if st.button("Run forward blindly"):
        st.error("Something grabs you in the dark. Game Over 💀")

    if st.button("Light a torch"):
        st.success("A spirit appears and rewards your courage with treasure. Victory! 💰")
