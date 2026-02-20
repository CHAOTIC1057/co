import streamlit as st

st.set_page_config(page_title="Corridor of Doom", page_icon="🕯️")

st.title("🕯️ The Cursed Corridor")

if "stage" not in st.session_state:
    st.session_state.stage = "start"

# ---------- START ----------
if st.session_state.stage == "start":
    st.write(
        "You step into a dim corridor. The air smells ancient… like something here hasn't breathed in centuries."
    )
    st.write("Three strange paths appear ahead.")

    if st.button("🚪 Follow the flickering torchlight"):
        st.session_state.stage = "death_arrows"

    if st.button("💰 Follow the faint clinking sound"):
        st.session_state.stage = "treasure_room"

    if st.button("🩸 Follow the trail of dark stains"):
        st.session_state.stage = "dead_partners"


# ---------- PATH 1 : DEATH ----------
elif st.session_state.stage == "death_arrows":
    st.error("You step forward confidently… CLICK.")
    st.error("Hundreds of arrows shoot from the walls.")
    st.error("You have exactly 0.2 seconds to regret your life choices.")
    st.error("💀 GAME OVER — The corridor claims another victim.")


# ---------- PATH 2 : TREASURE FIRST ----------
elif st.session_state.stage == "treasure_room":
    st.success(
        "You enter a chamber overflowing with gold, jewels, and a suspiciously shiny crown."
    )
    st.write("A whisper echoes: 'Riches come with a price…'")

    if st.button("👑 Grab the glowing crown"):
        st.session_state.stage = "death_crown"

    if st.button("🪙 Fill pockets quietly and leave"):
        st.session_state.stage = "final_treasure"


elif st.session_state.stage == "death_crown":
    st.error("The crown snaps shut like a bear trap.")
    st.error("Turns out it was not decorative… it was hungry.")
    st.error("💀 GAME OVER — Fashion truly hurts.")


elif st.session_state.stage == "final_treasure":
    st.success("You escape with pockets full of treasure!")
    st.success("Congratulations — You survived AND became rich.")
    st.balloons()


# ---------- PATH 3 : DEAD PARTNERS ----------
elif st.session_state.stage == "dead_partners":
    st.warning("You find your partners… lying motionless.")
    st.write("Beside them are two objects: a glowing potion and a rusted sword.")

    if st.button("🧪 Drink the mysterious potion"):
        st.session_state.stage = "potion"

    if st.button("⚔️ Take the sword and move ahead"):
        st.session_state.stage = "sword"


# ---------- POTION END ----------
elif st.session_state.stage == "potion":
    st.error("You feel powerful for exactly three seconds.")
    st.error("Your skin turns to marble.")
    st.error("You have become a decorative statue for future adventurers.")
    st.error("💀 GAME OVER — Immortal… but not alive.")


# ---------- SWORD END (NOW FINAL, NO EXTRA CHOICES) ----------
elif st.session_state.stage == "sword":
    st.success(
        "You grip the sword. It hums with ancient energy."
    )
    st.success(
        "A shadow creature lunges from the darkness — but the blade glows and strikes on its own."
    )
    st.success(
        "The monster dissolves into dust, revealing a hidden exit behind it."
    )
    st.success(
        "You escape the tomb alone… but alive."
    )
    st.success("🏆 SECRET SURVIVOR ENDING — Not rich, not heroic… just very lucky.")
