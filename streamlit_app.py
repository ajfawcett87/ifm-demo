import streamlit as st
import os

# --- APPLICATION SETUP ---
st.set_page_config(page_title="LEAF IFM Adoption Simulator", page_icon="🌱", layout="centered")

# --- CUSTOM BRANDING & LOGO SIDEBAR ---
with st.sidebar:
    if os.path.exists("logo.png"):
        st.image("logo.png", use_container_width=True)
    else:
        st.info("💡 Demo Note: Your organization's logo will appear here.")
    
    st.markdown("### 🎓 IFM Workshop Portal")
    st.write("**Module:** Overcoming Resistance to IFM")
    st.write("**Practice Focus:** Landscape & Nature Conservation")
    st.markdown("---")
    st.markdown(
        "### 📜 Adviser Golden Rules:\n"
        "1. **Validate First:** Acknowledge their operational stress or tradition.\n"
        "2. **Open Questions:** Use *What*, *How*, or *Tell me about...*\n"
        "3. **Avoid Closed Starters:** Do not start with *Do you*, *Have you*, *Is it*."
    )

# --- MAIN PAGE HEADER ---
st.title("🌱 LEAF IFM Adoption Simulator")
st.subheader("Scenario: The Field Margins Dispute")
st.write(
    "**Objective for Commissioners:** Demonstrate how advisers practice peeling back layers of "
    "resistance using open dialogue to find the true roadblock to sustainability adoption."
)
st.markdown("---")

# --- SCENARIO DATA DEFINITION (SCENARIO 2 ONLY) ---
SCENARIO = {
    "farmer_name": "Gavin",
    "topic": "Taking productive headlands out of production to establish 6-meter wild bird seed margins.",
    "layers": {
        1: {
            "text": "Farming is for producing food, not feeding local sparrows. Taking a 6-meter strip along my best fields out of production just looks messy and wasteful.",
            "hint": "Validate his primary focus on food production, then ask an open question about what 'messy' means to him or his peers."
        },
        2: {
            "text": "It means the place looks abandoned. Uncropped margins just grow brome, blackgrass, and thistles that will creep straight back into my clean cash crops.",
            "hint": "Acknowledge his practical concern about weed pressure, then ask an open question about his plan for managing current field boundaries."
        },
        3: {
            "text": "My father spent forty years pulling out hedges and ditching to make these fields clean and uniform. If he drives past and sees me letting weeds grow wild on purpose, it's a massive insult to his life's work.",
            "hint": "Show deep empathy for the weight of family tradition and respect for his father, then ask an open question about how his father measures a successful harvest."
        },
        4: {
            "text": "To him, success is a clean, uniform field edge from hedge to hedge. He believes efficiency is next to godliness. If I deviate from that, we have screaming matches in the yard about how I'm ruining his legacy.",
            "hint": "Validate the pain of family friction in multi-generational businesses, then ask an open question to pinpoint his deepest fear regarding those arguments."
        },
        5: {
            "text": "I just want him to respect me as the new manager. I actually see the environmental benefits of the LEAF standard, but I can't bear the thought of him looking at me like I've failed him or destroyed his standard of neatness.",
            "hint": "Success! You reached the root cause."
        }
    }
}

# --- STATE MANAGEMENT ---
if "layer" not in st.session_state:
    st.session_state.layer = 1
if "strikes" not in st.session_state:
    st.session_state.strikes = 0
if "chat_history" not in st.session_state:
    st.session_state.chat_history = [
        {"role": "farmer", "text": f"**Gavin:** {SCENARIO['layers'][1]['text']}"}
    ]
if "coach_feedback" not in st.session_state:
    st.session_state.coach_feedback = None
if "game_over" not in st.session_state:
    st.session_state.game_over = False

# --- EVALUATION ENGINE ---
def evaluate_input(user_text):
    text_lower = user_text.lower().strip()
    
    closed_starters = ["do ", "does ", "is ", "are ", "have ", "has ", "can ", "could ", "should ", "would ", "will ", "did ", "am "]
    is_closed = any(text_lower.startswith(starter) for starter in closed_starters) or (text_lower.endswith("?") and any(text_lower.startswith(s) for s in closed_starters))
    open_starters = ["what", "how", "tell me", "why", "describe", "share", "explain"]
    is_open = any(starter in text_lower for starter in open_starters)
    
    if is_closed:
        return False, "Careful! You used a **closed question** starter. Gavin will give a short, defensive response. Try rephrasing with 'What' or 'How'."
    if not is_open:
        return False, "You forgot to include a clear, **open-ended question** to draw him out further."
        
    empathy_keywords = ["understand", "makes sense", "fair enough", "appreciate", "tough", "worry", "risk", "agree", "sounds like", "sorry to hear"]
    has_empathy = any(word in text_lower for word in empathy_keywords) or len(user_text) > 25
    if not has_empathy:
        return False, "You launched into a question without explicitly **validating** Gavin's operational challenge first. Acknowledge the frustration before seeking data."
        
    return True, "Excellent communication!"

# --- UI LOGIC LOOP ---
st.write(f"**IFM Practice Focus:** {SCENARIO['topic']}")

for message in st.session_state.chat_history:
    if message["role"] == "farmer":
        st.chat_message("user", avatar="👨‍🌾").write(message["text"])
    elif message["role"] == "adviser":
        st.chat_message("assistant", avatar="💼").write(message["text"])

if st.session_state.coach_feedback:
    st.error(f"🏽 **[AI COACH]:** {st.session_state.coach_feedback}")
    st.session_state.coach_feedback = None 

if st.session_state.game_over:
    st.balloons()
    st.success("🎉 **Simulation Complete!** You unmasked the core adoption barrier with Gavin.")
    if st.button("Reset Scenario"):
        st.session_state.layer = 1
        st.session_state.strikes = 0
        st.session_state.chat_history = [{"role": "farmer", "text": f"**Gavin:** {SCENARIO['layers'][1]['text']}"}]
        st.session_state.game_over = False
        st.rerun()

elif user_input := st.chat_input("Formulate your response to Gavin..."):
    st.session_state.chat_history.append({"role": "adviser", "text": f"**You:** {user_input}"})
    passed, feedback_msg = evaluate_input(user_input)
    
    if passed:
        st.session_state.strikes = 0
        st.session_state.layer += 1
        current_layer = st.session_state.layer
        if current_layer == 5:
            farmer_reply = f"**Gavin:** {SCENARIO['layers'][5]['text']} Look, if you can help me navigate this part of the problem so my dad doesn't blow his top, I suppose I'm open to seeing how we could design these field margins..."
            st.session_state.chat_history.append({"role": "farmer", "text": farmer_reply})
            st.session_state.game_over = True
        else:
            farmer_reply = f"**Gavin:** {SCENARIO['layers'][current_layer]['text']}"
            st.session_state.chat_history.append({"role": "farmer", "text": farmer_reply})
    else:
        st.session_state.strikes += 1
        if st.session_state.strikes >= 2:
            st.session_state.coach_feedback = f"{feedback_msg} \n\n*Target Hint for current layer:* {SCENARIO['layers'][st.session_state.layer]['hint']}"
            st.session_state.strikes = 0 
        else:
            farmer_reply = f"**Gavin:** Look, like I said... {SCENARIO['layers'][st.session_state.layer]['text']}"
            st.session_state.chat_history.append({"role": "farmer", "text": farmer_reply})
            
    st.rerun()
