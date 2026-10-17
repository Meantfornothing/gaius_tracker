import json
import os
import streamlit as st
# This ensures the path is always correct relative to the script location
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "gaius_data.json")


def get_modifier(score):
    """Standard D&D Ability Score to Modifier conversion."""
    return (score - 10) // 2

def get_proficiency_bonus(levels):
    """
    Automates proficiency scaling.
    Levels 1-4: +2 | 5-8: +3 | 9-12: +4 | 13-16: +5 | 17-20: +6
    """
    total_level = sum(levels.values())
    if total_level < 5:
        return 2
    elif total_level < 9:
        return 3
    elif total_level < 13:
        return 4
    elif total_level < 17:
        return 5
    return 6

def calculate_spell_stats(char_data):
    """
    Calculates Spell DC and Attack Bonus based on Charisma.
    For Gaius: 17 CHA (+3) and +2 Prof = DC 13, Attack +5.
    """
    cha_score = char_data['stats']['CHA'] # 17 [cite: 338]
    cha_mod = get_modifier(cha_score)      # +3 [cite: 339]
    prof = get_proficiency_bonus(char_data['levels']) # +2 [cite: 356]
    
    return {
        "dc": 8 + prof + cha_mod,       # Result: 13 [cite: 357]
        "attack": prof + cha_mod        # Result: +5 [cite: 502, 503]
    }

def short_rest(char_data, healing_amount=0):
    """Recovers Pact Magic slots and applies Hit Dice healing."""
    # Read the max pact slots, defaulting to 1 if it somehow isn't set
    pact_l1_max = char_data["resources"].get("slots_pact_l1_max", 1)
    char_data["resources"]["slots_pact_l1"] = pact_l1_max 
    
    # Process healing
    if healing_amount > 0:
        current = char_data["vitals"]["hp_current"]
        maximum = char_data["vitals"]["hp_max"]
        char_data["vitals"]["hp_current"] = min(current + healing_amount, maximum)
        
    if "channeled_spirit" in char_data:
        char_data["channeled_spirit"] = None
        
    return char_data

def long_rest(char_data):
    """Fully recovers HP, Bard Slots, Pact Slots, Hit Dice, and Inspiration."""
    char_data["vitals"]["hp_current"] = char_data["vitals"]["hp_max"]
    
    # Safely recover spell slots to their dynamically set maximums
    char_data["resources"]["slots_bard_l1"] = char_data["resources"].get("slots_bard_l1_max", 2)
    char_data["resources"]["slots_pact_l1"] = char_data["resources"].get("slots_pact_l1_max", 1)
    char_data["resources"]["slots_bard_l2"] = char_data["resources"].get("slots_bard_l2_max", 0)
    char_data["resources"]["slots_pact_l2"] = char_data["resources"].get("slots_pact_l2_max", 0)
    
    char_data["resources"]["bardic_inspiration"] = 3 # Stays at 3 until CHA increases or Bard 5
    
    hd_max = char_data["vitals"].get("hit_dice_max", 1)
    hd_current = char_data["vitals"].get("hit_dice_current", 0)
    regain_amount = max(1, hd_max // 2)
    char_data["vitals"]["hit_dice_current"] = min(hd_max, hd_current + regain_amount)
    
    if "channeled_spirit" in char_data:
        char_data["channeled_spirit"] = None
    
    return char_data

def calculate_saves(char_data):
    """Calculates all 6 saving throw bonuses[cite: 302]."""
    prof = get_proficiency_bonus(char_data['levels'])
    saves = {}
    for stat in ["STR", "DEX", "CON", "INT", "WIS", "CHA"]:
        base_mod = get_modifier(char_data['stats'][stat])
        bonus = base_mod + (prof if stat in char_data['proficiencies']['saves'] else 0)
        saves[stat] = bonus
    return saves

def calculate_all_skills(char_data):
    """Calculates all 18 standard D&D skills with proficiency, expertise, and Jack of All Trades."""
    prof = get_proficiency_bonus(char_data['levels'])
    expertise_skills = char_data.get('proficiencies', {}).get('expertise', [])
    prof_skills = char_data.get('proficiencies', {}).get('skills', [])
    skill_map = {
        "Acrobatics": "DEX", "Animal Handling": "WIS", "Arcana": "INT",
        "Athletics": "STR", "Deception": "CHA", "History": "INT",
        "Insight": "WIS", "Intimidation": "CHA", "Investigation": "INT",
        "Medicine": "WIS", "Nature": "INT", "Perception": "WIS",
        "Performance": "CHA", "Persuasion": "CHA", "Religion": "INT",
        "Sleight of Hand": "DEX", "Stealth": "DEX", "Survival": "WIS"
    }
    skills = {}
    for skill, stat in skill_map.items():
        base_mod = get_modifier(char_data['stats'][stat])
        is_expert = skill in expertise_skills
        is_prof = skill in prof_skills
        # Expertise (doubled proficiency), standard proficiency, or Jack of All Trades (Bard 2+)
        if is_expert:
            skills[skill] = {"bonus": base_mod + (prof * 2), "prof": "◆"}
        elif is_prof:
            skills[skill] = {"bonus": base_mod + prof, "prof": "●"}
        elif char_data['levels'].get('Bard', 0) >= 2:
            skills[skill] = {"bonus": base_mod + (prof // 2), "prof": "○"}
        else:
            skills[skill] = {"bonus": base_mod, "prof": " "}
    return skills

def calculate_total_weight(inventory):
    """Calculates weight while accounting for quantity."""
    # We use .get() for weight just in case an item is missing that key
    return sum(item.get('weight', 0) * item.get('quantity', 1) for item in inventory)

def update_hp_callback():
    """Updates the character data and saves to disk immediately."""
    # We grab the character object from session state
    g = st.session_state.gaius
    
    # We grab the new value from the widget's unique KEY
    # (We will set this key to 'hp_input' in app.py)
    new_val = st.session_state.hp_input
    
    # Update and save
    g['vitals']['hp_current'] = new_val
    # Assuming save_character is also in logic.py or imported there
    from data_manager import save_character # adjust based on where your save func is
    save_character(g)