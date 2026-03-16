import streamlit as st
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from data_manager import load_character, save_character, reset_to_default
from logic import calculate_spell_stats, calculate_skills, short_rest, long_rest
# 1. Page Config
st.set_page_config(page_title="Gaius: The Undying Bard", layout="wide")

# 2. State Initialization
if "gaius" not in st.session_state:
    st.session_state.gaius = load_character()

g = st.session_state.gaius

# 3. Get Automated Math
spell_stats = calculate_spell_stats(g) # Returns DC 13 and Attack +5 
skills = calculate_skills(g)           # Returns your +5 Performance, etc. [cite: 349]

# 4. Header Section
st.title(f"🎭 {g['meta']['name']}")
st.caption(f"{g['meta']['species']} | Bard {g['levels']['Bard']} / Warlock {g['levels']['Warlock']}")

# 5. Combat "Cheat Sheet"
col1, col2 = st.columns(2)
with col1:
    st.error(f"### 🛡️ Spell DC: {spell_stats['dc']}")
    st.caption("Undead must pass this WIS save (Among the Dead).") #[cite: 140, 501]

with col2:
    st.success(f"### ⚔️ Spell Attack: +{spell_stats['attack']}")
    st.caption("Add this to your d20 roll for Eldritch Blast.") #[cite: 377, 503]

st.divider()

# 6. Inventory Logic (The Weight Watcher)
total_weight = sum(item['weight'] for item in g['inventory']) # [cite: 427]
capacity = g['stats']['STR'] * 15 # Strength 8 * 15 = 120 lbs [cite: 293, 427]

st.sidebar.header("🩹 Recovery")

if st.sidebar.button("Short Rest"):
    st.session_state.gaius = short_rest(st.session_state.gaius)
    save_character(st.session_state.gaius)
    st.toast("Pact Magic Refreshed!", icon="💀")

if st.sidebar.button("Long Rest"):
    st.session_state.gaius = long_rest(st.session_state.gaius)
    save_character(st.session_state.gaius)
    st.sidebar.success("Long Rest Complete!")
    st.rerun()

st.sidebar.header("🎒 Inventory")
st.sidebar.progress(total_weight / capacity, text=f"{total_weight}/{capacity} lbs")
if total_weight > capacity:
    st.sidebar.warning("⚠️ You are encumbered!")