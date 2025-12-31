import streamlit as st
import time

# Page setup
st.set_page_config(page_title="For My Love ❤️", page_icon="💖")

# 1. Background Music (Hidden Player)
st.markdown("""
    <iframe width="0" height="0" src="https://www.youtube.com/embed/H5v3kku4y6Q?autoplay=1" frameborder="0" allow="autoplay"></iframe>
    """, unsafe_allow_html=True)

if 'page' not in st.session_state:
    st.session_state.page = 1

# --- STEP 1: START ---
if st.session_state.page == 1:
    st.title("Hey Baby... ❤️")
    st.write("Ek surprise hai tumhare liye!")
    if st.button("Touch Here to Start"):
        st.session_state.page = 2
        st.rerun()

# --- STEP 2: ARE YOU EXCITED ---
elif st.session_state.page == 2:
    st.subheader("Are you excited for our New Year?? 😍")
    if st.button("YES! VERY MUCH!"):
        st.session_state.page = 3
        st.rerun()

# --- STEP 3: DANCING CAT & ENVELOPE ---
elif st.session_state.page == 3:
    st.image("https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExNHJueGZ3bm9qZzR3eHByZzR3eHByZzR3eHByZzR3eHByZyZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9cw/C9x0nrDQ74BXK1snUP/giphy.gif")
    st.write("### A kitty has a letter for you!")
    if st.button("✉️ Open the Envelope"):
        st.session_state.page = 4
        st.rerun()

# --- STEP 4: COUNTDOWN & WISH ---
elif st.session_state.page == 4:
    placeholder = st.empty()
    for i in range(3, 0, -1):
        placeholder.title(f"Wait for it... {i}")
        time.sleep(1)
    placeholder.empty()
    st.balloons()
    st.title("🎊 HAPPY NEW YEAR, MY LOVE! 🎊")
    time.sleep(1)
    if st.button("Move Forward ❤️"):
        st.session_state.page = 5
        st.rerun()

# --- STEP 5: THE BIG QUESTION ---
elif st.session_state.page == 5:
    st.subheader("Ek baat puchu? Do you want me in your New Year and forever? 🥺")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("YES, FOREVER! ❤️"):
            st.session_state.page = 6
            st.rerun()
    with col2:
        st.button("No (Error: Option not found!)")

# --- STEP 6: ROMANTIC PARA & KISS ---
elif st.session_state.page == 6:
    st.write("""
    ### My Jaan... 
    Naya saal, purani main, aur wahi dher saara pyar! 
    Main chahti hoon hum hamesha aise hi saath rahein. 
    Tum meri khushi ho, mera sukoon ho. I love you the most! ❤️
    """)
    if st.button("💋 Click for a Kiss"):
        # Sound and effect
        st.audio("https://www.myinstants.com/media/sounds/mwah.mp3", format="audio/mp3", autoplay=True)
        st.session_state.page = 7
        st.rerun()

# --- STEP 7: FINAL BOUQUET & PETALS ---
elif st.session_state.page == 7:
    st.snow() # Creates falling effect
    st.image("https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExNmYyYmxuZW9mNXp6ZzR3eHByZzR3eHByZzR3eHByZyZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9cw/l41lTXYyvXQKfMM6s/giphy.gif")
    st.header("For You, My Forever! 💐")
    st.write("I promise to make this year the best for us. I LOVE YOU! ❤️")
    if st.button("Restart Surprise"):
        st.session_state.page = 1
        st.rerun()
