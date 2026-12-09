# src/constants.py
import json
import os

_BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_SPELLS_PATH = os.path.join(_BASE_DIR, "data", "spells.json")
_SPELLS_EXAMPLE_PATH = os.path.join(_BASE_DIR, "data", "spells.example.json")


def _load_spell_library():
    for path in (_SPELLS_PATH, _SPELLS_EXAMPLE_PATH):
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
    return {}


SPELL_LIBRARY = _load_spell_library()

ACTION_DATA = {
    "Actions": [
        {
            "name": "Attack",
            "desc": "Make one melee or ranged attack."
        },
        {
            "name": "Cast a Spell",
            "desc": "Cast a spell with a casting time of 1 action."
        },
        {
            "name": "Dash",
            "desc": "Gain extra movement equal to your speed for the current turn."
        },
        {
            "name": "Disengage",
            "desc": "Your movement doesn't provoke opportunity attacks for the rest of the turn."
        },
        {
            "name": "Dodge",
            "desc": "Until your next turn, attack rolls against you have disadvantage if you can see the attacker, and you make DEX saves with advantage."
        },
        {
            "name": "Help",
            "desc": "Give an ally advantage on an ability check or the next attack roll against a target within 5ft of you."
        },
        {
            "name": "Hide",
            "desc": "Make a Dexterity (Stealth) check to attempt to hide."
        },
        {
            "name": "Ready",
            "desc": "Choose a trigger and a response action to take as a reaction."
        },
        {
            "name": "Search/Use Object",
            "desc": "Devote your attention to finding something or interact with a second object (first is free)."
        }
    ],
    "Bonus Actions": [
        {
            "name": "Offhand Attack",
            "desc": "If you attack with a Light weapon, attack with a different Light weapon in your other hand (no ability mod to damage)."
        },
        {
            "name": "Cast a Spell",
            "desc": "Cast a spell with a casting time of 1 bonus action (cannot cast a Level 1+ spell with your Action if you do this)."
        },
        {
            "name": "Class Features",
            "desc": "Use bonus-action class features and abilities."
        }
    ],
    "Reactions": [
        {
            "name": "Opportunity Attack",
            "desc": "Attack a creature that leaves your reach without disengaging."
        },
        {
            "name": "Readied Action",
            "desc": "Take the action you set up with your Ready action."
        },
        {
            "name": "Cast a Spell",
            "desc": "Cast a spell with a casting time of 1 reaction."
        }
    ],
    "Movement": [
        {
            "name": "Move",
            "desc": "Move up to your speed (30ft)."
        },
        {
            "name": "Climb/Swim",
            "desc": "Costs 1 extra foot per foot moved (Half speed)."
        },
        {
            "name": "Drop Prone",
            "desc": "Costs 0ft. Attacks within 5ft have advantage; others have disadvantage. Your attacks have disadvantage."
        },
        {
            "name": "Stand Up",
            "desc": "Costs half your movement speed."
        }
    ]
}

CONDITION_DATA = {
    "Blinded": "You can't see. Attack rolls against you have advantage; your attack rolls have disadvantage.",
    "Charmed": "You can't attack the charmer. The charmer has advantage on social interactions with you.",
    "Deafened": "You can't hear and automatically fail ability checks that require hearing.",
    "Frightened": "Disadvantage on ability checks and attack rolls while the source of fear is in sight. You can't willingly move closer to it.",
    "Grappled": "Your speed becomes 0. It ends if the grappler is incapacitated or you are moved out of reach.",
    "Incapacitated": "You can't take actions or reactions.",
    "Invisible": "Attack rolls against you have disadvantage; your attack rolls have advantage. You are heavily obscured.",
    "Paralyzed": "Incapacitated. You can't move or speak. Attacks within 5ft are automatic critical hits. Fail STR and DEX saves.",
    "Petrified": "Transformed into inanimate substance. You weigh 10x more and stop aging. Resistance to all damage.",
    "Poisoned": "You have disadvantage on attack rolls and ability checks.",
    "Prone": "Your only movement is crawling. Disadvantage on attack rolls. Attacks within 5ft have advantage; others have disadvantage.",
    "Restrained": "Speed 0. Attack rolls against you have advantage; your attack rolls have disadvantage. Fail DEX saves.",
    "Stunned": "Incapacitated, can't move, and can speak only falteringly. Fail STR and DEX saves. Attack rolls against you have advantage.",
    "Unconscious": "Incapacitated, can't move or speak. You drop whatever you're holding and fall prone. Fail STR and DEX saves. Attacks within 5ft are crits."
}
