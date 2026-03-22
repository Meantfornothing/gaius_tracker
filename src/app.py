# src/app.py

import streamlit as st
from data_manager import save_character, load_character
from logic import (get_modifier, calculate_spell_stats, 
                  calculate_all_skills, calculate_saves, short_rest, long_rest, calculate_total_weight)
from constants import SPELL_LIBRARY, ACTION_DATA

# 2. State Initialization (MUST COME BEFORE 'g = ...')
if "gaius" not in st.session_state:
    data = load_character()
    if data is None:
        st.error("❌ Character data file not found! Check your 'data/' folder.")
        st.stop()
    
    # Initialize missing keys if they aren't in your JSON
    if "known_spells" not in data:
        data["known_spells"] = []
        
    st.session_state.gaius = data

# Now it is safe to define 'g'
g = st.session_state.gaius

spell_stats = calculate_spell_stats(g)
all_skills = calculate_all_skills(g)
saves = calculate_saves(g)
init_mod = get_modifier(g['stats']['DEX']) # Result: +2 

# --- SIDEBAR: VITALS & RESTS ---
st.sidebar.header("🩹 Recovery")
hp_col1, hp_col2 = st.sidebar.columns(2)
new_hp = hp_col1.number_input("HP", value=g['vitals']['hp_current'])
if new_hp != g['vitals']['hp_current']:
    g['vitals']['hp_current'] = new_hp
    save_character(g)

hp_col2.metric("Max HP", g['vitals']['hp_max'])

if st.sidebar.button("Short Rest"):
    g = short_rest(g)
    save_character(g)
    st.toast("Pact Slot Refreshed!")

if st.sidebar.button("Long Rest"):
    g = long_rest(g)
    save_character(g)
    st.rerun()

# --- MAIN DASHBOARD ---
st.title(f"🎭 {g['meta']['name']}")

# Top Row Metrics [cite: 314, 316, 357]
m1, m2, m3, m4 = st.columns(4)
m1.metric("Armor Class", g['vitals']['ac'])
m2.metric("Initiative", f"+{init_mod}")
m3.metric("Spell DC", spell_stats['dc'])
m4.metric("Spell Attack", f"+{spell_stats['attack']}")

tab_actions, tab_trackers, tab_skills, tab_spells, tab_features, tab_inventory= st.tabs(["⚔️ Actions", "🧪 Trackers", "📊 Skills & Saves", "📖 Spells", "📜 Features", "🎒 Inventory"])

with tab_actions:
    st.header("⚔️ Combat Quick Reference")
    st.caption("Standard rules for actions, movement, and timing.")

    # Create sub-tabs for the four core categories
    sub_action, sub_bonus, sub_reaction, sub_move = st.tabs([
        "Action", "Bonus Action", "Reaction", "Movement"
    ])

    with sub_action:
        for act in ACTION_DATA["Actions"]:
            with st.expander(f"**{act['name']}**"):
                st.write(act['desc'])

    with sub_bonus:
        for act in ACTION_DATA["Bonus Actions"]:
            with st.expander(f"**{act['name']}**"):
                st.write(act['desc'])

    with sub_reaction:
        for act in ACTION_DATA["Reactions"]:
            with st.expander(f"**{act['name']}**"):
                st.write(act['desc'])

    with sub_move:
        # Displaying Gaius's specific speed as the only custom bit here
        st.metric("Walking Speed", f"{g['vitals']['speed']} ft")
        for act in ACTION_DATA["Movement"]:
            with st.expander(f"**{act['name']}**"):
                st.write(act['desc'])


with tab_trackers:
    col_b, col_p = st.columns(2)
    # Bard Slot Tracking [cite: 527]
    with col_b:
        st.subheader("Bard Slots (Lvl 1)")
        st.write(f"Remaining: **{g['resources']['slots_bard_l1']} / 2**")
        if st.button("Use Bard Slot") and g['resources']['slots_bard_l1'] > 0:
            g['resources']['slots_bard_l1'] -= 1
            save_character(g)
            st.rerun()

    # Pact Magic Tracking [cite: 527]
    with col_p:
        st.subheader("Pact Slots (Lvl 1)")
        st.write(f"Remaining: **{g['resources']['slots_pact_l1']} / 1**")
        if st.button("Use Pact Slot") and g['resources']['slots_pact_l1'] > 0:
            g['resources']['slots_pact_l1'] -= 1
            save_character(g)
            st.rerun()

with tab_skills:
    # Display Saving Throws [cite: 302]
    st.subheader("Saving Throws")
    save_cols = st.columns(3)
    for i, (stat, bonus) in enumerate(saves.items()):
        is_p = "●" if stat in g['proficiencies']['saves'] else " "
        save_cols[i % 3].write(f"{is_p} **{stat}:** +{bonus}")
    
    st.divider()
    
    # Display All Skills 
    st.subheader("Skills")
    skill_cols = st.columns(3)
    for i, (name, data) in enumerate(all_skills.items()):
        skill_cols[i % 3].write(f"{data['prof']} **{name}:** +{data['bonus']}")


with tab_spells:

    col_left, col_right = st.columns(2)

    with col_left:
        st.subheader("✨ Cantrips")
        # Direct access to the cantrips list
        for i, spell in enumerate(g.get("known_cantrips", [])):
            with st.expander(f"{spell['name']}"):
                st.caption(f"{spell['school']} | {spell['range']}")
                st.write(spell['desc'])
                if st.button("Forget", key=f"del_can_{i}"):
                    g["known_cantrips"].pop(i)
                    save_character(g)
                    st.rerun()

    with col_right:
        st.subheader("🔥 1st Level Spells")
        # Direct access to the leveled spells list
        for i, spell in enumerate(g.get("known_spells", [])):
            with st.expander(f"{spell['name']}"):
                st.caption(f"{spell['school']} | {spell['range']}")
                st.write(spell['desc'])
                if st.button("Forget", key=f"del_lvl_{i}"):
                    g["known_spells"].pop(i)
                    save_character(g)
                    st.rerun()

    st.divider()
    st.subheader("➕ Learn New Magic")
    
    # 1. First, create the menus to define c_choice and l_choice
    col_sel1, col_sel2 = st.columns(2)
    with col_sel1:
        # These choices must match the keys in your SPELL_LIBRARY in constants.py
        c_choice = st.selectbox("Select Class", ["Bard", "Warlock"])
    with col_sel2:
        l_choice = st.selectbox("Select Level", ["Cantrips", "Level 1"])

    # 2. Define 'picked' by getting the names from your library
    available_options = [s['name'] for s in SPELL_LIBRARY[c_choice][l_choice]]
    picked = st.selectbox("Choose a Spell", available_options)

    # 3. NOW place your snippet here
    if st.button("Add to Character"):
        # This looks up the full data (desc, range, etc.) for the name 'picked'
        spell_data = next(s for s in SPELL_LIBRARY[c_choice][l_choice] if s['name'] == picked)
        
        # Decide which list in the JSON to update
        target_list = "known_cantrips" if l_choice == "Cantrips" else "known_spells"
        
        # Initialize the list if it doesn't exist in your JSON yet
        if target_list not in g:
            g[target_list] = []
        
        # Check if already known to avoid duplicates
        if picked not in [s['name'] for s in g.get(target_list, [])]:
            g[target_list].append(spell_data)
            save_character(g) # Updates your gaius_data.json file
            st.success(f"✨ Gaius learned {picked}!")
            st.rerun() # Refresh to show the new spell in the columns below
        else:
            st.warning(f"Gaius already knows {picked}.")

with tab_features:
    st.header("📜 Class & Racial Features")

    # 💀 Subclass Header
    warlock_sub = g['subclasses'].get('Warlock')
    if warlock_sub:
        st.subheader(f"Patron: {warlock_sub}")

    # 🔄 Loop through all features and group them by Source
    # This automatically handles both Bard and Warlock features
    sources = sorted(list(set(f['source'] for f in g['features'])))

    for source in sources:
        st.markdown(f"#### {source}")
        source_features = [f for f in g['features'] if f['source'] == source]
        
        for feat in source_features:
            with st.expander(feat['name']):
                st.write(feat['desc'])

with tab_inventory:
    st.header("Equipment & Loot")
    
    # ⚖️ Weight Header
    # In your Inventory Tab
    current_weight = calculate_total_weight(g['inventory'])
    st.write(f"Total Weight: {current_weight} / 120 lbs")
    capacity = g['stats']['STR'] * 15
    
    col_w1, col_w2 = st.columns([3, 1])
    col_w1.progress(min(current_weight / capacity, 1.0))
    col_w2.write(f"**{current_weight} / {capacity} lbs**")
    
    if current_weight > capacity:
        st.warning("⚠️ You are Encumbered! (Speed reduced by 10ft)")

    st.divider()

    # ➕ Add Item Section
    with st.expander("➕ Add New Item"):
        with st.form("add_item_form"):
            name = st.text_input("Item Name")
            c1, c2 = st.columns(2)
            weight = c1.number_input("Weight (lbs)", min_value=0.0, step=0.1)
            qty = c2.number_input("Quantity", min_value=1, step=1)
            
            if st.form_submit_button("Add to Pack"):
                if name:
                    g['inventory'].append({"name": name, "weight": weight, "quantity": qty})
                    save_character(g)
                    st.success(f"Added {name}!")
                    st.rerun()

    st.divider()

    # 🎒 Item List
    for i, item in enumerate(g['inventory']):
        # Using columns to create a "row" for each item
        cols = st.columns([3, 1, 1, 1])
        cols[0].write(f"**{item['name']}**")
        cols[1].write(f"{item['weight']} lbs")
        
        # Quantity management
        new_qty = cols[2].number_input("Qty", value=item.get('quantity', 1), key=f"qty_{i}", min_value=0)
        
        # If Qty is 0 or Delete is pressed
        if cols[3].button("🗑️", key=f"del_{i}") or (new_qty == 0):
            g['inventory'].pop(i)
            save_character(g)
            st.rerun()
            
        # Update quantity in real-time
        if new_qty != item.get('quantity', 1):
            g['inventory'][i]['quantity'] = new_qty
            save_character(g)
            st.rerun()