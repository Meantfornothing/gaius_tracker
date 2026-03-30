# src/constants.py

SPELL_LIBRARY = {
    "Bard": {
        "Cantrips": [
            {"name": "Blade Ward", "school": "Abjuration", "time": "1 Action", "range": "Self", "comp": "V, S", "duration": "1 round", "desc": "Gain resistance to bludgeoning, piercing, and slashing damage from weapon attacks until the end of your next turn."},
            {"name": "Dancing Lights", "school": "Evocation", "time": "1 Action", "range": "120 ft", "comp": "V, S, M", "duration": "Conc, 1 min", "desc": "Create four torch-sized lights that hover in the air. You can move them 60ft as a bonus action."},
            {"name": "Friends", "school": "Enchantment", "time": "1 Action", "range": "Self", "comp": "S, M", "duration": "Conc, 1 min", "desc": "Advantage on CHA checks against one non-hostile creature. It becomes hostile when the spell ends."},
            {"name": "Light", "school": "Evocation", "time": "1 Action", "range": "Touch", "comp": "V, M", "duration": "1 hour", "desc": "Touch an object to make it shed bright light in a 20ft radius and dim light for another 20ft."},
            {"name": "Mage Hand", "school": "Conjuration", "time": "1 Action", "range": "30 ft", "comp": "V, S", "duration": "1 min", "desc": "A spectral hand that can carry 10 lbs and manipulate objects from a distance."},
            {"name": "Mending", "school": "Transmutation", "time": "1 min", "range": "Touch", "comp": "V, S, M", "duration": "Instant", "desc": "Repair a single break or tear in an object, such as a broken key or a leaking wineskin."},
            {"name": "Message", "school": "Transmutation", "time": "1 Action", "range": "120 ft", "comp": "V, S, M", "duration": "1 round", "desc": "Point at a creature and whisper a message that only they can hear. They can whisper a reply."},
            {"name": "Minor Illusion", "school": "Illusion", "time": "1 Action", "range": "30 ft", "comp": "S, M", "duration": "1 min", "desc": "Create a sound or an image of an object that fits in a 5ft cube."},
            {"name": "Prestidigitation", "school": "Transmutation", "time": "1 Action", "range": "10 ft", "comp": "V, S", "duration": "1 hour", "desc": "Perform minor tricks: clean items, light candles, create a scent, or warm a meal."},
            {"name": "Thunderclap", "school": "Evocation", "time": "1 Action", "range": "5 ft", "comp": "S", "duration": "Instant", "desc": "Creatures within 5ft take 1d6 thunder damage if they fail a CON save."},
            {"name": "True Strike", "school": "Divination", "time": "1 Action", "range": "30 ft", "comp": "S", "duration": "Conc, 1 round", "desc": "Gain advantage on your first attack roll against the target on your next turn."},
            {"name": "Vicious Mockery", "school": "Enchantment", "time": "1 Action", "range": "60 ft", "comp": "V", "duration": "Instant", "desc": "Insult a target. They take 1d4 psychic damage and have disadvantage on their next attack (WIS save)."}
        ],
        "Level 1": [
            {"name": "Animal Friendship", "school": "Enchantment", "time": "1 Action", "range": "30 ft", "comp": "V, S, M", "duration": "24 hours", "desc": "Convince a beast that you mean it no harm. Target must have INT 3 or lower."},
            {"name": "Bane", "school": "Enchantment", "time": "1 Action", "range": "30 ft", "comp": "V, S, M", "duration": "Conc, 1 min", "desc": "Up to 3 creatures subtract 1d4 from attack rolls and saving throws (CHA save)."},
            {"name": "Charm Person", "school": "Enchantment", "time": "1 Action", "range": "30 ft", "comp": "V, S", "duration": "1 hour", "desc": "A humanoid regards you as a friendly acquaintance (WIS save)."},
            {"name": "Color Spray", "school": "Illusion", "time": "1 Action", "range": "Self (15ft cone)", "comp": "V, S, M", "duration": "1 round", "desc": "Creatures in range are blinded by a flash of light (DEX save)."},
            {"name": "Command", "school": "Enchantment", "time": "1 Action", "range": "60 ft", "comp": "V", "duration": "1 round", "desc": "Issue a one-word command (e.g., 'Drop' or 'Flee') that the target must obey (WIS save)."},
            {"name": "Comprehend Languages", "school": "Divination", "time": "1 Action", "range": "Self", "comp": "V, S, M", "duration": "1 hour", "desc": "Understand the literal meaning of any spoken or written language you see/hear."},
            {"name": "Cure Wounds", "school": "Evocation", "time": "1 Action", "range": "Touch", "comp": "V, S", "duration": "Instant", "desc": "A creature regains 1d8 + CHA modifier (+3) hit points."},
            {"name": "Detect Magic", "school": "Divination", "time": "1 Action", "range": "Self", "comp": "V, S", "duration": "Conc, 10 mins", "desc": "Sense the presence of magic within 30ft and see the school of magic."},
            {"name": "Disguise Self", "school": "Illusion", "time": "1 Action", "range": "Self", "comp": "V, S", "duration": "1 hour", "desc": "Change your physical appearance, including clothes and equipment."},
            {"name": "Dissonant Whispers", "school": "Enchantment", "time": "1 Action", "range": "60 ft", "comp": "V", "duration": "Instant", "desc": "Whisper discord. Target takes 3d6 psychic and must run away (WIS save)."},
            {"name": "Earth Tremor", "school": "Evocation", "time": "1 Action", "range": "10 ft", "comp": "V, S", "duration": "Instant", "desc": "Creatures within 10ft take 1d6 bludgeoning and are knocked prone (DEX save)."},
            {"name": "Faerie Fire", "school": "Evocation", "time": "1 Action", "range": "60 ft", "comp": "V", "duration": "Conc, 1 min", "desc": "Objects/creatures in a 20ft cube glow; attacks against them have advantage."},
            {"name": "Feather Fall", "school": "Transmutation", "time": "1 Reaction", "range": "60 ft", "comp": "V, M", "duration": "1 min", "desc": "Slow the fall of up to 5 creatures. They take no falling damage."},
            {"name": "Healing Word", "school": "Evocation", "time": "1 Bonus Action", "range": "60 ft", "comp": "V", "duration": "Instant", "desc": "A creature regains 1d4 + CHA modifier (+3) hit points."},
            {"name": "Heroism", "school": "Enchantment", "time": "1 Action", "range": "Touch", "comp": "V, S", "duration": "Conc, 1 min", "desc": "Creature immune to fear and gains 3 temp HP at the start of each of its turns."},
            {"name": "Identify", "school": "Divination", "time": "1 min", "range": "Touch", "comp": "V, S, M", "duration": "Instant", "desc": "Learn the properties of a magic item or the spells affecting a creature."},
            {"name": "Illusory Script", "school": "Illusion", "time": "1 min", "range": "Touch", "comp": "S, M", "duration": "10 days", "desc": "Write a message that only certain creatures can read."},
            {"name": "Longstrider", "school": "Transmutation", "time": "1 Action", "range": "Touch", "comp": "V, S, M", "duration": "1 hour", "desc": "Increase a creature's speed by 10 feet for the duration."},
            {"name": "Silent Image", "school": "Illusion", "time": "1 Action", "range": "60 ft", "comp": "V, S, M", "duration": "Conc, 10 mins", "desc": "Create a visual illusion of an object or creature within a 15ft cube."},
            {"name": "Silvery Barbs", "school": "Enchantment", "time": "1 Reaction", "range": "60 ft", "comp": "V", "duration": "Instant", "desc": "Force a successful roll to be rerolled. Give another creature advantage on its next roll."},
            {"name": "Sleep", "school": "Enchantment", "time": "1 Action", "range": "90 ft", "comp": "V, S, M", "duration": "1 min", "desc": "Roll 5d8; the total is the HP of creatures you can put to sleep."},
            {"name": "Speak with Animals", "school": "Divination", "time": "1 Action", "range": "Self", "comp": "V, S", "duration": "10 mins", "desc": "You can communicate with beasts for the duration."},
            {"name": "Tasha's Hideous Laughter", "school": "Enchantment", "time": "1 Action", "range": "30 ft", "comp": "V, S, M", "duration": "Conc, 1 min", "desc": "Target falls prone and becomes incapacitated with laughter (WIS save)."},
            {"name": "Thunderwave", "school": "Evocation", "time": "1 Action", "range": "Self (15ft cube)", "comp": "V, S", "duration": "Instant", "desc": "2d8 thunder damage and push creatures 10ft away (CON save)."},
            {"name": "Unseen Servant", "school": "Conjuration", "time": "1 Action", "range": "60 ft", "comp": "V, S, M", "duration": "1 hour", "desc": "Create an invisible force that performs simple tasks at your command."}
        ]
    },
    "Warlock": {
        "Cantrips": [
            {"name": "Spare the Dying", "school": "Necromancy", "time": "1 Action", "range": "15 ft", "comp": "V, S", "duration": "Instant", "desc": "Stabilize a creature at 0 HP. If it's already stable, it regains 1 HP."},
            {"name": "Blade Ward", "school": "Abjuration", "time": "1 Action", "range": "Self", "comp": "V, S", "duration": "1 round", "desc": "Gain resistance to bludgeoning, piercing, and slashing damage from weapon attacks."},
            {"name": "Booming Blade", "school": "Evocation", "time": "1 Action", "range": "Self (5-foot radius)", "comp": "S, M", "duration": "1 round", "desc": "Melee attack; if target moves before your next turn, it takes 1d8 thunder damage."},
            {"name": "Chill Touch", "school": "Necromancy", "time": "1 Action", "range": "120 feet", "comp": "V, S", "duration": "1 round", "desc": "1d8 necrotic damage and target can't regain HP until your next turn."},
            {"name": "Create Bonfire", "school": "Conjuration", "time": "1 Action", "range": "60 Feet", "comp": "V, S", "duration": "Conc, 1 min", "desc": "Create a 5ft cube of fire. Creatures entering/ending turn there take 1d8 fire damage (DEX save)."},
            {"name": "Eldritch Blast", "school": "Evocation", "time": "1 Action", "range": "120 Feet", "comp": "V, S", "duration": "Instant", "desc": "A beam of crackling energy. Make a ranged spell attack for 1d10 force damage."},
            {"name": "Friends", "school": "Enchantment", "time": "1 Action", "range": "Self", "comp": "S, M", "duration": "Conc, 1 min", "desc": "Advantage on CHA checks against one non-hostile creature. It becomes hostile after."},
            {"name": "Frostbite", "school": "Evocation", "time": "1 Action", "range": "60 feet", "comp": "V, S", "duration": "Instant", "desc": "1d6 cold damage and disadvantage on next weapon attack roll (CON save)."},
            {"name": "Green-Flame Blade", "school": "Evocation", "time": "1 Action", "range": "Self (5-foot radius)", "comp": "S, M", "duration": "Instant", "desc": "Melee attack; green fire leaps to a second creature for extra fire damage."},
            {"name": "Infestation", "school": "Conjuration", "time": "1 Action", "range": "30 feet", "comp": "V, S, M", "duration": "Instant", "desc": "1d6 poison damage and target moves in a random direction (CON save)."},
            {"name": "Lightning Lure", "school": "Evocation", "time": "1 Action", "range": "Self (15-foot radius)", "comp": "V", "duration": "Instant", "desc": "Pull a target 10ft toward you. If they end within 5ft, they take 1d8 lightning damage."},
            {"name": "Mage Hand", "school": "Conjuration", "time": "1 Action", "range": "30 feet", "comp": "V, S", "duration": "1 min", "desc": "A spectral hand that can manipulate objects, open doors, or stow items up to 10 lbs."},
            {"name": "Magic Stone", "school": "Transmutation", "time": "1 Bonus Action", "range": "Touch", "comp": "V, S", "duration": "1 min", "desc": "Touch 3 stones; they can be thrown (60ft) for 1d6 + CHA modifier bludgeoning damage."},
            {"name": "Mind Sliver", "school": "Enchantment", "time": "1 Action", "range": "60 feet", "comp": "V", "duration": "1 round", "desc": "1d6 psychic damage and target subtracts 1d4 from its next saving throw (INT save)."},
            {"name": "Minor Illusion", "school": "Illusion", "time": "1 Action", "range": "30 feet", "comp": "S, M", "duration": "1 min", "desc": "Create a sound or an image of an object within range."},
            {"name": "Poison Spray", "school": "Conjuration", "time": "1 Action", "range": "10 feet", "comp": "V, S", "duration": "Instant", "desc": "1d12 poison damage to a creature within 10 feet (CON save)."},
            {"name": "Prestidigitation", "school": "Transmutation", "time": "1 Action", "range": "10 feet", "comp": "V, S", "duration": "1 hour", "desc": "Perform minor magical tricks: clean/soil items, light/snuff candles, or chill/warm food."},
            {"name": "Sword Burst", "school": "Conjuration", "time": "1 Action", "range": "Self (5-foot radius)", "comp": "V", "duration": "Instant", "desc": "Spectral blades circle you. Creatures within 5ft take 1d6 force damage (DEX save)."},
            {"name": "Thunderclap", "school": "Evocation", "time": "1 Action", "range": "Self (5-foot radius)", "comp": "S", "duration": "Instant", "desc": "Burst of thunder. Creatures within 5ft take 1d6 thunder damage (CON save)."},
            {"name": "Toll the Dead", "school": "Necromancy", "time": "1 Action", "range": "60 feet", "comp": "V, S", "duration": "Instant", "desc": "1d8 necrotic damage, or 1d12 if the target is missing any hit points (WIS save)."},
            {"name": "True Strike", "school": "Divination", "time": "1 Action", "range": "30 feet", "comp": "S", "duration": "Conc, 1 round", "desc": "Gain advantage on your first attack roll against the target on your next turn."}
        ],
            "Level 1": [
            {"name": "Armor of Agathys", "school": "Abjuration", "time": "1 Action", "range": "Self", "comp": "V, S, M", "duration": "1 hour", "desc": "Gain 5 temp HP. While active, if hit with melee, attacker takes 5 cold damage."},
            {"name": "Arms of Hadar", "school": "Conjuration", "time": "1 Action", "range": "Self (10-foot radius)", "comp": "V, S", "duration": "Instant", "desc": "2d6 necrotic damage and target cannot take reactions until its next turn (STR save)."},
            {"name": "Cause Fear", "school": "Necromancy", "time": "1 Action", "range": "60 feet", "comp": "V, S", "duration": "Conc, 1 min", "desc": "Target becomes Frightened of you for the duration (WIS save)."},
            {"name": "Charm Person", "school": "Enchantment", "time": "1 Action", "range": "30 feet", "comp": "V, S", "duration": "1 hour", "desc": "Target is charmed by you until the spell ends or you/allies do it harm (WIS save)."},
            {"name": "Comprehend Languages", "school": "Divination", "time": "1 Action", "range": "Self", "comp": "V, S, M", "duration": "1 hour", "desc": "Understand the literal meaning of any spoken or written language you see/hear."},
            {"name": "Distort Value", "school": "Illusion", "time": "1 Minute", "range": "Touch", "comp": "V", "duration": "8 hours", "desc": "Double or halve the perceived value of an object no larger than a 1ft cube."},
            {"name": "Expeditious Retreat", "school": "Transmutation", "time": "1 Bonus Action", "range": "Self", "comp": "V, S", "duration": "Conc, 10 mins", "desc": "You can take the Dash action as a bonus action on this turn and subsequent turns."},
            {"name": "Hellish Rebuke", "school": "Evocation", "time": "1 Reaction", "range": "60 feet", "comp": "V, S", "duration": "Instant", "desc": "Trigger: taking damage. Target takes 2d10 fire damage (DEX save for half)."},
            {"name": "Hex", "school": "Enchantment", "time": "1 Bonus Action", "range": "90 feet", "comp": "V, S, M", "duration": "Conc, 1 hour", "desc": "Deal extra 1d6 necrotic damage on hits. Target has disadvantage on one ability check type."},
            {"name": "Illusory Script", "school": "Illusion", "time": "1 Minute", "range": "Touch", "comp": "S, M", "duration": "10 days", "desc": "Write a message that only certain creatures can read; others see different text."},
            {"name": "Ray of Sickness", "school": "Necromancy", "time": "1 Action", "range": "60 feet", "comp": "V, S", "duration": "Instant", "desc": "1d8 poison damage and target is poisoned until end of your next turn (CON save)."},
            {"name": "Protection from Evil and Good", "school": "Abjuration", "time": "1 Action", "range": "Touch", "comp": "V, S, M", "duration": "Conc, 10 mins", "desc": "Aberrations, celestials, elementals, fey, fiends, and undead have disadvantage attacking target."},
            {"name": "Unseen Servant", "school": "Conjuration", "time": "1 Action", "range": "60 feet", "comp": "V, S, M", "duration": "1 hour", "desc": "Create an invisible, mindless force that performs simple tasks at your command."},
            {"name": "Witch Bolt", "school": "Evocation", "time": "1 Action", "range": "30 feet", "comp": "V, S, M", "duration": "Conc, 1 min", "desc": "1d12 lightning damage initially; use Action on later turns to deal 1d12 more automatically."}
        ]
    }
}

ACTION_DATA = {
    "Actions": [
        {"name": "Attack", "desc": "Make one melee or ranged attack."},
        {"name": "Cast a Spell", "desc": "Cast a spell with a casting time of 1 action."},
        {"name": "Dash", "desc": "Gain extra movement equal to your speed for the current turn."},
        {"name": "Disengage", "desc": "Your movement doesn't provoke opportunity attacks for the rest of the turn."},
        {"name": "Dodge", "desc": "Until your next turn, attack rolls against you have disadvantage if you can see the attacker, and you make DEX saves with advantage."},
        {"name": "Help", "desc": "Give an ally advantage on an ability check or the next attack roll against a target within 5ft of you."},
        {"name": "Hide", "desc": "Make a Dexterity (Stealth) check to attempt to hide."},
        {"name": "Ready", "desc": "Choose a trigger and a response action to take as a reaction."},
        {"name": "Search/Use Object", "desc": "Devote your attention to finding something or interact with a second object (first is free)."}
    ],
    "Bonus Actions": [
        {"name": "Offhand Attack", "desc": "If you attack with a Light weapon, attack with a different Light weapon in your other hand (no ability mod to damage)."},
        {"name": "Cast a Spell", "desc": "Cast a spell with a casting time of 1 bonus action (cannot cast a Level 1+ spell with your Action if you do this)."},
        {"name": "Class Features", "desc": "Use features like **Bardic Inspiration** or **Hex**."}
    ],
    "Reactions": [
        {"name": "Opportunity Attack", "desc": "Attack a creature that leaves your reach without disengaging."},
        {"name": "Readied Action", "desc": "Take the action you set up with your Ready action."},
        {"name": "Cast a Spell", "desc": "Cast a spell with a reaction time (e.g., **Hellish Rebuke**, **Silvery Barbs**)."}
    ],
    "Movement": [
        {"name": "Move", "desc": "Move up to your speed (30ft)."},
        {"name": "Climb/Swim", "desc": "Costs 1 extra foot per foot moved (Half speed)."},
        {"name": "Drop Prone", "desc": "Costs 0ft. Attacks within 5ft have advantage; others have disadvantage. Your attacks have disadvantage."},
        {"name": "Stand Up", "desc": "Costs half your movement speed."}
    ]
}

# src/constants.py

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