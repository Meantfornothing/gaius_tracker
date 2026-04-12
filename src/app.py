# src/app.py

import streamlit as st
from data_manager import save_character, load_character
from logic import (get_modifier, calculate_spell_stats, 
                  calculate_all_skills, calculate_saves, short_rest, long_rest, calculate_total_weight, update_hp_callback)
from constants import SPELL_LIBRARY, ACTION_DATA, CONDITION_DATA
import random
import os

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
    
    # HP Management
    st.number_input(
        "Current HP",
        min_value=0,
        max_value=g['vitals']['hp_max'],
        value=g['vitals']['hp_current'],
        step=1,
        key="hp_input",          # This name MUST match the one in logic.py
        on_change=update_hp_callback  # This triggers the save BEFORE the rerun
    )
        
    st.write(f"AC: {g['vitals']['ac']}")
    st.write(f"**Passive Perception:** {10 + 1}") # 10 + WIS mod
    st.write(f"**Initiative:** +2") # DEX mod
    st.write(f"**Speed:** {g['vitals']['speed']} ft")
    st.write(f"**Spell Save DC:** {spell_stats['dc']}")
    st.write(f"**Spell Attack Bonus:** +{spell_stats['attack']}")
    st.write(f"**Hit Dice:** {g['vitals']['hit_dice_current']} / {g['vitals']['hit_dice_max']} (d8)")
    # Under your Hit Dice display
    if st.button("🩹 Spend Hit Die to Heal", disabled=g['vitals']['hit_dice_current'] <= 0):
        # Roll 1d8 + CON Modifier (Gaius has +2 CON)
        roll = random.randint(1, 8)
        con_mod = 2
        total_healing = roll + con_mod
        
        # Apply healing
        g['vitals']['hit_dice_current'] -= 1
        g['vitals']['hp_current'] = min(g['vitals']['hp_max'], g['vitals']['hp_current'] + total_healing)
        
        save_character(g)
        st.toast(f"Rolled {roll} + 2! Healed for {total_healing} HP.")
        st.rerun()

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
    c_bs1.write(f"Bard Slots: **{g['resources']['slots_bard_l1']} / 2**")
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
    if st.button("☕ Short Rest", use_container_width=True):
        # Pact slots return on Short Rest
        g['resources']['slots_pact_l1'] = 1
        save_character(g)
        st.success("The Archive is replenished.")
        st.rerun()
        
    if st.button("🛌 Long Rest", use_container_width=True):
        # 1. Reset HP and Spell Slots
        g['vitals']['hp_current'] = g['vitals']['hp_max']
        g['resources']['slots_bard_l1'] = 2
        g['resources']['slots_pact_l1'] = 1
        g['resources']['bardic_inspiration'] = 3
        
        # 2. Regain Hit Dice (Official Rule: Regain half of max, min 1)
        regain_amount = max(1, g['vitals']['hit_dice_max'] // 2)
        
        # Update current Hit Dice, but don't exceed the maximum
        g['vitals']['hit_dice_current'] = min(
            g['vitals']['hit_dice_max'], 
            g['vitals']['hit_dice_current'] + regain_amount
        )
        
        save_character(g)
        st.success(f"Restored! Regained {regain_amount} Hit Die.")
        st.rerun()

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
    st_m1, st_m2, st_m3 = st.tabs([
        "⚔️ Actions", "🤒 Conditions", "🖼️ Media"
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

with st_c5:
    #backstory
    st.subheader(f"📖 The Records of Gaius")
    # Display the full backstory in a styled block
    st.subheader("Background & History")
    st.markdown(f"""
    > {g['bio']['backstory']}
    """)
    st.markdown(f"""    
    > {g['bio']['other']}
    """)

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

