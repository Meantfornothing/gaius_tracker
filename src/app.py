# src/app.py

import streamlit as st
import sys
import json
from data_manager import save_character, load_character
from logic import (get_modifier, calculate_spell_stats, 
                  calculate_all_skills, calculate_saves, long_rest, short_rest, calculate_total_weight, update_hp_callback)
from constants import SPELL_LIBRARY, ACTION_DATA, CONDITION_DATA
import random
import os



#FUNCTIONS
def execute_long_rest_callback():
    import logic # Ensure logic is imported if it isn't at the top of app.py
    
    # 1. Run the pure medical math from logic.py
    g = st.session_state.gaius
    g = logic.long_rest(g)
    
    # 2. Safely update Streamlit's UI cache BEFORE it draws the widget
    st.session_state['hp_input'] = g['vitals']['hp_max']
    
    # 3. Save to disk
    save_character(g)

def spend_hit_die_callback():
    g = st.session_state.gaius
    
    if g['vitals']['hit_dice_current'] > 0:
        # 1. Roll the dice (dynamic CON modifier)
        con_mod = (g['stats']['CON'] - 10) // 2
        roll = random.randint(1, 8)
        healing = roll + con_mod
        
        # 2. Apply healing and deduct hit die
        g['vitals']['hit_dice_current'] -= 1
        g['vitals']['hp_current'] = min(g['vitals']['hp_max'], g['vitals']['hp_current'] + healing)
        
        # 3. SAFELY update the UI cache so it doesn't crash!
        st.session_state['hp_input'] = g['vitals']['hp_current']
        
        # 4. Save and stash the success message
        save_character(g)
        st.session_state['toast_msg'] = f"Rolled {roll} + {con_mod}! Healed for {healing} HP."

def execute_short_rest_callback():
    import logic
    g = st.session_state.gaius
    
    # 1. Run the short rest logic (0 healing since the Hit Die button handles that)
    g = logic.short_rest(g, healing_amount=0)
    
    # 2. Save the data
    save_character(g)
    
    # 3. Set the notification message
    st.session_state['toast_msg'] = "Short rest complete. Archive connection replenished. Use 'Spend Hit Die' to triage."
#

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

with st.sidebar:
    st.title(f"{g['meta']['name']}")
    
    # --- PORTRAIT LOADER ---
    portrait_path = g['meta'].get('portrait', '2.png')
    
    if os.path.exists(portrait_path):
        st.image(portrait_path, use_container_width=True)
    else:
        # Fallback if the file is missing or renamed
        st.warning(f"Portrait not found at {portrait_path}")
        st.caption("Place your PNG in the data folder and update the path in your JSON!")
    
    st.caption(f"**{g['meta']['species']}** | Bard {g['levels']['Bard']} / Warlock {g['levels']['Warlock']}")

    # --- SECTION: VITALS ---
    st.divider()
    
    # --- UPGRADED HP & COMBAT STATE MANAGEMENT ---
    st.subheader("🩸 Tactical Vitals")
    
    # 1. Main Current HP Tracker
    st.number_input(
        "Current HP",
        min_value=0,
        max_value=g['vitals']['hp_max'],
        value=g['vitals']['hp_current'],
        step=1,
        key="hp_input",
        on_change=update_hp_callback
    )
    
    # 2. ❄️ Temporary HP (For Armor of Agathys)
    # Initialize the key in JSON if it doesn't exist yet
    if 'hp_temp' not in g['vitals']:
        g['vitals']['hp_temp'] = 0
        
    current_temp = g['vitals']['hp_temp']
    
    new_temp = st.number_input(
        "Temporary HP",
        min_value=0,
        value=current_temp,
        step=1,
        key="temp_hp_widget"
    )
    
    # Save instantly if you update Temp HP
    if new_temp != current_temp:
        g['vitals']['hp_temp'] = new_temp
        save_character(g)
        st.rerun()
    # Quick reminder if Armor of Agathys is ticking
    if g['vitals'].get('hp_temp', 0) > 0:
        st.info(f"❄️ **Armor of Agathys Active:** While you have these {g['vitals']['hp_temp']} Temp HP, any creature that hits you with a melee attack takes **5 Cold Damage** automatically!")
    # 3. 🧠 Concentration Warning System
    if 'concentration' not in st.session_state:
        st.session_state.concentration = False
        
    is_concentrating = st.toggle("🧘 Actively Concentrating?", value=st.session_state.concentration)
    
    if is_concentrating:
        st.session_state.concentration = True
        st.warning("⚡ **CONCENTRATION ACTIVE:** If you take damage, you must make a **CON Saving Throw** (DC 10 or half damage taken, whichever is higher)!")
    else:
        st.session_state.concentration = False


    st.write(f"AC: {g['vitals']['ac']}")
    st.write(f"**Passive Perception:** {10 + 1 + 2}") # 10 + WIS mod
    st.write(f"**Initiative:** +2") # DEX mod
    st.write(f"**Speed:** {g['vitals']['speed']} ft")
    st.write(f"**Spell Save DC:** {spell_stats['dc']}")
    st.write(f"**Spell Attack Bonus:** +{spell_stats['attack']}")
    st.write(f"**Hit Dice:** {g['vitals']['hit_dice_current']} / {g['vitals']['hit_dice_max']} (d8)")
    # Under your Hit Dice display


    # --- 🛑 CONDITION & REMINDER MONITOR ---
    with st.container(border=True):
        st.subheader("⚠️ Status Effects & Reminders")
        
        # Checkbox conditions common in combat
        if 'conditions' not in g:
            g['conditions'] = []
            
        common_conditions = ["Blinded", "Charmed", "Frightened", "Grappled", "Incapacitated", "Poisoned", "Prone", "Restrained"]
        
        selected_conditions = st.multiselect(
            "Active Conditions:",
            options=common_conditions,
            default=[c for c in g['conditions'] if c in common_conditions]
        )
        
        # Save conditions if changed
        if set(selected_conditions) != set(g['conditions']):
            g['conditions'] = selected_conditions
            save_character(g)
            st.rerun()
            
        # Context-aware alerts based on what is happening to Gaius
        if "Poisoned" in g['conditions']:
            st.error("🤢 **Poisoned State:** You have disadvantage on Attack Rolls and Ability Checks!")
        if "Frightened" in g['conditions']:
            st.error("😨 **Frightened State:** You have disadvantage on Ability Checks and Attack Rolls while the source of fear is within line of sight. You can't willingly move closer to it.")
            
        

    # --- SECTION: BARDIC MAGIC ---
    st.divider()
    st.subheader("🎵 Bardic Arts")
    
    # Bardic Inspiration (Uses = CHA Modifier)
    c_bi1, c_bi2 = st.columns([2, 1])
    c_bi1.write(f"Inspiration: **{g['resources']['bardic_inspiration']} / 3**")
    if c_bi2.button("✨ Use", key="use_bi", disabled=g['resources']['bardic_inspiration'] <= 0):
        g['resources']['bardic_inspiration'] -= 1
        save_character(g)
        st.rerun()

    # Bard Spell Slots (Lvl 1)
    c_bs1, c_bs2 = st.columns([2, 1])
    c_bs1.write(f"Bard Slots: **{g['resources']['slots_bard_l1']} / 3**")
    if c_bs2.button("🪄 Use", key="use_bs", disabled=g['resources']['slots_bard_l1'] <= 0):
        g['resources']['slots_bard_l1'] -= 1
        save_character(g)
        st.rerun()

    # --- SECTION: PACT MAGIC ---
    st.divider()
    st.subheader("💀 The Archive's Debt")
    
    # Pact Slots (Recover on Short Rest)
    c_ps1, c_ps2 = st.columns([2, 1])
    c_ps1.write(f"Pact Slot: **{g['resources']['slots_pact_l1']} / 1**")
    if c_ps2.button("🩸 Use", key="use_ps", disabled=g['resources']['slots_pact_l1'] <= 0):
        g['resources']['slots_pact_l1'] -= 1
        save_character(g)
        st.rerun()


# --- SECTION: RESTING ---
    st.divider()
    st.write(f"**Hit Dice:** {g['vitals']['hit_dice_current']} / {g['vitals']['hit_dice_max']} (d8)")
    
    # Check for and display the healing/resting messages from callbacks
    if st.session_state.get('toast_msg'):
        st.toast(st.session_state['toast_msg'])
        st.session_state['toast_msg'] = ""

    # The standalone Hit Die Button
    if st.button("🩹 Spend Hit Die to Heal", on_click=spend_hit_die_callback, disabled=g['vitals']['hit_dice_current'] <= 0):
        pass # The math is handled safely in the callback!

    st.divider()
    
    # Updated Short Rest (Safely connected to logic.py!)
    if st.button("☕ Short Rest", on_click=execute_short_rest_callback, use_container_width=True):
        pass # Handled by callback and toast!
        
    # Long Rest (Safely connected to logic.py!)
    if st.button("🛌 Long Rest", on_click=execute_long_rest_callback, use_container_width=True):
        pass # Handled by callback and toast!




# --- 🔌 REMOTE POWER DOWN ---
with st.sidebar.expander("🔌 Power Controls"):
    st.caption("Release system lock and allow desktop to hibernate.")
    
    if st.button("🔴 Stop Server", use_container_width=True):
        st.toast("Releasing systemd-inhibit lock...")
        # Terminates Python -> systemd-inhibit drops -> idle timer starts
        os._exit(0)

# --- MAIN DASHBOARD ---
st.title(f"🎭 {g['meta']['name']}")

# --- WARD SELECTOR ---
st.divider()
st.subheader("📍 Current Location")
wards = list(g.get('ward_spirits', {}).keys())
if not wards: wards = ["Sea Ward"] # Fallback

selected_ward = st.selectbox(
    "Waterdeep Ward:", 
    options=wards, 
    index=wards.index(g['meta'].get('current_ward', wards[0]))
)

if selected_ward != g['meta']['current_ward']:
    g['meta']['current_ward'] = selected_ward
    save_character(g)
    st.rerun()
    

# --- Main Navigation Folders ---
tab_char, tab_archive, tab_mechanics = st.tabs([
    "👤 Character Profile", "🧪 The Archive", "⚖️ Meta"
])

# --- 👤 FOLDER 1: CHARACTER PROFILE ---
# This holds your identity, your history, and your physical gear.
with tab_char:
    st_c1, st_c2, st_c3, st_c4, st_c5= st.tabs([
       "📊 Skills & Saves", "🎭 Persona", "📜 Features", "🎒 Inventory", "📖 Biography",
    ])
    
    with st_c1:
        # Full long-form story + Journal/Notes
        pass

    with st_c2:
        pass

    with st_c3:
        # Loop through features (Fey Ancestry, Among the Dead, etc.)
        pass
    
    with st_c4:
        # Inventory table + Weight tracking
        pass
    
    with st_c5:
    # Skill bonuses (Persuasion +5, etc.) and Saving Throws
        pass

# --- 🧪 FOLDER 2: THE ARCHIVE ---
# This is Gaius's supernatural engine—always keep this in the middle for easy access.
with tab_archive:
    st_a1, st_a2, st_a3 = st.tabs(["✨ Spellbook", "👻 Ward Resonance", "🎵 Resonance Catalog"])
    
    with st_a1:
        # Your list of known Bard and Warlock spells
        pass
        
    with st_a2:
        # The Ward-specific Spirit/Ghost logic
        pass

    with st_a3:
        # The songbook for recording melodies and incantations
        pass

# --- ⚖️ FOLDER 3: GAME MECHANICS ---
# The "Reference Manual" for when things get chaotic.
with tab_mechanics:
    st_m1, st_m2, st_m3, st_m4 = st.tabs([
        "⚔️ Actions", "🤒 Conditions", "🖼️ Media", "🆙 Advancement"
    ])
    
    with st_m1:
        # QuickRef for Attack, Dash, Disengage, etc.
        pass
        
    with st_m2:
        # Definitions for Blinded, Charmed, Frightened, etc.
        pass

    with st_m3:
    # Portrait + Other media images
        pass

    with st_m4:
        # Advancement rules and mechanics
        pass

with st_m1:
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

with st_m2:
    st.header("🤒 Condition Reference")
    # Using a 2-column layout to keep it compact
    c1, c2 = st.columns(2)
    cond_list = list(CONDITION_DATA.items())
    half = len(cond_list) // 2

    with c1:
        for name, desc in cond_list[:half]:
            with st.expander(f"**{name}**"):
                st.write(desc)
    with c2:
        for name, desc in cond_list[half:]:
            with st.expander(f"**{name}**"):
                st.write(desc)

with st_m3:
    st.subheader("🖼️ Gaius's Visual Archive")
    st.caption("Sketches, maps, and anatomical studies gathered during his travels.")

    # Get media list from JSON (default to empty list if not found)
    media_items = g.get('media', [])

    if not media_items:
        st.info("No media found. Add image paths to your JSON to see them here!")
    else:
        for item in media_items:
            with st.container(border=True):
                st.subheader(item['title'])
                
                if os.path.exists(item['path']):
                    st.image(item['path'], use_container_width=True)
                    if item.get('description'):
                        st.caption(item['description'])
                else:
                    st.error(f"File not found: {item['path']}")
                    st.info("Check that the file name matches exactly what's in your 'data' folder.")

    # --- QUICK ADD FEATURE ---
    st.divider()
    with st.expander("➕ Add New Media Entry"):
        with st.form("add_media"):
            new_title = st.text_input("Image Title")
            new_path = st.text_input("File Path (e.g., data/map.png)")
            new_desc = st.text_area("Description")
            
            if st.form_submit_button("Add to Gallery"):
                if new_title and new_path:
                    # Initialize media list if it doesn't exist
                    if 'media' not in g:
                        g['media'] = []
                    
                    g['media'].append({
                        "title": new_title,
                        "path": new_path,
                        "description": new_desc
                    })
                    save_character(g)
                    st.success(f"Added {new_title} to the archive!")
                    st.rerun()

with st_m4:
    st.caption("Perform adjustments here when Gaius integrates new clinical or eldritch experiences.")
    
    if 'levels' not in g:
        g['levels'] = {"Bard": 1, "Warlock": 0}

    with st.container(border=True):
        st.subheader("🔬 Class Selection")
        
        current_bard = g['levels'].get('Bard', 1)
        current_warlock = g['levels'].get('Warlock', 0)
        
        col_lv1, col_lv2 = st.columns(2)
        col_lv1.metric("Current Bard Level", f"Lv. {current_bard}")
        col_lv2.metric("Current Warlock Level", f"Lv. {current_warlock}")
        
        class_choice = st.radio("Select the class that is leveling up:", ["Bard", "Warlock"], horizontal=True)
        
        st.divider()
        st.subheader("🩸 Vitality Increase (Hit Points & Hit Dice)")
        
        con_modifier = (g['stats']['CON'] - 10) // 2
        
        col_hp1, col_hp2 = st.columns(2)
        with col_hp1:
            hp_method = st.radio("HP Calculation Method", ["Fixed (Average)", "Manual Roll"])
            if hp_method == "Fixed (Average)":
                hp_gain = 5 + con_modifier
                st.info(f"Standard Gain: +5 (Class) + {con_modifier} (CON) = **+{hp_gain} Max HP**")
            else:
                hp_rolled = st.number_input("Enter rolled value (d8):", min_value=1, max_value=8, value=5)
                hp_gain = hp_rolled + con_modifier
                st.info(f"Surgical Gain: {hp_rolled} (Roll) + {con_modifier} (CON) = **+{hp_gain} Max HP**")
                
        with col_hp2:
            current_max = g['vitals']['hp_max']
            st.markdown(f"**Current Max HP:** `{current_max}`")
            st.markdown(f"**New Projected Max HP:** `{current_max + hp_gain}`")
            
            hd_max = g['vitals'].get('hit_dice_max', current_bard + current_warlock)
            st.markdown(f"**Current Hit Dice:** `{hd_max}d8` ➡️ Projected: `{hd_max + 1}d8`")

        # --- NEW: RESOURCE EXPANSION ---
        st.divider()
        st.subheader("🔮 Resource Expansion")
        st.caption("Did this level-up grant Gaius new spell slots or max inspiration?")
        
        c_res1, c_res2 = st.columns(2)
        with c_res1:
            add_bard_l1 = st.number_input("Add to Max Bard Lvl 1 Slots:", min_value=0, value=0)
            add_pact_l1 = st.number_input("Add to Max Pact Lvl 1 Slots:", min_value=0, value=0)
        with c_res2:
            add_bard_l2 = st.number_input("Add to Max Bard Lvl 2 Slots:", min_value=0, value=0)
            add_pact_l2 = st.number_input("Add to Max Pact Lvl 2 Slots:", min_value=0, value=0)

        # --- FEATURES (DYNAMIC MULTI-ENTRY) ---
        st.divider()
        st.subheader("📜 New Clinical Discoveries (Features)")
        st.caption("Record multiple new techniques unlocked at this level (e.g., Song of Rest, Jack of All Trades).")

        # 1. Initialize a counter in Streamlit's brain
        if 'new_feat_count' not in st.session_state:
            st.session_state.new_feat_count = 1

        # 2. Button to add more surgical notes
        if st.button("➕ Add Another Feature Field"):
            st.session_state.new_feat_count += 1

        # 3. Dynamically generate the exact number of input boxes you requested
        features_to_add = []
        for i in range(st.session_state.new_feat_count):
            with st.container(border=True):
                # Streamlit requires a unique 'key' for generated inputs so it remembers what you typed!
                f_name = st.text_input(f"Feature {i+1} Name", key=f"feat_name_{i}")
                f_desc = st.text_area(f"Feature {i+1} Description", key=f"feat_desc_{i}")
                
                # If you wrote a name, prep it for the database
                if f_name:
                    features_to_add.append({"name": f_name, "desc": f_desc})

        st.divider()
        
        # --- 🧪 THE SURGERY BUTTON ---
        if st.button("🩺 Execute Medical Advancement", use_container_width=True):
            # 1. Update Levels
            if class_choice == "Bard":
                g['levels']['Bard'] = current_bard + 1
            else:
                g['levels']['Warlock'] = current_warlock + 1
                
            # 2. Update HP & Hit Dice
            g['vitals']['hp_max'] += hp_gain
            g['vitals']['hp_current'] += hp_gain
            g['vitals']['hit_dice_max'] = hd_max + 1
            g['vitals']['hit_dice_current'] = g['vitals'].get('hit_dice_current', hd_max) + 1
            
            # 3. Update Resource Maximums
            g['resources']['slots_bard_l1_max'] = g['resources'].get('slots_bard_l1_max', 2) + add_bard_l1
            g['resources']['slots_pact_l1_max'] = g['resources'].get('slots_pact_l1_max', 1) + add_pact_l1
            g['resources']['slots_bard_l2_max'] = g['resources'].get('slots_bard_l2_max', 0) + add_bard_l2
            g['resources']['slots_pact_l2_max'] = g['resources'].get('slots_pact_l2_max', 0) + add_pact_l2
            
            # Refill the added slots immediately
            g['resources']['slots_bard_l1'] = g['resources']['slots_bard_l1_max']
            g['resources']['slots_pact_l1'] = g['resources']['slots_pact_l1_max']
            g['resources']['slots_bard_l2'] = g['resources']['slots_bard_l2_max']
            g['resources']['slots_pact_l2'] = g['resources']['slots_pact_l2_max']
            
            # 4. Append ALL entered features via a loop
            if 'features' not in g:
                g['features'] = []
                
            for feat in features_to_add:
                g['features'].append({
                    "name": feat["name"],
                    "desc": feat["desc"],
                    "source": f"{class_choice} (Lv. {g['levels'][class_choice]})"
                })
                
            # Reset the dynamic box counter for your next level up
            st.session_state.new_feat_count = 1
                
            save_character(g)
            st.success(f"🧬 Level up completed! {len(features_to_add)} new frequencies integrated.")
            st.rerun()

with st_a1:
    # 1. Fetch available Riff names from your library
    riff_options = [r['name'] for r in g.get('riff_library', [])]

    col_left, col_right = st.columns(2)

    # --- LEFT COLUMN: CANTRIPS ---
    with col_left:
        st.subheader("✨ Cantrips")
        for i, spell in enumerate(g.get("known_cantrips", [])):
            with st.expander(f"{spell['name']}"):
                # MULTISELECT for Riffs
                current_riffs = spell.get('assigned_riffs', [])
                
                selected = st.multiselect(
                    "Resonances:",
                    options=riff_options,
                    default=[r for r in current_riffs if r in riff_options],
                    key=f"multi_can_{i}"
                )

                # Save if the list changes
                if selected != current_riffs:
                    spell['assigned_riffs'] = selected
                    save_character(g)
                    st.rerun()

                st.divider()
                st.caption(f"{spell['school']} | {spell['range']}")
                st.write(spell['desc'])
                
                if st.button("Forget", key=f"del_can_{i}"):
                    g["known_cantrips"].pop(i)
                    save_character(g)
                    st.rerun()

    # --- RIGHT COLUMN: 1st LEVEL SPELLS ---
    with col_right:
        st.subheader("🔥 1st Level Spells")
        for i, spell in enumerate(g.get("known_spells", [])):
            with st.expander(f"{spell['name']}"):
                # MULTISELECT for Riffs
                current_riffs = spell.get('assigned_riffs', [])
                
                selected = st.multiselect(
                    "Resonances:",
                    options=riff_options,
                    default=[r for r in current_riffs if r in riff_options],
                    key=f"multi_lvl_{i}"
                )

                if selected != current_riffs:
                    spell['assigned_riffs'] = selected
                    save_character(g)
                    st.rerun()

                st.divider()
                st.caption(f"{spell['school']} | {spell['range']}")
                st.write(spell['desc'])
                
                if st.button("Forget", key=f"del_lvl_{i}"):
                    g["known_spells"].pop(i)
                    save_character(g)
                    st.rerun()

    # --- BOTTOM SECTION: LEARN NEW MAGIC ---
    st.divider()
    st.subheader("➕ Learn New Magic")
    
    col_sel1, col_sel2 = st.columns(2)
    with col_sel1:
        c_choice = st.selectbox("Select Class", ["Bard", "Warlock"])
    with col_sel2:
        l_choice = st.selectbox("Select Level", ["Cantrips", "Level 1"])

    available_options = [s['name'] for s in SPELL_LIBRARY[c_choice][l_choice]]
    picked = st.selectbox("Choose a Spell", available_options)

    if st.button("Add to Character"):
        spell_data = next(s for s in SPELL_LIBRARY[c_choice][l_choice] if s['name'] == picked)
        target_list = "known_cantrips" if l_choice == "Cantrips" else "known_spells"
        
        if target_list not in g:
            g[target_list] = []
        
        if picked not in [s['name'] for s in g.get(target_list, [])]:
            g[target_list].append(spell_data)
            save_character(g)
            st.success(f"✨ Gaius learned {picked}!")
            st.rerun()
        else:
            st.warning(f"Gaius already knows {picked}.")

with st_a2:
    st.header(f"💀 Resonance: {g['meta']['current_ward']}")
    ward_data = g['ward_spirits'].get(g['meta']['current_ward'], {})
    
    if ward_data:
        st.info(f"**Archive Frequency:** {ward_data['flavor']}")
        
        # We look at spells Gaius actually knows
        all_known = g.get('known_spells', []) + g.get('known_cantrips', [])
        
        for spell in all_known:
            spell_name = spell['name']
            # Check if this Ward has a specific ghost for this spell
            spirit = ward_data['spells'].get(spell_name)
            
            with st.container(border=True):
                col_s1, col_s2 = st.columns([1, 2])
                
                if spirit:
                    col_s1.markdown(f"**{spell_name}**")
                    col_s1.caption(f"👻 {spirit['ghost']}")
                    col_s2.write(f"*{spirit['manifest']}*")
                else:
                    col_s1.markdown(f"**{spell_name}**")
                    col_s2.caption("The Archive is silent for this spell in this Ward...")
    else:
        st.warning("No spirit data found for this Ward yet.")

with st_a3:
    st.header("🎵 Resonance Catalog")
    st.caption("The master library of frequencies used to tune the Mentor's Lute.")

    # 📋 1. Display and Manage Library
    if not g.get('riff_library'):
        g['riff_library'] = [] # Initialize if missing

    for i, riff in enumerate(g['riff_library']):
        with st.container(border=True):
            col_r1, col_r2 = st.columns([4, 1])
            col_r1.markdown(f"**{riff['name']}**")
            col_r1.write(f"*{riff['desc']}*")
            if col_r2.button("🗑️", key=f"del_riff_{i}"):
                g['riff_library'].pop(i)
                save_character(g)
                st.rerun()

    st.divider()

    # ➕ 2. Add New Riff
    with st.expander("📝 Record New Frequency"):
        with st.form("new_riff_form"):
            r_name = st.text_input("Riff/Song Name (e.g., 'The Scrape of the Unclaimed')")
            r_desc = st.text_area("Description (e.g., 'A high, screeching feedback loop.')")
            if st.form_submit_button("Etch into Catalog"):
                if r_name:
                    g['riff_library'].append({"name": r_name, "desc": r_desc})
                    save_character(g)
                    st.success(f"Added {r_name}")
                    st.rerun()

with st_c1:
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
    
    st.divider()
    col_p1, col_p2 = st.columns(2)
    
    with col_p1:
        st.subheader("🛠️ Tools")
        for tool in g['proficiencies'].get('tools', []):
            st.write(f"- {tool}")
            
    with col_p2:
        st.subheader("🗣️ Languages")
        for lang in g['proficiencies'].get('languages', []):
            st.write(f"- {lang}")
            

with st_c2:
        # Persona Traits + Behaviors
        st.subheader("🎭 The Gaius Protocol")
        p1, p2 = st.columns(2)
        with p1:
            st.subheader("📋 Clinical Traits")
            for trait in g['persona']['traits']:
                st.write(f"🩺 {trait}")
        
        with p2:
            st.subheader("👁️ Weird Behaviors")
            for name, desc in g['persona'].get('behaviors', {}).items():
                with st.expander(f"**{name}**"):
                    st.write(desc)

        st.divider()
        st.subheader("🗣️ Bedside Manner (Quotes)")
        q1, q2 = st.columns(2)
        for i, (target, quote) in enumerate(g['persona'].get('quotes', {}).items()):
            col = q1 if i % 2 == 0 else q2
            with col:
                st.chat_message("assistant", avatar="🩺").write(f"**{target}:**\n\n*{quote}*")

        st.divider()
        st.subheader("📓 The Ledger of the Unclaimed")
        with st.container(border=True):
            l1, l2, l3 = st.columns(3)
            c_num = l1.text_input("Case #", value="704")
            c_subj = l2.text_input("Subject", placeholder="Human Male")
            c_cause = l3.text_input("Cause", placeholder="Blunt force")
            
            log_text = f"\n\n**Case {c_num}.** {c_subj}. **Cause:** {c_cause}. *Note: The Guild are idiots.*"
            if st.button("🖊️ Append to Journal"):
                g['bio']['backstory'] += log_text
                save_character(g)
                st.rerun()

with st_c3:
    # Class Features Header
    st.subheader("📜 Class & Racial Features")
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

with st_c4:
    # Inventory Header
    st.subheader("🎒 Equipment & Loot")
    
    # --- 🪙 WEALTH & CAPITAL MANAGEMENT ---
    # Safely read the gold pieces from JSON, default to 0 if missing
    current_gp = g.get('wealth', {}).get('gp', 0)

    # Create a clean, structural layout for financial adjustments
    w_col1, w_col2 = st.columns([1, 2])

    with w_col1:
        st.metric(label="Total Wealth", value=f"{current_gp} gp")

    with w_col2:
        # Transaction input
        gold_delta = st.number_input("Transaction Amount (gp)", min_value=0, value=0, step=1, key="gold_transaction")
        
        btn_col1, btn_col2 = st.columns(2)
        with btn_col1:
            if st.button("➕ Add Gold", use_container_width=True, disabled=gold_delta == 0):
                if 'wealth' not in g:
                    g['wealth'] = {"gp": 0}
                g['wealth']['gp'] += gold_delta
                save_character(g)
                st.toast(f"Deposited {gold_delta} gp into assets.")
                st.rerun()
                
        with btn_col2:
            can_afford = current_gp >= gold_delta
            if st.button("➖ Spend Gold", use_container_width=True, disabled=gold_delta == 0 or not can_afford):
                g['wealth']['gp'] -= gold_delta
                save_character(g)
                st.toast(f"Withdrew {gold_delta} gp for expenses.")
                st.rerun()

    st.divider()

    # ⚖️ Weight Header & Capacity Calculations
    current_weight = calculate_total_weight(g['inventory'])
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

    # 🎒 Item List (Surgically secured index checking)
    items_to_remove = None
    
    for i, item in enumerate(g['inventory']):
        cols = st.columns([3, 1, 1, 1])
        cols[0].write(f"**{item['name']}**")
        cols[1].write(f"{item['weight']} lbs")
        
        # Quantity management
        new_qty = cols[2].number_input("Qty", value=item.get('quantity', 1), key=f"qty_{i}", min_value=0)
        
        # Catch if a row needs deletion
        if cols[3].button("🗑️", key=f"del_{i}") or (new_qty == 0):
            items_to_remove = i
            
        # Update quantity in real-time if changed
        elif new_qty != item.get('quantity', 1):
            g['inventory'][i]['quantity'] = new_qty
            save_character(g)
            st.rerun()
            
    # Safely handle the deletion outside of the active layout loop
    if items_to_remove is not None:
        g['inventory'].pop(items_to_remove)
        save_character(g)
        st.rerun()

with st_c5:

    # Define the path to your new markdown file
    BACKSTORY_FILE = os.path.join("data", "backstory.md")

    # Ensure the file exists so the app doesn't crash
    if not os.path.exists(BACKSTORY_FILE):
        with open(BACKSTORY_FILE, "w", encoding="utf-8") as f:
            f.write("Gaius's clinical history and eldritch encounters will be recorded here.")

    # Read the file
    with open(BACKSTORY_FILE, "r", encoding="utf-8") as f:
        backstory_text = f.read()
    #backstory
    # --- THE UI DISPLAY ---
    st.subheader("📖 Case File: Gaius")

    # An elegant toggle so you can edit the text directly inside the app!
    edit_lore = st.toggle("✏️ Edit Case File")

    if edit_lore:
        # Edit Mode
        new_backstory = st.text_area("Edit Backstory (Markdown supported)", value=backstory_text, height=500)
        
        if st.button("💾 Save to Archive", use_container_width=True):
            with open(BACKSTORY_FILE, "w", encoding="utf-8") as f:
                f.write(new_backstory)
            st.success("Case file updated.")
            st.rerun()
    else:
        # Read Mode (Renders beautifully with Markdown formatting)
        st.markdown(backstory_text)

    st.divider()
    st.subheader("Connections & Allies")
    st.markdown(f"""
    > {g['bio']['allies']}
    """)
    st.markdown(f"""
    > {g['bio']['enemies']}
    """)
    st.markdown(f"""    
    > {g['bio']['organizations']}
    """)

    st.divider()

    # Editable Notes Section for ongoing adventure details
    st.subheader("📓 Journal")
    current_notes = st.text_area(
        "Observation Log:", 
        value=g['bio'].get('notes', ""), 
        height=300,
        placeholder="Record new anatomical findings or strange occurrences here..."
    )
    
    if st.button("💾 Commit to Records"):
        g['bio']['notes'] = current_notes
        save_character(g)
        st.success("The journal has been updated.")

