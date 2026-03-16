import json
import os

DATA_PATH = "data/gaius_data.json"



def get_modifier(score):
    """Standard D&D Ability Score to Modifier conversion."""
    return (score - 10) // 2

def get_proficiency_bonus(levels):
    """
    Automates proficiency scaling.
    Levels 1-4: +2 | 5-8: +3 | etc.
    """
    total_level = sum(levels.values())
    if total_level < 5:
        return 2
    elif total_level < 9:
        return 3
    return 4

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

def calculate_skills(char_data):
    """
    Automates skill bonuses. Handles proficiency and Jack of All Trades.
    """
    prof = get_proficiency_bonus(char_data['levels'])
    skills = {}
    
    # This is a mapping of which stat governs which skill
    skill_map = {
        "Acrobatics": "DEX", "Deception": "CHA", 
        "Insight": "WIS", "Performance": "CHA", "Persuasion": "CHA"
    }
    
    for skill, stat in skill_map.items():
        base_mod = get_modifier(char_data['stats'][stat])
        
        # Add Proficiency if in the list
        if skill in char_data['proficiencies']['skills']:
            skills[skill] = base_mod + prof
        # Jack of All Trades (Unlock at Bard Level 2)
        elif char_data['levels'].get('Bard', 0) >= 2:
            skills[skill] = base_mod + (prof // 2)
        else:
            skills[skill] = base_mod
            
    return skills

# src/logic.py

def short_rest(char_data):
    """
    Gaius recovers Pact Magic slots on a short rest.
    He can also spend Hit Dice (manual entry in your app).
    """
    # Warlock Level 1 provides 1 Pact Slot
    char_data["resources"]["slots_pact_l1"] = 1 
    return char_data

def long_rest(char_data):
    """
    Gaius fully recovers: HP, Bard Slots, Pact Slots, and Inspiration.
    """
    # Recover all HP [cite: 315]
    char_data["vitals"]["hp_current"] = char_data["vitals"]["hp_max"]
    
    # Recover all Spell Slots [cite: 527]
    char_data["resources"]["slots_bard_l1"] = 2
    char_data["resources"]["slots_pact_l1"] = 1
    
    # Recover Bardic Inspiration (resets on Long Rest until Bard lvl 5) [cite: 364]
    char_data["resources"]["bardic_inspiration"] = 3
    
    return char_data