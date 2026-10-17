# src/constants.py

SPELL_LIBRARY = {
    "Bard": {
        "Cantrips": [
            {
                "name": "Blade Ward",
                "school": "Abjuration",
                "time": "Action",
                "range": "Self",
                "comp": "V, S",
                "duration": "Concentration, up to 1 minute",
                "desc": "Whenever a creature makes an attack roll against you before the spell ends, the attacker subtracts 1d4 from the attack roll."
            },
            {
                "name": "Dancing Lights",
                "school": "Illusion",
                "time": "Action",
                "range": "120 feet",
                "comp": "V, S, M (a bit of phosphorus)",
                "duration": "Concentration, up to 1 minute",
                "desc": "You create up to four torch-size lights within range, making them appear as torches, lanterns, or glowing orbs that hover for the duration. Alternatively, you combine the four lights into one glowing Medium form that is vaguely humanlike. Whichever form you choose, each light sheds Dim Light in a 10-foot radius. As a Bonus Action, you can move the lights up to 60 feet to a space within range. A light must be within 20 feet of another light created by this spell, and a light vanishes if it exceeds the spell\u2019s range."
            },
            {
                "name": "Friends",
                "school": "Enchantment",
                "time": "Action",
                "range": "10 feet",
                "comp": "S, M (some makeup)",
                "duration": "Concentration, up to 1 minute",
                "desc": "You magically emanate a sense of friendship toward one creature you can see within range. The target must succeed on a Wisdom saving throw or have the Charmed condition for the duration. The target succeeds automatically if it isn\u2019t a Humanoid, if you\u2019re fighting it, or if you have cast this spell on it within the past 24 hours. The spell ends early if the target takes damage or if you make an attack roll, deal damage, or force anyone to make a saving throw. When the spell ends, the target knows it was Charmed by you."
            },
            {
                "name": "Guidance",
                "school": "Divination",
                "time": "Action",
                "range": "60 feet",
                "comp": "V, S",
                "duration": "Concentration, up to 1 minute",
                "desc": "You touch one willing creature (or a creature within 60 feet via Guiding Whispers). Once before the spell ends, the target can roll 1d4 and add the number rolled to one ability check of its choice. It can roll the die before or after making the ability check. The spell then ends."
            },
            {
                "name": "Light",
                "school": "Evocation",
                "time": "Action",
                "range": "Touch",
                "comp": "V, M (a firefly or phosphorescent moss)",
                "duration": "1 hour",
                "desc": "You touch one Large or smaller object that isn\u2019t being worn or carried by someone else. Until the spell ends, the object sheds Bright Light in a 20-foot radius and Dim Light for an additional 20 feet. The light can be colored as you like. Covering the object with something opaque blocks the light. The spell ends if you cast it again."
            },
            {
                "name": "Mage Hand",
                "school": "Conjuration",
                "time": "Action",
                "range": "30 feet",
                "comp": "V, S",
                "duration": "1 minute",
                "desc": "A spectral, floating hand appears at a point you choose within range. The hand lasts for the duration. The hand vanishes if it is ever more than 30 feet away from you or if you cast this spell again. When you cast the spell, you can use the hand to manipulate an object, open an unlocked door or container, stow or retrieve an item from an open container, or pour the contents out of a vial. As a Magic action on your later turns, you can control the hand thus again. As part of that action, you can move the hand up to 30 feet. The hand can\u2019t attack, activate magic items, or carry more than 10 pounds."
            },
            {
                "name": "Mending",
                "school": "Transmutation",
                "time": "1 minute",
                "range": "Touch",
                "comp": "V, S, M (two lodestones)",
                "duration": "Instantaneous",
                "desc": "This spell repairs a single break or tear in an object you touch, such as a broken chain link, two halves of a broken key, a torn cloak, or a leaking wineskin. As long as the break or tear is no larger than 1 foot in any dimension, you mend it, leaving no trace of the former damage. This spell can physically repair a magic item, but it can\u2019t restore magic to such an object."
            },
            {
                "name": "Message",
                "school": "Transmutation",
                "time": "Action",
                "range": "120 feet",
                "comp": "S, M (a copper wire)",
                "duration": "1 round",
                "desc": "You point toward a creature within range and whisper a message. The target (and only the target) hears the message and can reply in a whisper that only you can hear. You can cast this spell through solid objects if you are familiar with the target and know it is beyond the barrier. Magical silence; 1 foot of stone, metal, or wood; or a thin sheet of lead blocks the spell."
            },
            {
                "name": "Minor Illusion",
                "school": "Illusion",
                "time": "Action",
                "range": "30 feet",
                "comp": "S, M (a bit of fleece)",
                "duration": "1 minute",
                "desc": "You create a sound or an image of an object within range that lasts for the duration. See the descriptions below for the effects of each. The illusion ends if you cast this spell again. If a creature takes a Study action to examine the sound or image, the creature can determine that it is an illusion with a successful Intelligence (Investigation) check against your spell save DC. If a creature discerns the illusion for what it is, the illusion becomes faint to the creature. **Sound.** If you create a sound, its volume can range from a whisper to a scream. It can be your voice, someone else\u2019s voice, a lion\u2019s roar, a beating of drums, or any other sound you choose. The sound continues unabated throughout the duration, or you can make discrete sounds at different times before the spell ends. **Image.** If you create an image of an object\u2014such as a chair, muddy footprints, or a small chest\u2014it must be no larger than a 5-foot Cube. The image can\u2019t create sound, light, smell, or any other sensory effect. Physical interaction with the image reveals it to be an illusion, since things can pass through it."
            },
            {
                "name": "Prestidigitation",
                "school": "Transmutation",
                "time": "Action",
                "range": "10 feet",
                "comp": "V, S",
                "duration": "Up to 1 hour",
                "desc": "You create a magical effect within range. Choose the effect from the options below. If you cast this spell multiple times, you can have up to three of its non-instantaneous effects active at a time. **Sensory Effect.** You create an instantaneous, harmless sensory effect, such as a shower of sparks, a puff of wind, faint musical notes, or an odd odor. **Fire Play.** You instantaneously light or snuff out a candle, a torch, or a small campfire. **Clean or Soil.** You instantaneously clean or soil an object no larger than 1 cubic foot. **Minor Sensation.** You chill, warm, or flavor up to 1 cubic foot of nonliving material for 1 hour. **Magic Mark.** You make a color, a small mark, or a symbol appear on an object or a surface for 1 hour. **Minor Creation.** You create a nonmagical trinket or an illusory image that can fit in your hand. It lasts until the end of your next turn. A trinket can deal no damage and has no monetary worth."
            },
            {
                "name": "Starry Wisp",
                "school": "Evocation",
                "time": "Action",
                "range": "60 feet",
                "comp": "V, S",
                "duration": "Instantaneous",
                "desc": "You launch a mote of light at one creature or object within range. Make a ranged spell attack against the target. On a hit, the target takes 1d8 Radiant damage, and until the end of your next turn, it emits Dim Light in a 10-foot radius and can\u2019t benefit from the Invisible condition. **Cantrip Upgrade.** The damage increases by 1d8 when you reach levels 5 (2d8), 11 (3d8), and 17 (4d8)."
            },
            {
                "name": "Thunderclap",
                "school": "Evocation",
                "time": "Action",
                "range": "Self",
                "comp": "S",
                "duration": "Instantaneous",
                "desc": "Each creature in a 5-foot Emanation originating from you must succeed on a Constitution saving throw or take 1d6 Thunder damage. The spell\u2019s thunderous sound can be heard up to 100 feet away. **Cantrip Upgrade.** The damage increases by 1d6 when you reach levels 5 (2d6), 11 (3d6), and 17 (4d6)."
            },
            {
                "name": "True Strike",
                "school": "Divination",
                "time": "Action",
                "range": "Self",
                "comp": "S, M (a weapon with which you have proficiency and that is worth 1+ CP)",
                "duration": "Instantaneous",
                "desc": "Guided by a flash of magical insight, you make one attack with the weapon used in the spell\u2019s casting. The attack uses your spellcasting ability for the attack and damage rolls instead of using Strength or Dexterity. If the attack deals damage, it can be Radiant damage or the weapon\u2019s normal damage type (your choice). **Cantrip Upgrade.** Whether you deal Radiant damage or the weapon\u2019s normal damage type, the attack deals extra Radiant damage when you reach levels 5 (1d6), 11 (2d6), and 17 (3d6)."
            },
            {
                "name": "Vicious Mockery",
                "school": "Enchantment",
                "time": "Action",
                "range": "60 feet",
                "comp": "V",
                "duration": "Instantaneous",
                "desc": "You unleash a string of insults laced with subtle enchantments at one creature you can see or hear within range. The target must succeed on a Wisdom saving throw or take 1d6 Psychic damage and have Disadvantage on the next attack roll it makes before the end of its next turn. **Cantrip Upgrade.** The damage increases by 1d6 when you reach levels 5 (2d6), 11 (3d6), and 17 (4d6)."
            }
        ],
        "Level 1": [
            {
                "name": "Animal Friendship",
                "school": "Enchantment",
                "time": "Action",
                "range": "30 feet",
                "comp": "V, S, M (a morsel of food)",
                "duration": "24 hours",
                "desc": "Target a Beast that you can see within range. The target must succeed on a Wisdom saving throw or have the Charmed condition for the duration. If you or one of your allies deals damage to the target, the spells ends. **Using a Higher-Level Spell Slot.** You can target one additional Beast for each spell slot level above 1."
            },
            {
                "name": "Bane",
                "school": "Enchantment",
                "time": "Action",
                "range": "30 feet",
                "comp": "V, S, M (a drop of blood)",
                "duration": "Concentration, up to 1 minute",
                "desc": "Up to three creatures of your choice that you can see within range must each make a Charisma saving throw. Whenever a target that fails this save makes an attack roll or a saving throw before the spell ends, the target must subtract 1d4 from the attack roll or save. **Using a Higher-Level Spell Slot.** You can target one additional creature for each spell slot level above 1."
            },
            {
                "name": "Charm Person",
                "school": "Enchantment",
                "time": "Action",
                "range": "30 feet",
                "comp": "V, S",
                "duration": "1 hour",
                "desc": "One Humanoid you can see within range makes a Wisdom saving throw. It does so with Advantage if you or your allies are fighting it. On a failed save, the target has the Charmed condition until the spell ends or until you or your allies damage it. The Charmed creature is Friendly to you. When the spell ends, the target knows it was Charmed by you. **Using a Higher-Level Spell Slot.** You can target one additional creature for each spell slot level above 1."
            },
            {
                "name": "Color Spray",
                "school": "Illusion",
                "time": "Action",
                "range": "Self",
                "comp": "V, S, M (a pinch of colorful sand)",
                "duration": "Instantaneous",
                "desc": "You launch a dazzling array of flashing, colorful light. Each creature in a 15-foot Cone originating from you must succeed on a Constitution saving throw or have the Blinded condition until the end of your next turn."
            },
            {
                "name": "Command",
                "school": "Enchantment",
                "time": "Action",
                "range": "60 feet",
                "comp": "V",
                "duration": "Instantaneous",
                "desc": "You speak a one-word command to a creature you can see within range. The target must succeed on a Wisdom saving throw or follow the command on its next turn. Choose the command from these options: **Approach.** The target moves toward you by the shortest and most direct route, ending its turn if it moves within 5 feet of you. **Drop.** The target drops whatever it is holding and then ends its turn. **Flee.** The target spends its turn moving away from you by the fastest available means. **Grovel.** The target has the Prone condition and then ends its turn. **Halt.** On its turn, the target doesn\u2019t move and takes no action or Bonus Action. **Using a Higher-Level Spell Slot.** You can affect one additional creature for each spell slot level above 1."
            },
            {
                "name": "Comprehend Languages",
                "school": "Divination",
                "time": "Action or Ritual",
                "range": "Self",
                "comp": "V, S, M (a pinch of soot and salt)",
                "duration": "1 hour",
                "desc": "For the duration, you understand the literal meaning of any language that you hear or see signed. You also understand any written language that you see, but you must be touching the surface on which the words are written. It takes about 1 minute to read one page of text. This spell doesn't decode symbols or secret messages."
            },
            {
                "name": "Cure Wounds",
                "school": "Abjuration",
                "time": "Action",
                "range": "Touch",
                "comp": "V, S",
                "duration": "Instantaneous",
                "desc": "A creature you touch regains a number of Hit Points equal to 2d8 plus your spellcasting ability modifier. **Using a Higher-Level Spell Slot.** The healing increases by 2d8 for each spell slot level above 1."
            },
            {
                "name": "Detect Magic",
                "school": "Divination",
                "time": "Action or Ritual",
                "range": "Self",
                "comp": "V, S",
                "duration": "Concentration, up to 10 minutes",
                "desc": "For the duration, you sense the presence of magical effects within 30 feet of yourself. If you sense such effects, you can take the Magic action to see a faint aura around any visible creature or object in the area that bears the magic, and if an effect was created by a spell, you learn the spell's school of magic. The spell is blocked by 1 foot of stone, dirt, or wood; 1 inch of metal; or a thin sheet of lead."
            },
            {
                "name": "Disguise Self",
                "school": "Illusion",
                "time": "Action",
                "range": "Self",
                "comp": "V, S",
                "duration": "1 hour",
                "desc": "You make yourself - including your clothing, armor, weapons, and other belongings on your person - look different until the spell ends. You can seem 1 foot shorter or taller and can appear heavier or lighter. You must adopt a form that has the same basic arrangement of limbs as you have. Otherwise, the extent of the illusion is up to you. The changes wrought by this spell fail to hold up to physical inspection. For example, if you use this spell to add a hat to your outfit, objects pass through the hat, and anyone who touches it would feel nothing. To discern that you are disguised, a creature must take the Study action to inspect your appearance and succeed on an Intelligence (Investigation) check against your spell save DC."
            },
            {
                "name": "Dissonant Whispers",
                "school": "Enchantment",
                "time": "Action",
                "range": "60 feet",
                "comp": "V",
                "duration": "Instantaneous",
                "desc": "One creature of your choice that you can see within range hears a discordant melody in its mind. The target makes a Wisdom saving throw. On a failed save, it takes 3d6 Psychic damage and must immediately use its Reaction, if available, to move as far away from you as it can, using the safest route. On a successful save, the target takes half as much damage only. **Using a Higher-Level Spell Slot.** The damage increases by 1d6 for each spell slot level above 1."
            },
            {
                "name": "Faerie Fire",
                "school": "Evocation",
                "time": "Action",
                "range": "60 feet",
                "comp": "V",
                "duration": "Concentration, up to 1 minute",
                "desc": "Objects in a 20-foot Cube within range are outlined in blue, green, or violet light (your choice). Each creature in the Cube is also outlined if it fails a Dexterity saving throw. For the duration, objects and affected creatures shed Dim Light in a 10-foot radius and can\u2019t benefit from the Invisible condition. Attack rolls against an affected creature or object have Advantage if the attacker can see it."
            },
            {
                "name": "Feather Fall",
                "school": "Transmutation",
                "time": "Reaction, which you take when you or a creature you can see within 60 feet of you falls",
                "range": "60 feet",
                "comp": "V, M (a small feather or piece of down)",
                "duration": "1 minute",
                "desc": "Choose up to five falling creatures within range. A falling creature\u2019s rate of descent slows to 60 feet per round until the spell ends. If a creature lands before the spell ends, the creature takes no damage from the fall, and the spell ends for that creature."
            },
            {
                "name": "Healing Word",
                "school": "Abjuration",
                "time": "Bonus Action",
                "range": "60 feet",
                "comp": "V",
                "duration": "Instantaneous",
                "desc": "A creature of your choice that you can see within range regains Hit Points equal to 2d4 plus your spellcasting ability modifier. **Using a Higher-Level Spell Slot.** The healing increases by 2d4 for each spell slot level above 1."
            },
            {
                "name": "Heroism",
                "school": "Enchantment",
                "time": "Action",
                "range": "Touch",
                "comp": "V, S",
                "duration": "Concentration, up to 1 minute",
                "desc": "A willing creature you touch is imbued with bravery. Until the spell ends, the creature is immune to the Frightened condition and gains Temporary Hit Points equal to your spellcasting ability modifier at the start of each of its turns. **Using a Higher-Level Spell Slot.** You can target one additional creature for each spell slot level above 1."
            },
            {
                "name": "Identify",
                "school": "Divination",
                "time": "1 minute or Ritual",
                "range": "Touch",
                "comp": "V, S, M (a pearl worth 100+ GP)",
                "duration": "Instantaneous",
                "desc": "You touch an object throughout the spell\u2019s casting. If the object is a magic item or some other magical object, you learn its properties and how to use them, whether it requires Attunement, and how many charges it has, if any. You learn whether any ongoing spells are affecting the item and what they are. If the item was created by a spell, you learn that spell\u2019s name. If you instead touch a creature throughout the casting, you learn which ongoing spells, if any, are currently affecting it."
            },
            {
                "name": "Illusory Script",
                "school": "Illusion",
                "time": "1 minute or Ritual",
                "range": "Touch",
                "comp": "S, M (ink worth 10+ GP, which the spell consumes)",
                "duration": "10 days",
                "desc": "You write on parchment, paper, or another suitable material and imbue it with an illusion that lasts for the duration. To you and any creatures you designate when you cast the spell, the writing appears normal, seems to be written in your hand, and conveys whatever meaning you intended when you wrote the text. To all others, the writing appears as if it were written in an unknown or magical script that is unintelligible. Alternatively, the illusion can alter the meaning, handwriting, and language of the text, though the language must be one you know. If the spell is dispelled, the original script and the illusion both disappear. A creature that has Truesight can read the hidden message."
            },
            {
                "name": "Insidious Rhythm",
                "school": "Enchantment",
                "time": "Action",
                "range": "120 feet.",
                "comp": "V, S",
                "duration": "Concentration, up to 1 minute",
                "desc": "One creature of your choice that you can see within range hears a haunting yet catchy tune that continuously repeats in its mind. The target must succeed on a Wisdom saving throw, or it has Disadvantage on Intelligence checks and on Constitution saving throws made to maintain Concentration. At the end of each of its turns, the target repeats the save, ending the spell on itself on a success. **Using a Higher-Level Spell Slot.** You can target one additional creature for each spell slot level above 1."
            },
            {
                "name": "Longstrider",
                "school": "Transmutation",
                "time": "Action",
                "range": "Touch",
                "comp": "V, S, M (a pinch of dirt)",
                "duration": "1 hour",
                "desc": "You touch a creature. The target\u2019s Speed increases by 10 feet until the spell ends. **Using a Higher-Level Spell Slot.** You can target one additional creature for each spell slot level above 1."
            },
            {
                "name": "Quick Clothier",
                "school": "Transmutation",
                "time": "Action",
                "range": "Touch",
                "comp": "V, S, M (a set of clothing)",
                "duration": "24 Hours",
                "desc": "You alter the appearance of a set of nonmagical clothing that isn\u2019t being worn by someone else. You determine the color, styling, decoration, and form the clothing takes, though you can\u2019t generate clothes worth more than 15 GP. For example, you could transform a tattered Robe into Fine Clothes, or vice versa. At the end of the spell\u2019s duration, the altered clothing returns to its original form."
            },
            {
                "name": "Silent Image",
                "school": "Illusion",
                "time": "Action",
                "range": "60 feet",
                "comp": "V, S, M (a bit of fleece)",
                "duration": "Concentration, up to 10 minutes",
                "desc": "You create the image of an object, a creature, or some other visible phenomenon that is no larger than a 15-foot Cube. The image appears at a spot within range and lasts for the duration. The image is purely visual; it isn\u2019t accompanied by sound, smell, or other sensory effects. As a Magic action, you can cause the image to move to any spot within range. As the image changes location, you can alter its appearance so that its movements appear natural for the image. For example, if you create an image of a creature and move it, you can alter the image so that it appears to be walking. Physical interaction with the image reveals it to be an illusion, since things can pass through it. A creature that takes a Study action to examine the image can determine that it is an illusion with a successful Intelligence (Investigation) check against your spell save DC. If a creature discerns the illusion for what it is, the creature can see through the image."
            },
            {
                "name": "Sleep",
                "school": "Enchantment",
                "time": "Action",
                "range": "60 feet",
                "comp": "V, S, M (a pinch of sand or rose petals)",
                "duration": "Concentration, up to 1 minute",
                "desc": "Each creature of your choice in a 5-foot-radius Sphere centered on a point within range must succeed on a Wisdom saving throw or have the Incapacitated condition until the end of its next turn, at which point it must repeat the save. If the target fails the second save, the target has the Unconscious condition for the duration. The spell ends on a target if it takes damage or someone within 5 feet of it takes an action to shake it out of the spell\u2019s effect. Creatures that don\u2019t sleep, such as elves, or that have Immunity to the Exhaustion condition automatically succeed on saves against this spell."
            },
            {
                "name": "Speak with Animals",
                "school": "Divination",
                "time": "Action or Ritual",
                "range": "Self",
                "comp": "V, S",
                "duration": "10 minutes",
                "desc": "For the duration, you can comprehend and verbally communicate with Beasts, and you can use any of the Influence action\u2019s skill options with them. Most Beasts have little to say about topics that don\u2019t pertain to survival or companionship, but at minimum, a Beast can give you information about nearby locations and monsters, including whatever it has perceived within the past day."
            },
            {
                "name": "Tasha's Hideous Laughter",
                "school": "Enchantment",
                "time": "Action",
                "range": "30 feet",
                "comp": "V, S, M (a tart and a feather)",
                "duration": "Concentration, up to 1 minute",
                "desc": "One creature of your choice that you can see within range makes a Wisdom saving throw. On a failed save, it has the Prone and Incapacitated conditions for the duration. During that time, it laughs uncontrollably if it\u2019s capable of laughter, and it can\u2019t end the Prone condition on itself. At the end of each of its turns and each time it takes damage, it makes another Wisdom saving throw. The target has Advantage on the save if the save is triggered by damage. On a successful save, the spell ends. **Using a Higher-Level Spell Slot.** You can target one additional creature for each spell slot level above 1."
            },
            {
                "name": "Thunderwave",
                "school": "Evocation",
                "time": "Action",
                "range": "Self",
                "comp": "V, S",
                "duration": "Instantaneous",
                "desc": "You unleash a wave of thunderous energy. Each creature in a 15-foot Cube originating from you makes a Constitution saving throw. On a failed save, a creature takes 2d8 Thunder damage and is pushed 10 feet away from you. On a successful save, a creature takes half as much damage only. In addition, unsecured objects that are entirely within the Cube are pushed 10 feet away from you, and a thunderous boom is audible within 300 feet. **Using a Higher-Level Spell Slot.** The damage increases by 1d8 for each spell slot level above 1."
            },
            {
                "name": "Unseen Servant",
                "school": "Conjuration",
                "time": "Action or Ritual",
                "range": "60 feet",
                "comp": "V, S, M (a bit of string and of wood)",
                "duration": "1 hour",
                "desc": "This spell creates an Invisible, mindless, shapeless, Medium force that performs simple tasks at your command until the spell ends. The servant springs into existence in an unoccupied space on the ground within range. It has AC 10, 1 Hit Point, and a Strength of 2, and it can\u2019t attack. If it drops to 0 Hit Points, the spell ends. Once on each of your turns as a Bonus Action, you can mentally command the servant to move up to 15 feet and interact with an object. The servant can perform simple tasks that a human could do, such as fetching things, cleaning, mending, folding clothes, lighting fires, serving food, and pouring drinks. Once you give the command, the servant performs the task to the best of its ability until it completes the task, then waits for your next command. If you command the servant to perform a task that would move it more than 60 feet away from you, the spell ends."
            },
            {
                "name": "Wardaway",
                "school": "Abjuration",
                "time": "Action",
                "range": "60 feet",
                "comp": "V, S, M (a miniature clay hand)",
                "duration": "Instantaneous",
                "desc": "You hurl a disorienting magical force toward one creature within range. The target makes a Constitution saving throw; Constructs and Undead automatically succeed on this save. On a failed save, the target takes 2d4 Force damage, its Speed is halved until the start of your next turn, and on its next turn, it can take only an action or a Bonus Action (but not both). On a successful save, the target takes half as much damage only. **Using a Higher-Level Spell Slot.** The damage increases by 2d4 for every spell slot level above 1."
            }
        ],
        "Level 2": [
            {
                "name": "Aid",
                "school": "Abjuration",
                "time": "Action",
                "range": "30 feet",
                "comp": "V, S, M (a strip of white cloth)",
                "duration": "8 hours",
                "desc": "Choose up to three creatures within range. Each target\u2019s Hit Point maximum and current Hit Points increase by 5 for the duration. **Using a Higher-Level Spell Slot.** Each target\u2019s Hit Points increase by 5 for each spell slot level above 2."
            },
            {
                "name": "Animal Messenger",
                "school": "Enchantment",
                "time": "Action or Ritual",
                "range": "30 feet",
                "comp": "V, S, M (a morsel of food)",
                "duration": "24 Hours",
                "desc": "A Tiny Beast of your choice that you can see within range must succeed on a Charisma saving throw, or it attempts to deliver a message for you (if the target\u2019s Challenge Rating isn\u2019t 0, it automatically succeeds). You specify a location you have visited and a recipient who matches a general description, such as \u201ca person dressed in the uniform of the town guard\u201d or \u201ca red-haired dwarf wearing a pointed hat.\u201d You also communicate a message of up to twenty-five words. The Beast travels for the duration toward the specified location, covering about 25 miles per 24 hours or 50 miles if the Beast can fly. When the Beast arrives, it delivers your message to the creature that you described, mimicking your communication. If the Beast doesn\u2019t reach its destination before the spell ends, the message is lost, and the Beast returns to where you cast the spell. **Using a Higher-Level Spell Slot.** The spell\u2019s duration increases by 48 hours for each spell slot level above 2."
            },
            {
                "name": "Blindness/Deafness",
                "school": "Transmutation",
                "time": "Action",
                "range": "120 feet",
                "comp": "V",
                "duration": "1 minute",
                "desc": "One creature that you can see within range must succeed on a Constitution saving throw, or it has the Blinded or Deafened condition (your choice) for the duration. At the end of each of its turns, the target repeats the save, ending the spell on itself on a success. **Using a Higher-Level Spell Slot.** You can target one additional creature for each spell slot level above 2."
            },
            {
                "name": "Calm Emotions",
                "school": "Enchantment",
                "time": "Action",
                "range": "60 feet",
                "comp": "V, S",
                "duration": "Concentration, up to 1 minute",
                "desc": "Each Humanoid in a 20-foot-radius Sphere centered on a point you choose within range must succeed on a Charisma saving throw or be affected by one of the following effects (choose for each creature):"
            },
            {
                "name": "Cloud Of Daggers",
                "school": "Conjuration",
                "time": "Action",
                "range": "60 feet",
                "comp": "V, S, M (a sliver of glass)",
                "duration": "Concentration, up to 1 minute",
                "desc": "You conjure spinning daggers in a 5-foot Cube centered on a point within range. Each creature in that area takes 4d4 Slashing damage. A creature also takes this damage if it enters the Cube or ends its turn there or if the Cube moves into its space. A creature takes this damage only once per turn. On your later turns, you can take a Magic action to teleport the Cube up to 30 feet. **Using a Higher-Level Spell Slot.** The damage increases by 2d4 for each spell slot level above 2."
            },
            {
                "name": "Conjure Tools",
                "school": "Conjuration",
                "time": "Action",
                "range": "30 ft",
                "comp": "V, S",
                "duration": "8 hours",
                "desc": "This spell creates a set of Artisan\u2019s Tools of your choice. You have proficiency with these tools. At the end of the spell\u2019s duration, the tools vanish, but any items created or transformed by the tools remain. The spell ends early if you cast it again or if the tools are more than 10 feet away from you. **Using a Higher-Level Spell Slot.** If cast with a level 3 spell slot, you work as efficiently as two characters when determining how much time it takes to craft nonmagical items using the tools."
            },
            {
                "name": "Crown Of Madness",
                "school": "Enchantment",
                "time": "Action",
                "range": "120 feet",
                "comp": "V, S",
                "duration": "Concentration, up to 1 minute",
                "desc": "One creature that you can see within range must succeed on a Wisdom saving throw or have the Charmed condition for the duration. The creature succeeds automatically if it isn\u2019t Humanoid. A spectral crown appears on the Charmed target's head, and it must use its action before moving on each of its turns to make a melee attack against a creature other than itself that you mentally choose. The target can act normally on its turn if you choose no creature or if no creature is within its reach. The target repeats the save at the end of each of its turns, ending the spell on itself on a success. On your later turns, you must take the Magic action to maintain control of the target, or the spell ends."
            },
            {
                "name": "Detect Thoughts",
                "school": "Divination",
                "time": "Action",
                "range": "Self",
                "comp": "V, S, M (1 Copper Piece)",
                "duration": "Concentration, up to 1 minute",
                "desc": "You activate one of the effects below. Until the spell ends, you can activate either effect as a Magic action on your later turns. **Sense Thoughts.** You sense the presence of thoughts within 30 feet of yourself that belong to creatures that know languages or are telepathic. You don\u2019t read the thoughts, but you know that a thinking creature is present. The spell is blocked by 1 foot of stone, dirt, or wood; 1 inch of metal; or a thin sheet of lead. **Read Thoughts.** Target one creature you can see within 30 feet of yourself or one creature within 30 feet of yourself that you detected with the Sense Thoughts option. You learn what is most on the target\u2019s mind right now. If the target doesn\u2019t know any languages and isn\u2019t telepathic, you learn nothing. As a Magic action on your next turn, you can try to probe deeper into the target\u2019s mind. If you probe deeper, the target makes a Wisdom saving throw. On a failed save, you discern the target\u2019s reasoning, emotions, and something that looms large in its mind (such as a worry, love, or hate). On a successful save, the spell ends. Either way, the target knows that you are probing into its mind, and until you shift your attention away from the target\u2019s mind, the target can take an action on its turn to make an Intelligence (Arcana) check against your spell save DC, ending the spell on a success."
            },
            {
                "name": "Disruptive Tune",
                "school": "Abjuration",
                "time": "Action",
                "range": "120 feet",
                "comp": "V, S",
                "duration": "Concentration, up to 1 minute",
                "desc": "A distracting melody momentarily fills a 20-foot-radius Sphere centered on a point you choose within range. Each creature in the Sphere makes a Constitution saving throw. On a failed save, a target loses Concentration, and it has Disadvantage on Constitution saving throws to maintain Concentration for the spell\u2019s duration."
            },
            {
                "name": "Dueling Ground",
                "school": "Abjuration",
                "time": "10 minutes or Ritual",
                "range": "Touch",
                "comp": "V, S, M (a silk flag worth 100+ GP)",
                "duration": "1 hour",
                "desc": "You create a magical dueling ground bounded by a glowing, rune-scribed circle in a 15-foot-radius Sphere centered on a point on the ground you touch. As part of creating the dueling ground, you designate two willing creatures within the Sphere as the targets. The spell ends early if a creature other than one of the targets enters the Sphere. If a target drops to 0 Hit Points while in the dueling ground, the target is Stable and teleports to the nearest unoccupied space outside the dueling ground. If a target is subjected to an effect that would kill it instantly without dealing damage while in the dueling ground, the target doesn\u2019t die and instead has 0 Hit Points and the Unconscious condition, is Stable, and teleports to the nearest unoccupied space outside the dueling ground. When only one target remains in the dueling ground, runes matching those on the ground around the Sphere briefly flash around the remaining target\u2019s head like a crown. **Using a Higher-Level Spell Slot.** You can target one additional willing creature for each spell slot level above 2."
            },
            {
                "name": "Enhance Ability",
                "school": "Transmutation",
                "time": "Action",
                "range": "Touch",
                "comp": "V, S, M (fur or a feather)",
                "duration": "Concentration, up to 1 hour",
                "desc": "You touch a creature and choose Strength, Dexterity, Intelligence, Wisdom, or Charisma. For the duration, the target has Advantage on ability checks using the chosen ability. **Using a Higher-Level Spell Slot.** You can target one additional creature for each spell slot level above 2. You can choose a different ability for each target."
            },
            {
                "name": "Enlarge/Reduce",
                "school": "Transmutation",
                "time": "Action",
                "range": "30 feet",
                "comp": "V, S, M (a pinch of powdered iron)",
                "duration": "Concentration, up to 1 minute",
                "desc": "For the duration, the spell enlarges or reduces a creature or an object you can see within range (see the chosen effect below). A targeted object must be neither worn nor carried. If the target is an unwilling creature, it can make a Constitution saving throw. On a successful save, the spell has no effect. Everything that a targeted creature is wearing and carrying changes size with it. Any item it drops returns to normal size at once. A thrown weapon or piece of ammunition returns to normal size immediately after it hits or misses a target. **Enlarge.** The target\u2019s size increases by one category - from Medium to Large, for example. The target also has Advantage on Strength checks and Strength saving throws. The target\u2019s attacks with its enlarged weapons or Unarmed Strikes deal an extra 1d4 damage on a hit. **Reduce.** The target\u2019s size decreases by one category - from Medium to Small, for example. The target also has Disadvantage on Strength checks and Strength saving throws. The target\u2019s attacks with its reduced weapons or Unarmed Strikes deal 1d4 less damage on a hit (this can\u2019t reduce the damage below 1)."
            },
            {
                "name": "Enthrall",
                "school": "Enchantment",
                "time": "Action",
                "range": "60 feet",
                "comp": "V, S",
                "duration": "Concentration, up to 1 minute",
                "desc": "You weave a distracting string of words, causing creatures of your choice that you can see within range to make a Wisdom saving throw. Any creature you or your companions are fighting automatically succeeds on this save. On a failed save, a target has a \u221210 penalty to Wisdom (Perception) checks and Passive Perception until the spell ends."
            },
            {
                "name": "Heat Metal",
                "school": "Transmutation",
                "time": "Action",
                "range": "60 feet",
                "comp": "V, S, M (a piece of iron and a flame)",
                "duration": "Concentration, up to 1 minute",
                "desc": "Choose a manufactured metal object, such as a metal weapon or a suit of Heavy or Medium metal armor, that you can see within range. You cause the object to glow red-hot. Any creature in physical contact with the object takes 2d8 Fire damage when you cast the spell. Until the spell ends, you can take a Bonus Action on each of your later turns to deal this damage again if the object is within range. If a creature is holding or wearing the object and takes the damage from it, the creature must succeed on a Constitution saving throw or drop the object if it can. If it doesn\u2019t drop the object, it has Disadvantage on attack rolls and ability checks until the start of your next turn. **Using a Higher-Level Spell Slot.** The damage increases by 1d8 for each spell slot level above 2."
            },
            {
                "name": "Hold Person",
                "school": "Enchantment",
                "time": "Action",
                "range": "60 feet",
                "comp": "V, S, M (a straight piece of iron)",
                "duration": "Concentration, up to 1 minute",
                "desc": "Choose a Humanoid that you can see within range. The target must succeed on a Wisdom saving throw or have the Paralyzed condition for the duration. At the end of each of its turns, the target repeats the save, ending the spell on itself on a success. **Using a Higher-Level Spell Slot.** You can target one additional Humanoid for each spell slot level above 2."
            },
            {
                "name": "Invisibility",
                "school": "Illusion",
                "time": "Action",
                "range": "Touch",
                "comp": "V, S, M (an eyelash in gum arabic)",
                "duration": "Concentration, up to 1 hour",
                "desc": "A creature you touch has the Invisible condition until the spell ends. The spell ends early immediately after the target makes an attack roll, deals damage, or casts a spell. **Using a Higher-Level Spell Slot.** You can target one additional creature for each spell slot level above 2."
            },
            {
                "name": "Knock",
                "school": "Transmutation",
                "time": "Action",
                "range": "60 feet",
                "comp": "V",
                "duration": "Instantaneous",
                "desc": "Choose an object that you can see within range. The object can be a door, a box, a chest, a set of manacles, a padlock, or another object that contains a mundane or magical means that prevents access. A target that is held shut by a mundane lock or that is stuck or barred becomes unlocked, unstuck, or unbarred. If the object has multiple locks, only one of them is unlocked. If the target is held shut by Arcane Lock, that spell is suppressed for 10 minutes, during which time the target can be opened and closed. When you cast the spell, a loud knock, audible up to 300 feet away, emanates from the target."
            },
            {
                "name": "Lesser Restoration",
                "school": "Abjuration",
                "time": "Bonus Action",
                "range": "Touch",
                "comp": "V, S",
                "duration": "Instantaneous",
                "desc": "You touch a creature and end one condition on it: Blinded, Deafened, Paralyzed, or Poisoned."
            },
            {
                "name": "Locate Animals or Plants",
                "school": "Divination",
                "time": "Action or Ritual",
                "range": "Self",
                "comp": "V, S, M (fur from a bloodhound)",
                "duration": "Instantaneous",
                "desc": "Describe or name a specific kind of Beast, Plant creature, or nonmagical plant. You learn the direction and distance to the closest creature or plant of that kind within 5 miles, if any are present."
            },
            {
                "name": "Locate Object",
                "school": "Divination",
                "time": "Action",
                "range": "Self",
                "comp": "V, S, M (a forked twig)",
                "duration": "Concentration, up to 10 minutes",
                "desc": "Describe or name an object that is familiar to you. You sense the direction to the object\u2019s location if that object is within 1,000 feet of you. If the object is in motion, you know the direction of its movement. The spell can locate a specific object known to you if you have seen it up close\u2014within 30 feet\u2014at least once. Alternatively, the spell can locate the nearest object of a particular kind, such as a certain kind of apparel, jewelry, furniture, tool, or weapon. This spell can\u2019t locate an object if any thickness of lead blocks a direct path between you and the object."
            },
            {
                "name": "Magic Mouth",
                "school": "Illusion",
                "time": "1 minute or Ritual",
                "range": "30 feet",
                "comp": "V, S, M (jade dust worth 10+ GP, which the spell consumes)",
                "duration": "Until dispelled",
                "desc": "You implant a message within an object in range - a message that is uttered when a trigger condition is met. Choose an object that you can see and that isn\u2019t being worn or carried by another creature. Then speak the message, which must be 25 words or fewer, though it can be delivered over as long as 10 minutes. Finally, determine the circumstance that will trigger the spell to deliver your message. When that trigger occurs, a magical mouth appears on the object and recites the message in your voice and at the same volume you spoke. If the object you chose has a mouth or something that looks like a mouth (for example, the mouth of a statue), the magical mouth appears there, so the words appear to come from the object\u2019s mouth. When you cast this spell, you can have the spell end after it delivers its message, or it can remain and repeat its message whenever the trigger occurs. The trigger can be as general or as detailed as you like, though it must be based on visual or audible conditions that occur within 30 feet of the object. For example, you could instruct the mouth to speak when any creature moves within 30 feet of the object or when a silver bell rings within 30 feet of it."
            },
            {
                "name": "Mirror Image",
                "school": "Illusion",
                "time": "Action",
                "range": "Self",
                "comp": "V, S",
                "duration": "1 minute",
                "desc": "Three illusory duplicates of yourself appear in your space. Until the spell ends, the duplicates move with you and mimic your actions, shifting position so it\u2019s impossible to track which image is real. Each time a creature hits you with an attack roll during the spell\u2019s duration, roll a d6 for each of your remaining duplicates. If any of the d6s rolls a 3 or higher, one of the duplicates is hit instead of you, and the duplicate is destroyed. The duplicates otherwise ignore all other damage and effects. The spell ends when all three duplicates are destroyed. A creature is unaffected by this spell if it has the Blinded condition, Blindsight, or Truesight."
            },
            {
                "name": "Phantasmal Force",
                "school": "Illusion",
                "time": "Action",
                "range": "60 feet",
                "comp": "V, S, M (a bit of fleece)",
                "duration": "Concentration, up to 1 minute",
                "desc": "You attempt to craft an illusion in the mind of a creature you can see within range. The target makes an Intelligence saving throw. On a failed save, you create a phantasmal object, creature, or other phenomenon that is no larger than a 10-foot Cube and that is perceivable only to the target for the duration. The phantasm includes sound, temperature, and other stimuli. The target can take a Study action to examine the phantasm with an Intelligence (Investigation) check against your spell save DC. If the check succeeds, the target realizes that the phantasm is an illusion, and the spell ends. While affected by the spell, the target treats the phantasm as if it were real and rationalizes any illogical outcomes from interacting with it. For example, if the target steps through a phantasmal bridge and survives the fall, it believes the bridge exists and something else caused it to fall. An affected target can even take damage from the illusion if the phantasm represents a dangerous creature or hazard. On each of your turns, such a phantasm can deal 2d8 Psychic damage to the target if it is in the phantasm\u2019s area or within 5 feet of the phantasm. The target perceives the damage as a type appropriate to the illusion."
            },
            {
                "name": "Pinky Swear",
                "school": "Abjuration",
                "time": "Action",
                "range": "Touch",
                "comp": "V, S",
                "duration": "24 Hours",
                "desc": "You touch a creature and speak a promise of no more than 25 words that you vow to keep. For the duration of the spell, if you knowingly break the promise, the target immediately knows of your breach if it is within 1 mile, and you start burning, taking 1 Fire damage at the start of each of your turns instead of the normal burning damage."
            },
            {
                "name": "See Invisibility",
                "school": "Divination",
                "time": "Action",
                "range": "Self",
                "comp": "V, S, M (a pinch of talc)",
                "duration": "1 hour",
                "desc": "For the duration, you see creatures and objects that have the Invisible condition as if they were visible, and you can see into the Ethereal Plane. Creatures and objects there appear ghostly."
            },
            {
                "name": "Shatter",
                "school": "Evocation",
                "time": "Action",
                "range": "60 feet",
                "comp": "V, S, M (a chip of mica)",
                "duration": "Instantaneous",
                "desc": "A loud noise erupts from a point of your choice within range. Each creature in a 10-foot-radius Sphere centered there makes a Constitution saving throw, taking 3d8 Thunder damage on a failed save or half as much damage on a successful one. A Construct has Disadvantage on the save. A nonmagical object that isn\u2019t being worn or carried also takes the damage if it\u2019s in the spell\u2019s area. **Using a Higher-Level Spell Slot.** The damage increases by 1d8 for each spell slot level above 2."
            },
            {
                "name": "Silence",
                "school": "Illusion",
                "time": "Action or Ritual",
                "range": "120 feet",
                "comp": "V, S",
                "duration": "Concentration, up to 10 minutes",
                "desc": "For the duration, no sound can be created within or pass through a 20-foot-radius Sphere centered on a point you choose within range. Any creature or object entirely inside the Sphere has Immunity to Thunder damage, and creatures have the Deafened condition while entirely inside it. Casting a spell that includes a Verbal component is impossible there."
            },
            {
                "name": "Suggestion",
                "school": "Enchantment",
                "time": "Action",
                "range": "30 feet",
                "comp": "V, M (a drop of honey)",
                "duration": "Concentration, up to 8 hours",
                "desc": "You suggest a course of activity\u2014described in no more than 25 words\u2014to one creature you can see within range that can hear and understand you. The suggestion must sound achievable and not involve anything that would obviously deal damage to the target or its allies. For example, you could say, \u201cFetch the key to the cult\u2019s treasure vault, and give the key to me.\u201d Or you could say, \u201cStop fighting, leave this library peacefully, and don\u2019t return.\u201d The target must succeed on a Wisdom saving throw or have the Charmed condition for the duration or until you or your allies deal damage to the target. The Charmed target pursues the suggestion to the best of its ability. The suggested activity can continue for the entire duration, but if the suggested activity can be completed in a shorter time, the spell ends for the target upon completing it."
            },
            {
                "name": "Uncertain Footing",
                "school": "Illusion",
                "time": "Action",
                "range": "120 feet",
                "comp": "V, S, M (a distorted lens)",
                "duration": "Concentration, up to 1 minute",
                "desc": "You create illusory obstacles such as rocks or spikes in an attempt to confuse up to three creatures you can see within range, affecting their ability to move. Each target makes an Intelligence saving throw. On a failed save, a target\u2019s Speed is halved, and it can\u2019t take the Dash action. A hampered target repeats the save at the end of each of its turns, ending the spell on itself on a success."
            },
            {
                "name": "Zone of Truth",
                "school": "Enchantment",
                "time": "Action",
                "range": "60 feet",
                "comp": "V, S",
                "duration": "10 minutes",
                "desc": "You create a magical zone that guards against deception in a 15-foot-radius Sphere centered on a point within range. Until the spell ends, a creature that enters the spell\u2019s area for the first time on a turn or starts its turn there makes a Charisma saving throw. On a failed save, a creature can\u2019t speak a deliberate lie while in the radius. You know whether a creature succeeds or fails on this save. An affected creature is aware of the spell and can avoid answering questions to which it would normally respond with a lie. Such a creature can be evasive yet must be truthful."
            }
        ],
        "Level 3": [
            {
                "name": "Astral Flood",
                "school": "Evocation",
                "time": "Action",
                "range": "Self",
                "comp": "V, S, M (a mixture of water and powdered silver)",
                "duration": "Instantaneous",
                "desc": "You channel energy from the Astral Sea to unleash a torrent of magic from yourself. Choose Cold or Radiant for the type of energy channeled. Each creature in a 30-foot Cone originating from you makes a Dexterity saving throw. On a failed save, the target takes 4d10 damage of the chosen type and suffers an additional effect determined by the damage type: **Cold Damage.** The target has Disadvantage on the next D20 Test it makes before the end of your next turn. **Radiant Damage.** The target has the Blinded condition until the end of your next turn. On a successful save, the target takes half as much damage only. **Using a Higher-Level Spell Slot:** The damage increases by 1d10 for each spell slot above 3."
            },
            {
                "name": "Bestow Curse",
                "school": "Necromancy",
                "time": "Action",
                "range": "Touch",
                "comp": "V, S",
                "duration": "Concentration, up to 1 minute",
                "desc": "You touch a creature, which must succeed on a Wisdom saving throw or become cursed for the duration. Until the curse ends, the target suffers one of the following effects of your choice: **Using a Higher-Level Spell Slot.** If you cast this spell using a level 4 spell slot, you can maintain Concentration on it for up to 10 minutes. If you use a level 5+ spell slot, the spell doesn't require Concentration, and the duration becomes 8 hours (level 5\u20136 slot) or 24 hours (level 7\u20138 slot). If you use a level 9 spell slot, the spell lasts until dispelled."
            },
            {
                "name": "Cacophonic Shield",
                "school": "Evocation",
                "time": "Action",
                "range": "Self",
                "comp": "V, S",
                "duration": "Concentration, up to 10 minutes",
                "desc": "Thunderous reverberations fill a 10-foot Emanation originating from you for the duration. Whenever the Emanation enters a creature\u2019s space and whenever a creature enters the Emanation or ends its turn there, the creature makes a Constitution saving throw. On a failed save, the creature takes 3d6 Thunder damage and has the Deafened condition until the start of your next turn. On a successful save, the creature takes half as much damage only. A creature makes this save only once per turn. When you cast this spell, you can designate creatures to be unaffected by it. In addition, you have Resistance to Thunder damage, and ranged attack rolls against you are made with Disadvantage. **Using a Higher-Level Spell Slot.** The damage increases by 1d6 for each spell slot level above 3."
            },
            {
                "name": "Catnap",
                "school": "Enchantment",
                "time": "Action",
                "range": "30 feet",
                "comp": "S, M (a pinch of sand)",
                "duration": "10 minutes",
                "desc": "You make a calming gesture, and up to three willing creatures of your choice that you can see within range have the Unconscious condition for the spell\u2019s duration. The spell ends on a target if it takes damage or another creature takes an action to shake it awake. If a target has the Unconscious condition from this spell for the full duration, that target gains the benefits of finishing a Short Rest, and it can\u2019t be affected by this spell again until it finishes a Long Rest. **Using a Higher-Level Spell Slot.** You can target one additional willing creature for each spell slot level above 3."
            },
            {
                "name": "Clairvoyance",
                "school": "Divination",
                "time": "10 minutes",
                "range": "1 mile",
                "comp": "V, S, M (a focus worth 100+ GP, either a jeweled horn for hearing or a glass eye for seeing)",
                "duration": "Concentration, up to 10 minutes",
                "desc": "You create an Invisible sensor within range in a location familiar to you (a place you have visited or seen before) or in an obvious location that is unfamiliar to you (such as behind a door, around a corner, or in a grove of trees). The intangible, invulnerable sensor remains in place for the duration. When you cast the spell, choose seeing or hearing. You can use the chosen sense through the sensor as if you were in its space. As a Bonus Action, you can switch between seeing and hearing. A creature that sees the sensor (such as a creature benefiting from See Invisibility or Truesight) sees a luminous orb about the size of your fist."
            },
            {
                "name": "Dispel Magic",
                "school": "Abjuration",
                "time": "Action",
                "range": "120 feet",
                "comp": "V, S",
                "duration": "Instantaneous",
                "desc": "Choose one creature, object, or magical effect within range. Any ongoing spell of level 3 or lower on the target ends. For each ongoing spell of level 4 or higher on the target, make an ability check using your spellcasting ability (DC 10 plus that spell\u2019s level). On a successful check, the spell ends. **Using a Higher-Level Spell Slot.** You automatically end a spell on the target if the spell\u2019s level is equal to or less than the level of the spell slot you use."
            },
            {
                "name": "Fear",
                "school": "Illusion",
                "time": "Action",
                "range": "Self",
                "comp": "V, S, M (a white feather)",
                "duration": "Concentration, up to 1 minute",
                "desc": "Each creature in a 30-foot Cone must succeed on a Wisdom saving throw or drop whatever it is holding and have the Frightened condition for the duration. A Frightened creature takes the Dash action and moves away from you by the safest route on each of its turns unless there is nowhere to move. If the creature ends its turn in a space where it doesn\u2019t have line of sight to you, the creature makes a Wisdom saving throw. On a successful save, the spell ends on that creature."
            },
            {
                "name": "Feign Death",
                "school": "Necromancy",
                "time": "Action or Ritual",
                "range": "Touch",
                "comp": "V, S, M (a pinch of graveyard dirt)",
                "duration": "1 hour",
                "desc": "You touch a willing creature and put it into a cataleptic state that is indistinguishable from death. For the duration, the target appears dead to outward inspection and to spells used to determine the target\u2019s status. The target has the Blinded and Incapacitated conditions, and its Speed is 0. The target also has Resistance to all damage except Psychic damage, and it has Immunity to the Poisoned condition."
            },
            {
                "name": "Glyph of Warding",
                "school": "Abjuration",
                "time": "1 hour",
                "range": "Touch",
                "comp": "V, S, M (powdered diamond worth 200+ GP, which the spell consumes)",
                "duration": "Until dispelled or triggered",
                "desc": "You inscribe a glyph that later unleashes a magical effect. You inscribe it either on a surface (such as a table or a section of floor) or within an object that can be closed (such as a book or chest) to conceal the glyph. The glyph can cover an area no larger than 10 feet in diameter. If the surface or object is moved more than 10 feet from where you cast this spell, the glyph is broken, and the spell ends without being triggered. The glyph is nearly imperceptible and requires a successful Wisdom (Perception) check against your spell save DC to notice. When you inscribe the glyph, you set its trigger and choose whether it\u2019s an explosive rune or a spell glyph, as explained below. **Set the Trigger.** You decide what triggers the glyph when you cast the spell. For glyphs inscribed on a surface, common triggers include touching or stepping on the glyph, removing another object covering it, or approaching within a certain distance of it. For glyphs inscribed within an object, common triggers include opening that object or seeing the glyph. Once a glyph is triggered, this spell ends. You can refine the trigger so that only creatures of certain types activate it (for example, the glyph could be set to affect Aberrations). You can also set conditions for creatures that don\u2019t trigger the glyph, such as those who say a certain password. **Explosive Rune.** When triggered, the glyph erupts with magical energy in a 20-foot-radius Sphere centered on the glyph. Each creature in the area makes a Dexterity saving throw. A creature takes 5d8 Acid, Cold, Fire, Lightning, or Thunder damage (your choice when you create the glyph) on a failed save or half as much damage on a successful one. **Spell Glyph.** You can store a prepared spell of level 3 or lower in the glyph by casting it as part of creating the glyph. The spell must target a single creature or an area. The spell being stored has no immediate effect when cast in this way. When the glyph is triggered, the stored spell takes effect. If the spell has a target, it targets the creature that triggered the glyph. If the spell affects an area, the area is centered on that creature. If the spell summons Hostile creatures or creates harmful objects or traps, they appear as close as possible to the intruder and attack it. If the spell requires Concentration, it lasts until the end of its full duration. **Using a Higher-Level Spell Slot.** The damage of an explosive rune increases by 1d8 for each spell slot level above 3. If you create a spell glyph, you can store any spell of up to the same level as the spell slot you use for the *Glyph of Warding.*"
            },
            {
                "name": "Hypnotic Pattern",
                "school": "Illusion",
                "time": "Action",
                "range": "120 feet",
                "comp": "S, M (a pinch of confetti)",
                "duration": "Concentration, up to 1 minute",
                "desc": "You create a twisting pattern of colors in a 30-foot Cube within range. The pattern appears for a moment and vanishes. Each creature in the area who can see the pattern must succeed on a Wisdom saving throw or have the Charmed condition for the duration. While Charmed, the creature has the Incapacitated condition and a Speed of 0. The spell ends for an affected creature if it takes any damage or if someone else uses an action to shake the creature out of its stupor."
            },
            {
                "name": "Inflict Doubt",
                "school": "Enchantment",
                "time": "Action",
                "range": "120 feet",
                "comp": "V, S",
                "duration": "Concentration, up to 1 minute",
                "desc": "You inflict self-doubt on a creature you can see within range. The target must succeed on a Wisdom saving throw or have Disadvantage on D20 Tests for the duration. At the end of each of its turns, the target repeats the save, ending the spell on itself on a success."
            },
            {
                "name": "Leomund's Tiny Hut",
                "school": "Evocation",
                "time": "1 minute or Ritual",
                "range": "Self",
                "comp": "V, S, M (a crystal bead)",
                "duration": "8 hours",
                "desc": "A 10-foot Emanation springs into existence around you and remains stationary for the duration. The spell fails when you cast it if the Emanation isn\u2019t big enough to fully encapsulate all creatures in its area. Creatures and objects within the Emanation when you cast the spell can move through it freely. All other creatures and objects are barred from passing through it. Spells of level 3 or lower can\u2019t be cast through it, and the effects of such spells can\u2019t extend into it. The atmosphere inside the Emanation is comfortable and dry, regardless of the weather outside. Until the spell ends, you can command the interior to have Dim Light or Darkness (no action required). The Emanation is opaque from the outside and of any color you choose, but it\u2019s transparent from the inside. The spell ends early if you leave the Emanation or if you cast it again."
            },
            {
                "name": "Major Image",
                "school": "Illusion",
                "time": "Action",
                "range": "120 feet",
                "comp": "V, S, M (a bit of fleece)",
                "duration": "Concentration, up to 10 minutes",
                "desc": "You create the image of an object, a creature, or some other visible phenomenon that is no larger than a 20-foot Cube. The image appears at a spot that you can see within range and lasts for the duration. It seems real, including sounds, smells, and temperature appropriate to the thing depicted, but it can\u2019t deal damage or cause conditions. If you are within range of the illusion, you can take a Magic action to cause the image to move to any other spot within range. As the image changes location, you can alter its appearance so that its movements appear natural for the image. For example, if you create an image of a creature and move it, you can alter the image so that it appears to be walking. Similarly, you can cause the illusion to make different sounds at different times, even making it carry on a conversation, for example. Physical interaction with the image reveals it to be an illusion, for things can pass through it. A creature that takes a Study action to examine the image can determine that it is an illusion with a successful Intelligence (Investigation) check against your spell save DC. If a creature discerns the illusion for what it is, the creature can see through the image, and its other sensory qualities become faint to the creature. **Using a Higher-Level Spell Slot.** The spell lasts until dispelled, without requiring Concentration, if cast with a level 4+ spell slot."
            },
            {
                "name": "Mass Healing Word",
                "school": "Abjuration",
                "time": "Bonus Action",
                "range": "60 feet",
                "comp": "V",
                "duration": "Instantaneous",
                "desc": "Up to six creatures of your choice that you can see within range regain Hit Points equal to 2d4 plus your spellcasting ability modifier. **Using a Higher-Level Spell Slot.** The healing increases by 1d4 for each spell slot level above 3."
            },
            {
                "name": "Nondetection",
                "school": "Abjuration",
                "time": "Action",
                "range": "Touch",
                "comp": "V, S, M (a pinch of diamond dust worth 25+ GP, which the spell consumes)",
                "duration": "8 hours",
                "desc": "For the duration, you hide a target that you touch from Divination spells. The target can be a willing creature, or it can be a place or an object no larger than 10 feet in any dimension. The target can\u2019t be targeted by any Divination spell or perceived through magical scrying sensors."
            },
            {
                "name": "Plant Growth",
                "school": "Transmutation",
                "time": "Action (Overgrowth) or 8 hours (Enrichment)",
                "range": "150 feet",
                "comp": "V, S",
                "duration": "Instantaneous",
                "desc": "This spell channels vitality into plants. The casting time you use determines whether the spell has the Overgrowth or the Enrichment effect below. **Overgrowth.** Choose a point within range. All normal plants in a 100-foot-radius Sphere centered on that point become thick and overgrown. A creature moving through that area must spend 4 feet of movement for every 1 foot it moves. You can exclude one or more areas of any size within the spell\u2019s area from being affected. **Enrichment.** All plants in a half-mile radius centered on a point within range become enriched for 365 days. The plants yield twice the normal amount of food when harvested. They can benefit from only one Plant Growth per year."
            },
            {
                "name": "Sending",
                "school": "Divination",
                "time": "Action",
                "range": "Unlimited",
                "comp": "V, S, M (a copper wire)",
                "duration": "Instantaneous",
                "desc": "You send a short message of 25 words or fewer to a creature you have met or a creature described to you by someone who has met it. The target hears the message in its mind, recognizes you as the sender if it knows you, and can answer in a like manner immediately. The spell enables targets to understand the meaning of your message. You can send the message across any distance and even to other planes of existence, but if the target is on a different plane than you, there is a 5 percent chance that the message doesn\u2019t arrive. You know if the delivery fails. Upon receiving your message, a creature can block your ability to reach it again with this spell for 8 hours. If you try to send another message during that time, you learn that you are blocked, and the spell fails."
            },
            {
                "name": "Slow",
                "school": "Transmutation",
                "time": "Action",
                "range": "120 feet",
                "comp": "V, S, M (a drop of molasses)",
                "duration": "Concentration, up to 1 minute",
                "desc": "You alter time around up to six creatures of your choice in a 40-foot Cube within range. Each target must succeed on a Wisdom saving throw or be affected by this spell for the duration. An affected target\u2019s Speed is halved, it takes a \u22122 penalty to AC and Dexterity saving throws, and it can\u2019t take Reactions. On its turns, it can take either an action or a Bonus Action, not both, and it can make only one attack if it takes the Attack action. If it casts a spell with a Somatic component, there is a 25 percent chance the spell fails as a result of the target making the spell\u2019s gestures too slowly. An affected target repeats the save at the end of each of its turns, ending the spell on itself on a success."
            },
            {
                "name": "Speak with Dead",
                "school": "Necromancy",
                "time": "Action",
                "range": "10 feet",
                "comp": "V, S, M (burning incense)",
                "duration": "10 minutes",
                "desc": "You grant the semblance of life to a corpse of your choice within range, allowing it to answer questions you pose. The corpse must have a mouth, and this spell fails if the deceased creature was Undead when it died. The spell also fails if the corpse was the target of this spell within the past 10 days. Until the spell ends, you can ask the corpse up to five questions. The corpse knows only what it knew in life, including the languages it knew. Answers are usually brief, cryptic, or repetitive, and the corpse is under no compulsion to offer a truthful answer if you are antagonistic toward it or it recognizes you as an enemy. This spell doesn\u2019t return the creature\u2019s soul to its body, only its animating spirit. Thus, the corpse can\u2019t learn new information, doesn\u2019t comprehend anything that has happened since it died, and can\u2019t speculate about future events."
            },
            {
                "name": "Speak with Plants",
                "school": "Transmutation",
                "time": "Action",
                "range": "Self",
                "comp": "V, S",
                "duration": "10 minutes",
                "desc": "You imbue plants in an immobile 30-foot Emanation with limited sentience and animation, giving them the ability to communicate with you and follow your simple commands. You can question plants about events in the spell\u2019s area within the past day, gaining information about creatures that have passed, weather, and other circumstances. You can also turn Difficult Terrain caused by plant growth (such as thickets and undergrowth) into ordinary terrain that lasts for the duration. Or you can turn ordinary terrain where plants are present into Difficult Terrain that lasts for the duration. The spell doesn\u2019t enable plants to uproot themselves and move about, but they can move their branches, tendrils, and stalks for you. If a Plant creature is in the area, you can communicate with it as if you shared a common language."
            },
            {
                "name": "Stinking Cloud",
                "school": "Conjuration",
                "time": "Action",
                "range": "90 feet",
                "comp": "V, S, M (a rotten egg)",
                "duration": "Concentration, up to 1 minute",
                "desc": "You create a 20-foot-radius Sphere of yellow, nauseating gas centered on a point within range. The cloud is Heavily Obscured. The cloud lingers in the air for the duration or until a strong wind (such as the one created by Gust of Wind) disperses it. Each creature that starts its turn in the Sphere must succeed on a Constitution saving throw or have the Poisoned condition until the end of the current turn. While Poisoned in this way, the creature can\u2019t take an action or a Bonus Action."
            },
            {
                "name": "Tongues",
                "school": "Divination",
                "time": "Action",
                "range": "Touch",
                "comp": "V, M (a miniature ziggurat)",
                "duration": "1 hour",
                "desc": "This spell grants the creature you touch the ability to understand any spoken or signed language that it hears or sees. Moreover, when the target communicates by speaking or signing, any creature that knows at least one language can understand it if that creature can hear the speech or see the signing."
            }
        ],
        "Level 4": [
            {
                "name": "Backlash",
                "school": "Abjuration",
                "time": "Reaction, which you take in response to taking damage",
                "range": "60 feet",
                "comp": "V",
                "duration": "Instantaneous",
                "desc": "You ward yourself against destructive energy, reducing the damage taken by 4d6 plus your spellcasting ability modifier. If the triggering damage was from a creature within range, you can force the creature to make a Constitution saving throw. The creature takes 4d6 Force damage on a failed save or half as much damage on a successful one. **Using a Higher-Level Spell Slot.** The damage reduction and Force damage from this spell both increase by 1d6 for every spell slot level above 4."
            },
            {
                "name": "Charm Monster",
                "school": "Enchantment",
                "time": "Action",
                "range": "30 feet",
                "comp": "V, S",
                "duration": "1 hour",
                "desc": "One creature you can see within range makes a Wisdom saving throw. It does so with Advantage if you or your allies are fighting it. On a failed save, the target has the Charmed condition until the spell ends or until you or your allies damage it. The Charmed creature is Friendly to you. When the spell ends, the target knows it was Charmed by you. **Using a Higher-Level Spell Slot.** You can target one additional creature for each spell slot level above 4."
            },
            {
                "name": "Compulsion",
                "school": "Enchantment",
                "time": "Action",
                "range": "30 feet",
                "comp": "V, S",
                "duration": "Concentration, up to 1 minute",
                "desc": "Each creature of your choice that you can see within range must succeed on a Wisdom saving throw or have the Charmed condition until the spell ends. For the duration, you can take a Bonus Action to designate a direction that is horizontal to you. Each Charmed target must use as much of its movement as possible to move in that direction on its next turn, taking the safest route. After moving in this way, a target repeats the save, ending the spell on itself on a success."
            },
            {
                "name": "Confusion",
                "school": "Enchantment",
                "time": "Action",
                "range": "90 feet",
                "comp": "V, S, M (three nut shells)",
                "duration": "Concentration, up to 1 minute",
                "desc": "Each creature in a 10-foot-radius Sphere centered on a point you choose within range must succeed on a Wisdom saving throw, or that target can\u2019t take Bonus Actions or Reactions and must roll 1d10 at the start of each of its turns to determine its behavior for that turn, consulting the table below. At the end of each of its turns, an affected target repeats the save, ending the spell on itself on a success. **Using a Higher-Level Spell Slot.** The Sphere\u2019s radius increases by 5 feet for each spell slot level above 4."
            },
            {
                "name": "Dimension Door",
                "school": "Conjuration",
                "time": "Action",
                "range": "500 feet",
                "comp": "V",
                "duration": "Instantaneous",
                "desc": "You teleport to a location within range. You arrive at exactly the spot desired. It can be a place you can see, one you can visualize, or one you can describe by stating distance and direction, such as \u201c200 feet straight downward\u201d or \u201c300 feet upward to the northwest at a 45-degree angle.\u201d You can also teleport one willing creature. The creature must be within 5 feet of you when you teleport, and it teleports to a space within 5 feet of your destination space. If you, the other creature, or both would arrive in a space occupied by a creature or completely filled by one or more objects, you and any creature traveling with you each take 4d6 Force damage, and the teleportation fails."
            },
            {
                "name": "Distorted Distance",
                "school": "Illusion",
                "time": "Action",
                "range": "120 feet",
                "comp": "V, S",
                "duration": "Concentration, up to 10 minutes",
                "desc": "You create an illusory spatial dilation that fills a 60-foot-radius Sphere centered on a point within range. For each creature you can see in the Sphere, you can choose one of the following effects for it: **Dizzying Elongation.** The creature makes an Intelligence saving throw. On a failed save, the creature takes 2d10 Psychic damage, and the Sphere is Difficult Terrain for it until the end of its turn. **Shortened Space.** The creature\u2019s Speed increases by 20 feet until the end of its next turn. Until the spell ends, whenever a creature enters the Sphere or ends its turn there, you can choose for it to receive one of these effects. A creature can be affected by this spell only once per turn."
            },
            {
                "name": "Doomtide",
                "school": "Conjuration",
                "time": "Action",
                "range": "120 feet",
                "comp": "V, S, M (soot and a dried eel)",
                "duration": "Concentration, up to 1 minute",
                "desc": "You create a 20-foot-radius Sphere of inky fog within range. The fog is magical Darkness and lasts for the duration or until a strong wind (such as the one created by the Gust of Wind spell) disperses it, ending the spell. Each creature in the Sphere when it appears makes a Wisdom saving throw. On a failed save, a creature takes 5d6 Psychic damage and subtracts 1d6 from its saving throws until the end of its next turn. On a successful save, a creature takes half as much damage only. A creature also makes this save when the Sphere moves into its space, when it enters the Sphere, or when it ends its turn inside the Sphere. A creature makes this save only once per turn. The Sphere moves 10 feet away from you at the start of each of your turns. **Casting as a Circle Spell.** Casting this as a Circle spell requires a minimum of five secondary casters. In addition to the spell\u2019s usual components, you must provide a special component (a string of three black pearls from Pandemonium), which the spell consumes. The spell\u2019s range increases to 1 mile, and its duration increases to until dispelled (no Concentration required). The spell ends early if any caster who participated in this casting contributes to another casting of Doomtide as a Circle spell. When the spell is cast, each secondary caster must expend a level 3+ spell slot; otherwise, the spell fails."
            },
            {
                "name": "Fount of Moonlight",
                "school": "Evocation",
                "time": "Action",
                "range": "Self",
                "comp": "V, S",
                "duration": "Concentration, up to 10 minutes",
                "desc": "A cool light wreathes your body for the duration, emitting Bright Light in a 20-foot radius and Dim Light for an additional 20 feet. Until the spell ends, you have Resistance to Radiant damage, and your melee attacks deal an extra 2d6 Radiant damage on a hit. In addition, immediately after you take damage from a creature you can see within 60 feet of yourself, you can take a Reaction to force the creature to make a Constitution saving throw. On a failed save, the creature has the Blinded condition until the end of your next turn."
            },
            {
                "name": "Freedom of Movement",
                "school": "Abjuration",
                "time": "Action",
                "range": "Touch",
                "comp": "V, S, M (a leather strap)",
                "duration": "1 hour",
                "desc": "You touch a willing creature. For the duration, the target\u2019s movement is unaffected by Difficult Terrain, and spells and other magical effects can neither reduce the target\u2019s Speed nor cause the target to have the Paralyzed or Restrained conditions. The target also has a Swim Speed equal to its Speed. In addition, the target can spend 5 feet of movement to automatically escape from nonmagical restraints, such as manacles or a creature imposing the Grappled condition on it. **Using a Higher-Level Spell Slot.** You can target one additional creature for each spell slot level above 4."
            },
            {
                "name": "Greater Invisibility",
                "school": "Illusion",
                "time": "Action",
                "range": "Touch",
                "comp": "V, S",
                "duration": "Concentration, up to 1 minute",
                "desc": "A creature you touch has the Invisible condition until the spell ends."
            },
            {
                "name": "Hallucinatory Terrain",
                "school": "Illusion",
                "time": "10 minutes",
                "range": "300 feet",
                "comp": "V, S, M (a mushroom)",
                "duration": "24 hours",
                "desc": "You make natural terrain in a 150-foot Cube in range look, sound, and smell like another sort of natural terrain. Thus, open fields or a road can be made to resemble a swamp, hill, crevasse, or some other difficult or impassable terrain. A pond can be made to seem like a grassy meadow, a precipice like a gentle slope, or a rock-strewn gully like a wide and smooth road. Manufactured structures, equipment, and creatures within the area aren\u2019t changed. The tactile characteristics of the terrain are unchanged, so creatures entering the area are likely to notice the illusion. If the difference isn\u2019t obvious by touch, a creature examining the illusion can take the Study action to make an Intelligence (Investigation) check against your spell save DC to disbelieve it. If a creature discerns that the terrain is illusory, the creature sees a vague image superimposed on the real terrain."
            },
            {
                "name": "Locate Creature",
                "school": "Divination",
                "time": "Action",
                "range": "Self",
                "comp": "V, S, M (fur from a bloodhound)",
                "duration": "Concentration, up to 1 hour",
                "desc": "Describe or name a creature that is familiar to you. You sense the direction to the creature\u2019s location if that creature is within 1,000 feet of you. If the creature is moving, you know the direction of its movement. The spell can locate a specific creature known to you or the nearest creature of a specific kind (such as a human or a unicorn) if you have seen such a creature up close\u2014within 30 feet\u2014at least once. If the creature you described or named is in a different form, such as under the effects of a Flesh to Stone or Polymorph spell, this spell doesn\u2019t locate the creature. This spell can\u2019t locate a creature if any thickness of lead blocks a direct path between you and the creature."
            },
            {
                "name": "Phantasmal Killer",
                "school": "Illusion",
                "time": "Action",
                "range": "120 feet",
                "comp": "V, S",
                "duration": "Concentration, up to 1 minute",
                "desc": "You tap into the nightmares of a creature you can see within range and create an illusion of its deepest fears, visible only to that creature. The target makes a Wisdom saving throw. On a failed save, the target takes 4d10 Psychic damage and has Disadvantage on ability checks and attack rolls for the duration. On a successful save, the target takes half as much damage, and the spell ends. For the duration, the target makes a Wisdom saving throw at the end of each of its turns. On a failed save, it takes the Psychic damage again. On a successful save, the spell ends. **Using a Higher-Level Spell Slot.** The damage increases by 1d10 for each spell slot level above 4."
            },
            {
                "name": "Polymorph",
                "school": "Transmutation",
                "time": "Action",
                "range": "60 feet",
                "comp": "V, S, M (a caterpillar cocoon)",
                "duration": "Concentration, up to 1 hour",
                "desc": "You attempt to transform a creature that you can see within range into a Beast. The target must succeed on a Wisdom saving throw or shape-shift into a Beast form for the duration. That form can be any Beast you choose that has a Challenge Rating equal to or less than the target's (or the target's level if it doesn't have a Challenge Rating). The target's game statistics are replaced by the stat block of the chosen Beast, but the target retains its alignment, personality, creature type, Hit Points, and Hit Point Dice. See appendix B for a sample of Beast stat blocks. The target gains a number of Temporary Hit Points equal to the Hit Points of the Beast form. These Temporary Hit Points vanish if any remain when the spell ends. The spell ends early on the target if it has no Temporary Hit Points left.\nThe target is limited in the actions it can perform by the anatomy of its new form, and it can\u2019t speak or cast spells. The target's gear melds into the new form. The creature can't use or otherwise benefit from any of that equipment."
            },
            {
                "name": "Zone of Amicability",
                "school": "Enchantment",
                "time": "Action",
                "range": "Self",
                "comp": "V, S",
                "duration": "10 minutes",
                "desc": "A magical zone of amicability radiates from you in a 60-foot Emanation for the duration. When you make an ability check to influence a creature in that area, you can treat a d20 roll of 9 or lower as a 10."
            }
        ],
        "Level 5": [
            {
                "name": "Alustriel's Mooncloak",
                "school": "Abjuration",
                "time": "Action",
                "range": "Self",
                "comp": "V, S, M (a moonstone worth 50+ GP)",
                "duration": "Concentration, up to 1 minute",
                "desc": "For the duration, moonlight fills a 20-foot Emanation originating from you with Dim Light. While in that area, you and your allies have Half Cover and Resistance to Cold, Lightning, and Radiant damage. While the spell lasts, you can use one of the following options, ending the spell immediately: **Liberation.** When you fail a saving throw to avoid or end the Frightened, Grappled, or Restrained condition, you can take a Reaction to succeed on the save instead. **Respite.** As a Magic action, you or an ally within the area regains Hit Points equal to 4d10 plus your spellcasting ability modifier."
            },
            {
                "name": "Animate Objects",
                "school": "Transmutation",
                "time": "Action",
                "range": "120 feet",
                "comp": "V, S",
                "duration": "Concentration, up to 1 minute",
                "desc": "Objects animate at your command. Choose a number of nonmagical objects within range that aren\u2019t being worn or carried, aren\u2019t fixed to a surface, and aren\u2019t Gargantuan. The maximum number of objects is equal to your spellcasting ability modifier; for this number, a Medium or smaller target counts as one object, a Large target counts as two, and a Huge target counts as three. Each target animates, sprouts legs, and becomes a Construct that uses the Animated Object stat block; this creature is under your control until the spell ends or until it is reduced to 0 Hit Points. Each creature you make with this spell is an ally to you and your allies. In combat, it shares your Initiative count and takes its turn immediately after yours. Until the spell ends, you can take a Bonus Action to mentally command any creature you made with this spell if the creature is within 500 feet of you (if you control multiple creatures, you can command any of them at the same time, issuing the same command to each one). If you issue no commands, the creature takes the Dodge action and moves only to avoid harm. When the creature drops to 0 Hit Points, it reverts to its object form, and any remaining damage carries over to that form. **Using a Higher-Level Spell Slot.** The creature\u2019s Slam damage increases by 1d4 (Medium or smaller), 1d6 (Large), or 1d12 (Huge) for each spell slot level above 5."
            },
            {
                "name": "Awaken",
                "school": "Transmutation",
                "time": "8 hours",
                "range": "Touch",
                "comp": "V, S, M (an agate worth 1,000+ GP, which the spell consumes)",
                "duration": "Instantaneous",
                "desc": "You spend the casting time tracing magical pathways within a precious gemstone, and then touch the target. The target must be either a Beast or Plant creature with an Intelligence of 3 or less or a natural plant that isn\u2019t a creature. The target gains an Intelligence of 10 and the ability to speak one language you know. If the target is a natural plant, it becomes a Plant creature and gains the ability to move its limbs, roots, vines, creepers, and so forth, and it gains senses similar to a human\u2019s. The DM chooses statistics appropriate for the awakened Plant, such as the statistics for the Awakened Shrub or Awakened Tree in the Monster Manual. The awakened target has the Charmed condition for 30 days or until you or your allies deal damage to it. When that condition ends, the awakened creature chooses its attitude toward you."
            },
            {
                "name": "Dominate Person",
                "school": "Enchantment",
                "time": "Action",
                "range": "60 feet",
                "comp": "V, S",
                "duration": "Concentration, up to 1 minute",
                "desc": "One Humanoid you can see within range must succeed on a Wisdom saving throw or have the Charmed condition for the duration. The target has Advantage on the save if you or your allies are fighting it. Whenever the target takes damage, it repeats the save, ending the spell on itself on a success. You have a telepathic link with the Charmed target while the two of you are on the same plane of existence. On your turn, you can use this link to issue commands to the target (no action required), such as \u201cAttack that creature,\u201d \u201cMove over there,\u201d or \u201cFetch that object.\u201d The target does its best to obey on its turn. If it completes an order and doesn\u2019t receive further direction from you, it acts and moves as it likes, focusing on protecting itself. You can command the target to take a Reaction but must take your own Reaction to do so. **Using a Higher-Level Spell Slot.** Your Concentration can last longer with a spell slot of level 6 (up to 10 minutes), 7 (up to 1 hour), or 8+ (up to 8 hours)."
            },
            {
                "name": "Dream",
                "school": "Illusion",
                "time": "1 minute",
                "range": "Special",
                "comp": "V, S, M (a handful of sand)",
                "duration": "8 hours",
                "desc": "You target a creature you know on the same plane of existence. You or a willing creature you touch enters a trance state to act as a dream messenger. While in the trance, the messenger is Incapacitated and has a Speed of 0. If the target is asleep, the messenger appears in the target\u2019s dreams and can converse with the target as long as it remains asleep, through the spell\u2019s duration. The messenger can also shape the dream\u2019s environment, creating landscapes, objects, and other images. The messenger can emerge from the trance at any time, ending the spell. The target recalls the dream perfectly upon waking. If the target is awake when you cast the spell, the messenger knows it and can either end the trance (and the spell) or wait for the target to sleep, at which point the messenger enters its dreams. You can make the messenger terrifying to the target. If you do so, the messenger can deliver a message of no more than ten words, and then the target makes a Wisdom saving throw. On a failed save, the target gains no benefit from its rest, and it takes 3d6 Psychic damage when it wakes up."
            },
            {
                "name": "Geas",
                "school": "Enchantment",
                "time": "1 minute",
                "range": "60 feet",
                "comp": "V",
                "duration": "30 days",
                "desc": "You give a verbal command to a creature that you can see within range, ordering it to carry out some service or refrain from an action or a course of activity as you decide. The target must succeed on a Wisdom saving throw or have the Charmed condition for the duration. The target automatically succeeds if it can\u2019t understand your command. While Charmed, the creature takes 5d10 Psychic damage if it acts in a manner directly counter to your command. It takes this damage no more than once each day. You can issue any command you choose, short of an activity that would result in certain death. Should you issue a suicidal command, the spell ends. A Remove Curse, Greater Restoration, or Wish spell ends this spell. **Using a Higher-Level Spell Slot.** If you use a level 7 or 8 spell slot, the duration is 365 days. If you use a level 9 spell slot, the spell lasts until it is ended by one of the spells mentioned above."
            },
            {
                "name": "Greater Restoration",
                "school": "Abjuration",
                "time": "Action",
                "range": "Touch",
                "comp": "V, S, M (diamond dust worth 100+ GP, which the spell consumes)",
                "duration": "Instantaneous",
                "desc": "You touch a creature and magically remove one of the following effects from it:"
            },
            {
                "name": "Hold Monster",
                "school": "Enchantment",
                "time": "Action",
                "range": "90 feet",
                "comp": "V, S, M (a straight piece of iron)",
                "duration": "Concentration, up to 1 minute",
                "desc": "Choose a creature that you can see within range. The target must succeed on a Wisdom saving throw or have the Paralyzed condition for the duration. At the end of each of its turns, the target repeats the save, ending the spell on itself on a success. **Using a Higher-Level Spell Slot.** You can target one additional creature for each spell slot level above 5."
            },
            {
                "name": "Mislead",
                "school": "Illusion",
                "time": "Action",
                "range": "Self",
                "comp": "S",
                "duration": "Concentration, up to 1 hour",
                "desc": "You gain the Invisible condition at the same time that an illusory double of you appears where you are standing. The double lasts for the duration, but the invisibility ends immediately after you make an attack roll, deal damage, or cast a spell. As a Magic action, you can move the illusory double up to twice your Speed and make it gesture, speak, and behave in whatever way you choose. It is intangible and invulnerable. You can see through its eyes and hear through its ears as if you were located where it is."
            },
            {
                "name": "Legend Lore",
                "school": "Divination",
                "time": "10 minutes",
                "range": "Self",
                "comp": "V, S, M (incense worth 250+ GP, which the spell consumes, and four ivory strips worth 50+ GP each)",
                "duration": "Instantaneous",
                "desc": "Name or describe a famous person, place, or object. The spell brings to your mind a brief summary of the significant lore about that famous thing, as described by the DM. The lore might consist of important details, amusing revelations, or even secret lore that has never been widely known. The more information you already know about the thing, the more precise and detailed the information you receive is. That information is accurate but might be couched in figurative language or poetry, as determined by the DM. If the famous thing you chose isn\u2019t actually famous, you hear sad musical notes played on a trombone, and the spell fails."
            },
            {
                "name": "Mass Cure Wounds",
                "school": "Abjuration",
                "time": "Action",
                "range": "60 feet",
                "comp": "V, S",
                "duration": "Instantaneous",
                "desc": "A wave of healing energy washes out from a point you can see within range. Choose up to six creatures in a 30-foot-radius Sphere centered on that point. Each target regains Hit Points equal to 5d8 plus your spellcasting ability modifier. **Using a Higher-Level Spell Slot.** The healing increases by 1d8 for each spell slot level above 5."
            },
            {
                "name": "Modify Memory",
                "school": "Enchantment",
                "time": "Action",
                "range": "30 feet",
                "comp": "V, S",
                "duration": "Concentration, up to 1 minute",
                "desc": "You attempt to reshape another creature\u2019s memories. One creature that you can see within range makes a Wisdom saving throw. If you are fighting the creature, it has Advantage on the save. On a failed save, the target has the Charmed condition for the duration. While Charmed in this way, the target also has the Incapacitated condition and is unaware of its surroundings, though it can hear you. If it takes any damage or is targeted by another spell, this spell ends, and no memories are modified. While this charm lasts, you can affect the target\u2019s memory of an event that it experienced within the last 24 hours and that lasted no more than 10 minutes. You can permanently eliminate all memory of the event, allow the target to recall the event with perfect clarity, change its memory of the event\u2019s details, or create a memory of some other event. You must speak to the target to describe how its memories are affected, and it must be able to understand your language for the modified memories to take root. Its mind fills in any gaps in the details of your description. If the spell ends before you finish describing the modified memories, the creature\u2019s memory isn\u2019t altered. Otherwise, the modified memories take hold when the spell ends. A modified memory doesn\u2019t necessarily affect how a creature behaves, particularly if the memory contradicts the creature\u2019s natural inclinations, alignment, or beliefs. An illogical modified memory, such as a false memory of how much the creature enjoyed swimming in acid, is dismissed as a bad dream. The DM might deem a modified memory too nonsensical to affect a creature. A Remove Curse or Greater Restoration spell cast on the target restores the creature\u2019s true memory. **Using a Higher-Level Spell Slot.** You can alter the target\u2019s memories of an event that took place up to 7 days ago (level 6 spell slot), 30 days ago (level 7 spell slot), 365 days ago (level 8 spell slot), or any time in the creature\u2019s past (level 9 spell slot)."
            },
            {
                "name": "Planar Binding",
                "school": "Abjuration",
                "time": "1 hour",
                "range": "60 feet",
                "comp": "V, S, M (a jewel worth 1,000+ GP, which the spell consumes)",
                "duration": "24 hours",
                "desc": "You attempt to bind a Celestial, an Elemental, a Fey, or a Fiend to your service. The creature must be within range for the entire casting of the spell. (Typically, the creature is first summoned into the center of the inverted version of the Magic Circle spell to trap it while this spell is cast.) At the completion of the casting, the target must succeed on a Charisma saving throw or be bound to serve you for the duration. If the creature was summoned or created by another spell, that spell\u2019s duration is extended to match the duration of this spell. A bound creature must follow your commands to the best of its ability. You might command the creature to accompany you on an adventure, to guard a location, or to deliver a message. If the creature is Hostile, it strives to twist your commands to achieve its own objectives. If the creature carries out your commands completely before the spell ends, it travels to you to report this fact if you are on the same plane of existence. If you are on a different plane, it returns to the place where you bound it and remains there until the spell ends. **Using a Higher-Level Spell Slot.** The duration increases with a spell slot of level 6 (10 days), 7 (30 days), 8 (180 days), and 9 (366 days)."
            },
            {
                "name": "Raise Dead",
                "school": "Necromancy",
                "time": "1 hour",
                "range": "Touch",
                "comp": "V, S, M (a diamond worth 500+ GP, which the spell consumes)",
                "duration": "Instantaneous",
                "desc": "With a touch, you revive a dead creature if it has been dead no longer than 10 days and it wasn\u2019t Undead when it died. The creature returns to life with 1 Hit Point. This spell also neutralizes any poisons that affected the creature at the time of death. This spell closes all mortal wounds, but it doesn\u2019t restore missing body parts. If the creature is lacking body parts or organs integral for its survival - its head, for instance - the spell automatically fails. Coming back from the dead is an ordeal. The target takes a \u22124 penalty to D20 Tests. Every time the target finishes a Long Rest, the penalty is reduced by 1 until it becomes 0."
            },
            {
                "name": "Rary's Telepathic Bond",
                "school": "Divination",
                "time": "Action or Ritual",
                "range": "30 feet",
                "comp": "V, S, M (two eggs)",
                "duration": "1 hour",
                "desc": "You forge a telepathic link among up to eight willing creatures of your choice within range, psychically linking each creature to all the others for the duration. Creatures that can\u2019t communicate in any languages aren\u2019t affected by this spell. Until the spell ends, the targets can communicate telepathically through the bond whether or not they share a language. The communication is possible over any distance, though it can\u2019t extend to other planes of existence."
            },
            {
                "name": "Scrying",
                "school": "Divination",
                "time": "10 minutes",
                "range": "Self",
                "comp": "V, S, M (a focus worth 1,000+ GP, such as a crystal ball, mirror, or water-filled font)",
                "duration": "Concentration, up to 10 minutes",
                "desc": "You can see and hear a creature you choose that is on the same plane of existence as you. The target makes a Wisdom saving throw, which is modified (see the tables below) by how well you know the target and the sort of physical connection you have to it. The target doesn\u2019t know what it is making the save against, only that it feels uneasy. On a successful save, the target isn\u2019t affected, and you can\u2019t use this spell on it again for 24 hours. On a failed save, the spell creates an Invisible, intangible sensor within 10 feet of the target. You can see and hear through the sensor as if you were there. The sensor moves with the target, remaining within 10 feet of it for the duration. If something can see the sensor, it appears as a luminous orb about the size of your fist. Instead of targeting a creature, you can target a location you have seen. When you do so, the sensor appears at that location and doesn\u2019t move."
            },
            {
                "name": "Seeming",
                "school": "Illusion",
                "time": "Action",
                "range": "30 feet",
                "comp": "V, S",
                "duration": "8 hours",
                "desc": "You give an illusory appearance to each creature of your choice that you can see within range. An unwilling target can make a Charisma saving throw, and if it succeeds, it is unaffected by this spell. You can give the same appearance or different ones to the targets. The spell can change the appearance of the targets\u2019 bodies and equipment. You can make each creature seem 1 foot shorter or taller and appear heavier or lighter. A target\u2019s new appearance must have the same basic arrangement of limbs as the target, but the extent of the illusion is otherwise up to you. The spell lasts for the duration. The changes wrought by this spell fail to hold up to physical inspection. For example, if you use this spell to add a hat to a creature\u2019s outfit, objects pass through the hat. A creature that takes the Study action to examine a target can make an Intelligence (Investigation) check against your spell save DC. If it succeeds, it becomes aware that the target is disguised."
            },
            {
                "name": "Synaptic Static",
                "school": "Enchantment",
                "time": "Action",
                "range": "120 feet",
                "comp": "V, S",
                "duration": "Instantaneous",
                "desc": "You cause psychic energy to erupt at a point within range. Each creature in a 20-foot-radius Sphere centered on that point makes an Intelligence saving throw, taking 8d6 Psychic damage on a failed save or half as much damage on a successful one. On a failed save, a target also has muddled thoughts for 1 minute. During that time, it subtracts 1d6 from all its attack rolls and ability checks, as well as any Constitution saving throws to maintain Concentration. The target makes an Intelligence saving throw at the end of each of its turns, ending the effect on itself on a success."
            },
            {
                "name": "Teleportation Circle",
                "school": "Conjuration",
                "time": "1 minute",
                "range": "10 feet",
                "comp": "V, M (rare inks worth 50+ GP, which the spell consumes)",
                "duration": "1 round",
                "desc": "As you cast the spell, you draw a 5-foot-radius circle on the ground inscribed with sigils that link your location to a permanent teleportation circle of your choice whose sigil sequence you know and that is on the same plane of existence as you. A shimmering portal opens within the circle you drew and remains open until the end of your next turn. Any creature that enters the portal instantly appears within 5 feet of the destination circle or in the nearest unoccupied space if that space is occupied. Many major temples, guildhalls, and other important places have permanent teleportation circles. Each circle includes a unique sigil sequence\u2014a string of runes arranged in a particular pattern. When you first gain the ability to cast this spell, you learn the sigil sequences for two destinations on the Material Plane, determined by the DM. You might learn additional sigil sequences during your adventures. You can commit a new sigil sequence to memory after studying it for 1 minute. You can create a permanent teleportation circle by casting this spell in the same location every day for 365 days."
            },
            {
                "name": "Yolande's Regal Presence",
                "school": "Enchantment",
                "time": "Action",
                "range": "Self",
                "comp": "Component: V, S, M (a miniature tiara)",
                "duration": "Concentration, up to 1 minute",
                "desc": "You surround yourself with unearthly majesty in a 10-foot Emanation. Whenever the Emanation enters the space of a creature you can see and whenever a creature you can see enters the Emanation or ends its turn there, you can force that creature to make a Wisdom saving throw. On a failed save, the target takes 4d6 Psychic damage and has the Prone condition, and you can push it up to 10 feet away. On a successful save, the target takes half as much damage only. A creature makes this save only once per turn."
            }
        ],
        "Level 6": [
            {
                "name": "Dirge",
                "school": "Enchantment",
                "time": "Action",
                "range": "Self",
                "comp": "V",
                "duration": "Concentration, up to 1 minute",
                "desc": "Deathly power fills a 60-foot Emanation originating from you for the duration. When you cast this spell, you can designate creatures to be unaffected by it. Any other creature can\u2019t regain Hit Points while in the Emanation. Whenever the Emanation enters a creature\u2019s space and whenever a creature enters the Emanation or ends its turn there, the creature makes a Constitution saving throw. On a failed save, the creature takes 3d10 Necrotic damage and has the Prone condition. On a successful save, the creature takes half as much damage and its Speed is halved. A creature makes this save only once per turn. **Casting as a Circle Spell.** Casting this as a Circle spell requires a minimum of two secondary casters. If the spell is cast as a Circle spell, its duration becomes Concentration, up to 10 minutes. A creature that fails its save against the spell\u2019s effect also gains 1 Exhaustion level. While the creature has Exhaustion levels, finishing a Long Rest neither restores lost Hit Points nor reduces the creature\u2019s Exhaustion level. When the spell is cast, each secondary caster must expend a level 4+ spell slot; otherwise, the spell fails."
            },
            {
                "name": "Eyebite",
                "school": "Necromancy",
                "time": "Action",
                "range": "Self",
                "comp": "V, S",
                "duration": "Concentration, up to 1 minute",
                "desc": "For the duration, your eyes become an inky void. One creature of your choice within 60 feet of you that you can see must succeed on a Wisdom saving throw or be affected by one of the following effects of your choice for the duration. On each of your turns until the spell ends, you can take a Magic action to target another creature but can\u2019t target a creature again if it has succeeded on a save against this casting of the spell. **Asleep.** The target has the Unconscious condition. It wakes up if it takes any damage or if another creature takes an action to shake it awake. **Panicked.** The target has the Frightened condition. On each of its turns, the Frightened target must take the Dash action and move away from you by the safest and shortest route available. If the target moves to a space at least 60 feet away from you where it can\u2019t see you, this effect ends. **Sickened.** The target has the Poisoned condition."
            },
            {
                "name": "Find the Path",
                "school": "Divination",
                "time": "1 minute",
                "range": "Self",
                "comp": "V, S, M (a set of divination tools - such as cards or runes - worth 100+ GP)",
                "duration": "Concentration, up to 1 day",
                "desc": "You magically sense the most direct physical route to a location you name. You must be familiar with the location, and the spell fails if you name a destination on another plane of existence, a moving destination (such as a mobile fortress), or an unspecific destination (such as \u201ca green dragon\u2019s lair\u201d). For the duration, as long as you are on the same plane of existence as the destination, you know how far it is and in what direction it lies. Whenever you face a choice of paths along the way there, you know which path is the most direct."
            },
            {
                "name": "Guards and Wards",
                "school": "Abjuration",
                "time": "1 hour",
                "range": "Touch",
                "comp": "V, S, M (a silver rod worth 10+ GP)",
                "duration": "24 hours",
                "desc": "You create a ward that protects up to 2,500 square feet of floor space. The warded area can be up to 20 feet tall, and you shape it as one 50-foot square, one hundred 5-foot squares that are contiguous, or twenty-five 10-foot squares that are contiguous. When you cast this spell, you can specify individuals that are unaffected by the spell\u2019s effects. You can also specify a password that, when spoken aloud within 5 feet of the warded area, makes the speaker immune to its effects. The spell creates the effects below within the warded area. Dispel Magic has no effect on *Guards and Wards* itself, but each of the following effects can be dispelled. If all four are dispelled, *Guards and Wards* ends. If you cast the spell every day for 365 days on the same area, the spell thereafter lasts until all its effects are dispelled. ***Corridors.*** Fog fills all the warded corridors, making them Heavily Obscured. In addition, at each intersection or branching passage offering a choice of direction, there is a 50 percent chance that a creature other than you believes it is going in the opposite direction from the one it chooses. ***Doors.*** All doors in the warded area are magically locked, as if sealed by the Arcane Lock spell. In addition, you can cover up to ten doors with an illusion to make them appear as plain sections of wall. ***Stairs.*** Webs fill all stairs in the warded area from top to bottom, as in the Web spell. These strands regrow in 10 minutes if they are destroyed while *Guards and Wards* lasts. ***Other Spell Effect.*** Place one of the following magical effects within the warded area:"
            },
            {
                "name": "Heroes' Feast",
                "school": "Conjuration",
                "time": "10 minutes",
                "range": "Self",
                "comp": "V, S, M (a gem-encrusted bowl worth 1,000+ GP, which the spell consumes)",
                "duration": "Instantaneous",
                "desc": "You conjure a feast that appears on a surface in an unoccupied 10-foot Cube next to you. The feast takes 1 hour to consume and disappears at the end of that time, and the beneficial effects don\u2019t set in until this hour is over. Up to twelve creatures can partake of the feast. A creature that partakes gains several benefits, which last for 24 hours. The creature has Resistance to Poison damage, and it has Immunity to the Frightened and Poisoned conditions. Its Hit Point maximum also increases by 2d10, and it gains the same number of Hit Points."
            },
            {
                "name": "Mass Suggestion",
                "school": "Enchantment",
                "time": "Action",
                "range": "60 feet",
                "comp": "V, M (a snake\u2019s tongue)",
                "duration": "24 hours",
                "desc": "You suggest a course of activity\u2014described in no more than 25 words\u2014to twelve or fewer creatures you can see within range that can hear and understand you. The suggestion must sound achievable and not involve anything that would obviously deal damage to any of the targets or their allies. For example, you could say, \u201cWalk to the village down that road, and help the villagers there harvest crops until sunset.\u201d Or you could say, \u201cNow is not the time for violence. Drop your weapons, and dance! Stop in an hour.\u201d Each target must succeed on a Wisdom saving throw or have the Charmed condition for the duration or until you or your allies deal damage to the target. Each Charmed target pursues the suggestion to the best of its ability. The suggested activity can continue for the entire duration, but if the suggested activity can be completed in a shorter time, the spell ends for a target upon completing it. **Using a Higher-Level Spell Slot.** The duration is longer with a spell slot of level 7 (10 days), 8 (30 days), or 9 (366 days)."
            },
            {
                "name": "Leomund's Lamentable Belaborment",
                "school": "Enchantment",
                "time": "Action",
                "range": "30 feet",
                "comp": "V",
                "duration": "1 Minute",
                "desc": "You proclaim an insightful or inflammatory statement, such as a claim about the politics of a nearby town. Each creature in a 10-foot-radius Sphere centered on a point you choose within range must succeed on an Intelligence saving throw or have the Charmed condition until the spell ends. Any creature that doesn\u2019t share a language with you or that has an Intelligence score lower than 3 automatically succeeds on the saving throw. While Charmed, a target must spend its turn discussing or arguing for or against your statement. For the duration, the target has a Speed of 0 and has the Blinded and Deafened conditions with respect to everyone except you and other targets affected by this spell. At the end of each of its turns, the target repeats the save, ending the spell on itself on a success."
            },
            {
                "name": "Otto's Irresistible Dance",
                "school": "Enchantment",
                "time": "Action",
                "range": "30 feet",
                "comp": "V",
                "duration": "Concentration, up to 1 minute",
                "desc": "One creature that you can see within range must make a Wisdom saving throw. On a successful save, the target dances comically until the end of its next turn, during which it must spend all its movement to dance in place. On a failed save, the target has the Charmed condition for the duration. While Charmed, the target dances comically, must use all its movement to dance in place, and has Disadvantage on Dexterity saving throws and attack rolls, and other creatures have Advantage on attack rolls against it. On each of its turns, the target can take an action to collect itself and repeat the save, ending the spell on itself on a success."
            },
            {
                "name": "Programmed Illusion",
                "school": "Illusion",
                "time": "Action",
                "range": "120 feet",
                "comp": "V, S, M (jade dust worth 25+ GP)",
                "duration": "Until dispelled",
                "desc": "You create an illusion of an object, a creature, or some other visible phenomenon within range that activates when a specific trigger occurs. The illusion is imperceptible until then. It must be no larger than a 30-foot Cube, and you decide when you cast the spell how the illusion behaves and what sounds it makes. This scripted performance can last up to 5 minutes. When the trigger you specify occurs, the illusion springs into existence and performs in the manner you described. Once the illusion finishes performing, it disappears and remains dormant for 10 minutes, after which the illusion can be activated again. The trigger can be as general or as detailed as you like, though it must be based on visual or audible phenomena that occur within 30 feet of the area. For example, you could create an illusion of yourself to appear and warn off others who attempt to open a trapped door. Physical interaction with the image reveals it to be illusory, since things can pass through it. A creature that takes the Study action to examine the image can determine that it is an illusion with a successful Intelligence (Investigation) check against your spell save DC. If a creature discerns the illusion for what it is, the creature can see through the image, and any noise it makes sounds hollow to the creature."
            },
            {
                "name": "True Seeing",
                "school": "Divination",
                "time": "Action",
                "range": "Touch",
                "comp": "V, S, M (mushroom powder worth 25+ GP, which the spell consumes)",
                "duration": "1 hour",
                "desc": "For the duration, the willing creature you touch has Truesight with a range of 120 feet."
            }
        ],
        "Level 7": [
            {
                "name": "Etherealness",
                "school": "Conjuration",
                "time": "Action",
                "range": "Self",
                "comp": "V, S",
                "duration": "Up to 8 hours",
                "desc": "You step into the border regions of the Ethereal Plane, where it overlaps with your current plane. You remain in the Border Ethereal for the duration. During this time, you can move in any direction. If you move up or down, every foot of movement costs an extra foot. You can perceive the plane you left, which looks gray, and you can\u2019t see anything there more than 60 feet away. While on the Ethereal Plane, you can affect and be affected only by creatures, objects, and effects on that plane. Creatures that aren\u2019t on the Ethereal Plane can\u2019t perceive or interact with you unless a feature gives them the ability to do so. When the spell ends, you return to the plane you left in the spot that corresponds to your space in the Border Ethereal. If you appear in an occupied space, you are shunted to the nearest unoccupied space and take Force damage equal to twice the number of feet you are moved. This spell ends instantly if you cast it while you are on the Ethereal Plane or a plane that doesn\u2019t border it, such as one of the Outer Planes. **Using a Higher-Level Spell Slot.** You can target up to three willing creatures (including yourself) for each spell slot level above 7. The creatures must be within 10 feet of you when you cast the spell."
            },
            {
                "name": "Forcecage",
                "school": "Evocation",
                "time": "Action",
                "range": "100 feet",
                "comp": "V, S, M (ruby dust worth 1,500+ GP, which the spell consumes)",
                "duration": "Concentration, up to 1 hour",
                "desc": "An immobile, Invisible, Cube-shaped prison composed of magical force springs into existence around an area you choose within range. The prison can be a cage or a solid box, as you choose. A prison in the shape of a cage can be up to 20 feet on a side and is made from 1/2-inch diameter bars spaced 1/2 inch apart. A prison in the shape of a box can be up to 10 feet on a side, creating a solid barrier that prevents any matter from passing through it and blocking any spells cast into or out from the area. When you cast the spell, any creature that is completely inside the cage\u2019s area is trapped. Creatures only partially within the area, or those too large to fit inside it, are pushed away from the center of the area until they are completely outside it. A creature inside the cage can\u2019t leave it by nonmagical means. If the creature tries to use teleportation or interplanar travel to leave, it must first make a Charisma saving throw. On a successful save, the creature can use that magic to exit the cage. On a failed save, the creature doesn\u2019t exit the cage and wastes the spell or effect. The cage also extends into the Ethereal Plane, blocking ethereal travel. This spell can\u2019t be dispelled by Dispel Magic."
            },
            {
                "name": "Fractured Awareness",
                "school": "Divination",
                "time": "Action",
                "range": "120 feet",
                "comp": "V, S",
                "duration": "Concentration, up to 1 minute",
                "desc": "You cause a creature to receive conflicting visions of multiple possible futures. Choose a creature you can see within range. The target makes an Intelligence saving throw. On a failed save, the target takes 12d10 Psychic damage and has Disadvantage on D20 Tests for the duration. On a successful save, the target takes half as much damage only, and the spell ends. At the end of each of its turns, an affected target repeats the save, ending the spell on a success."
            },
            {
                "name": "Mirage Arcane",
                "school": "Illusion",
                "time": "10 minutes",
                "range": "Sight",
                "comp": "V, S",
                "duration": "10 days",
                "desc": "You make terrain in an area up to 1 mile square look, sound, smell, and even feel like some other sort of terrain. Open fields or a road could be made to resemble a swamp, hill, crevasse, or some other rough or impassable terrain. A pond can be made to seem like a grassy meadow, a precipice like a gentle slope, or a rock-strewn gully like a wide and smooth road. Similarly, you can alter the appearance of structures or add them where none are present. The spell doesn\u2019t disguise, conceal, or add creatures. The illusion includes audible, visual, tactile, and olfactory elements, so it can turn clear ground into Difficult Terrain (or vice versa) or otherwise impede movement through the area. Any piece of the illusory terrain (such as a rock or stick) that is removed from the spell\u2019s area disappears immediately. Creatures with Truesight can see through the illusion to the terrain\u2019s true form; however, all other elements of the illusion remain, so while the creature is aware of the illusion\u2019s presence, the creature can still physically interact with the illusion."
            },
            {
                "name": "Mordenkainen's Magnificent Mansion",
                "school": "Conjuration",
                "time": "1 minute",
                "range": "300 feet",
                "comp": "V, S, M (a miniature door worth 15+ GP)",
                "duration": "24 hours",
                "desc": "You conjure a shimmering door in range that lasts for the duration. The door leads to an extradimensional dwelling and is 5 feet wide and 10 feet tall. You and any creature you designate when you cast the spell can enter the extradimensional dwelling as long as the door remains open. You can open or close it (no action required) if you are within 30 feet of it. While closed, the door is imperceptible. Beyond the door is a magnificent foyer with numerous chambers beyond. The dwelling\u2019s atmosphere is clean, fresh, and warm. You can create any floor plan you like for the dwelling, but it can\u2019t exceed 50 contiguous 10-foot Cubes. The place is furnished and decorated as you choose. It contains sufficient food to serve a nine-course banquet for up to 100 people. Furnishings and other objects created by this spell dissipate into smoke if removed from it. A staff of 100 near-transparent servants attends all who enter. You determine the appearance of these servants and their attire. They are invulnerable and obey your commands. Each servant can perform tasks that a human could perform, but they can\u2019t attack or take any action that would directly harm another creature. Thus the servants can fetch things, clean, mend, fold clothes, light fires, serve food, pour wine, and so on. The servants can\u2019t leave the dwelling. When the spell ends, any creatures or objects left inside the extradimensional space are expelled into the unoccupied spaces nearest to the entrance."
            },
            {
                "name": "Mordenkainen's Sword",
                "school": "Evocation",
                "time": "Action",
                "range": "90 feet",
                "comp": "V, S, M (a miniature sword worth 250+ GP)",
                "duration": "Concentration, up to 1 minute",
                "desc": "You create a spectral sword that hovers within range. It lasts for the duration. When the sword appears, you make a melee spell attack against a target within 5 feet of the sword. On a hit, the target takes Force damage equal to 4d12 plus your spellcasting ability modifier. On your later turns, you can take a Bonus Action to move the sword up to 30 feet to a spot you can see and repeat the attack against the same target or a different one."
            },
            {
                "name": "Power Word Fortify",
                "school": "Enchantment",
                "time": "Action",
                "range": "60 foot",
                "comp": "V",
                "duration": "Instantaneous",
                "desc": "You fortify up to six creatures you can see within range. The spell bestows 120 Temporary Hit Points, which you divide among the spell\u2019s recipients."
            },
            {
                "name": "Power Word Pain",
                "school": "Enchantment",
                "time": "Action",
                "range": "60 feet",
                "comp": "V",
                "duration": "1 minute",
                "desc": "You speak a word of power that causes waves of intense pain to assail one creature you can see within range. If the target has 100 Hit Points or fewer, it takes 6d8 Force damage and has the Charmed condition for the duration. Otherwise, it takes 6d8 Force damage only. While the target is Charmed, its Speed can be no more than 10 feet, and it has Disadvantage on D20 Tests except Constitution saving throws. In addition, when the target tries to cast a spell, it must first succeed on a Constitution saving throw, or the spell dissipates with no effect, and the action, Bonus Action, or Reaction used to cast it is wasted. If that spell was cast with a spell slot, the slot isn\u2019t expended. At the end of each of its turns, the Charmed target makes a Constitution saving throw, ending the spell on itself on a successful save."
            },
            {
                "name": "Prismatic Spray",
                "school": "Evocation",
                "time": "Action",
                "range": "Self",
                "comp": "V, S",
                "duration": "Instantaneous",
                "desc": "Eight rays of light flash from you in a 60-foot Cone. Each creature in the Cone makes a Dexterity saving throw. For each target, roll 1d8 to determine which color ray affects it, consulting the Prismatic Rays table."
            },
            {
                "name": "Project Image",
                "school": "Illusion",
                "time": "Action",
                "range": "500 miles",
                "comp": "V, S, M (a statuette of yourself worth 5+ GP)",
                "duration": "Concentration, up to 1 day",
                "desc": "You create an illusory copy of yourself that lasts for the duration. The copy can appear at any location within range that you have seen before, regardless of intervening obstacles. The illusion looks and sounds like you, but it is intangible. If the illusion takes any damage, it disappears, and the spell ends. You can see through the illusion\u2019s eyes and hear through its ears as if you were in its space. As a Magic action, you can move it up to 60 feet and make it gesture, speak, and behave in whatever way you choose. It mimics your mannerisms perfectly. Physical interaction with the image reveals it to be illusory, since things can pass through it. A creature that takes the Study action to examine the image can determine that it is an illusion with a successful Intelligence (Investigation) check against your spell save DC. If a creature discerns the illusion for what it is, the creature can see through the image, and any noise it makes sounds hollow to the creature."
            },
            {
                "name": "Regenerate",
                "school": "Transmutation",
                "time": "1 minute",
                "range": "Touch",
                "comp": "V, S, M (a prayer wheel)",
                "duration": "1 hour",
                "desc": "A creature you touch regains 4d8 + 15 Hit Points. For the duration, the target regains 1 Hit Point at the start of each of its turns, and any severed body parts regrow after 2 minutes."
            },
            {
                "name": "Resurrection",
                "school": "Necromancy",
                "time": "1 hour",
                "range": "Touch",
                "comp": "V, S, M (a diamond worth 1,000+ GP, which the spell consumes)",
                "duration": "Instantaneous",
                "desc": "With a touch, you revive a dead creature that has been dead for no more than a century, didn\u2019t die of old age, and wasn\u2019t Undead when it died. The creature returns to life with all its Hit Points. This spell also neutralizes any poisons that affected the creature at the time of death. This spell closes all mortal wounds and restores any missing body parts. Coming back from the dead is an ordeal. The target takes a \u22124 penalty to D20 Tests. Every time the target finishes a Long Rest, the penalty is reduced by 1 until it becomes 0. Casting this spell to revive a creature that has been dead for 365 days or longer taxes you. Until you finish a Long Rest, you can\u2019t cast spells again, and you have Disadvantage on D20 Tests."
            },
            {
                "name": "Reweave Fate",
                "school": "Divination",
                "time": "Reaction, which you take when a creature you can see within 60 feet of you fails a D20 Test",
                "range": "60 feet",
                "comp": "S",
                "duration": "Instantaneous",
                "desc": "You untangle a single thread of fate to encourage a different result. The creature that failed the D20 Test can reroll it with Advantage, and the creature must use the new roll. If the D20 Test is successful, the creature gains 6d10 Temporary Hit Points from its strengthened fate."
            },
            {
                "name": "Symbol",
                "school": "Abjuration",
                "time": "1 minute",
                "range": "Touch",
                "comp": "V, S, M (powdered diamond worth 1,000+ GP, which the spell consumes)",
                "duration": "Until dispelled or triggered",
                "desc": "You inscribe a harmful glyph either on a surface (such as a section of floor or wall) or within an object that can be closed (such as a book or chest). The glyph can cover an area no larger than 10 feet in diameter. If you choose an object, it must remain in place; if it is moved more than 10 feet from where you cast this spell, the glyph is broken, and the spell ends without being triggered. The glyph is nearly imperceptible and requires a successful Wisdom (Perception) check against your spell save DC to notice. When you inscribe the glyph, you set its trigger and choose which effect the symbol bears: Death, Discord, Fear, Pain, Sleep, or Stunning. Each one is explained below. **Set the Trigger.** You decide what triggers the glyph when you cast the spell. For glyphs inscribed on a surface, common triggers include touching or stepping on the glyph, removing another object covering it, or approaching within a certain distance of it. For glyphs inscribed within an object, common triggers include opening that object or seeing the glyph. You can refine the trigger so that only creatures of certain types activate it (for example, the glyph could be set to affect Aberrations). You can also set conditions for creatures that don\u2019t trigger the glyph, such as those who say a certain password. Once triggered, the glyph glows, filling a 60-foot-radius Sphere with Dim Light for 10 minutes, after which time the spell ends. Each creature in the Sphere when the glyph activates is targeted by its effect, as is a creature that enters the Sphere for the first time on a turn or ends its turn there. A creature is targeted only once per turn. **Death.** Each target makes a Constitution saving throw, taking 10d10 Necrotic damage on a failed save or half as much damage on a successful save. **Discord.** Each target makes a Wisdom saving throw. On a failed save, a target argues with other creatures for 1 minute. During this time, it is incapable of meaningful communication and has Disadvantage on attack rolls and ability checks. **Fear.** Each target must succeed on a Wisdom saving throw or have the Frightened condition for 1 minute. While Frightened, the target must move at least 30 feet away from the glyph on each of its turns, if able. **Pain.** Each target must succeed on a Constitution saving throw or have the Incapacitated condition for 1 minute. **Sleep.** Each target must succeed on a Wisdom saving throw or have the Unconscious condition for 10 minutes. A creature awakens if it takes damage or if someone takes an action to shake it awake. **Stunning.** Each target must succeed on a Wisdom saving throw or have the Stunned condition for 1 minute."
            },
            {
                "name": "Teleport",
                "school": "Conjuration",
                "time": "Action",
                "range": "10 feet",
                "comp": "V",
                "duration": "Instantaneous",
                "desc": "This spell instantly transports you and up to eight willing creatures that you can see within range, or a single object that you can see within range, to a destination you select. If you target an object, it must be Large or smaller, and it can\u2019t be held or carried by an unwilling creature. The destination you choose must be known to you, and it must be on the same plane of existence as you. Your familiarity with the destination determines whether you arrive there successfully. The DM rolls 1d100 and consults the Teleportation Outcome table and the explanations after it. **Familiarity.** Here are the meanings of the terms in the table\u2019s Familiarity column: **Mishap.** The spell\u2019s unpredictable magic results in a difficult journey. Each teleporting creature (or the target object) takes 3d10 Force damage, and the DM rerolls on the table to see where you wind up (multiple mishaps can occur, dealing damage each time). **Similar Area.** You and your group (or the target object) appear in a different area that\u2019s visually or thematically similar to the target area. You appear in the closest similar place. If you are heading for your home laboratory, for example, you might appear in another person\u2019s laboratory in the same city. **Off Target.** You and your group (or the target object) appear 2d12 miles away from the destination in a random direction. Roll 1d8 for the direction: **1**, east; **2**, southeast; **3**, south; **4**, southwest; **5**, west; **6**, northwest; **7**, north; or **8**, northeast. **On Target.** You and your group (or the target object) appear where you intended."
            },
            {
                "name": "Transfix",
                "school": "Enchantment",
                "time": "Action",
                "range": "Self",
                "comp": "V, S",
                "duration": "Concentration, up to 1 minute",
                "desc": "For the duration, your appearance becomes otherworldly and alluring. One creature of your choice that you can see within 60 feet of you must succeed on a Charisma saving throw or have the Charmed condition for the duration. While Charmed, the target has the Incapacitated condition, and if the target is more than 5 feet away from you, it moves on its turn toward you by the most direct route, trying to get within 5 feet of you. If the Charmed creature ends its turn within 5 feet of you, it takes 4d8 Psychic damage. The target doesn\u2019t avoid Opportunity Attacks when moving toward you, but before moving into damaging terrain (such as lava or a pit), the target repeats the save, ending the spell on itself on a success. Until the spell ends, you can take a Magic action on subsequent turns to target another creature, but you can\u2019t target a creature again if it has succeeded on a save against this casting of the spell. **Using a Higher-Level Spell Slot.** The damage increases by 1d8 for each spell slot level above 7."
            }
        ],
        "Level 8": [
            {
                "name": "Power Word Stun",
                "school": "Enchantment",
                "time": "Action",
                "range": "60 feet",
                "comp": "V",
                "duration": "Instantaneous",
                "desc": "You overwhelm the mind of one creature you can see within range. If the target has 150 Hit Points or fewer, it has the Stunned condition. Otherwise, its Speed is 0 until the start of your next turn. The Stunned target makes a Constitution saving throw at the end of each of its turns, ending the condition on itself on a success."
            },
            {
                "name": "Antipathy/Sympathy",
                "school": "Enchantment",
                "time": "1 Hour",
                "range": "60 Feet",
                "comp": "V, S, M (a mix of vinegar and honey)",
                "duration": "10 Days",
                "desc": "As you cast the spell, choose whether it creates antipathy or sympathy, and target one creature or object that is Huge or smaller. Then specify a kind of creature, such as red dragons, goblins, or vampires. A creature of the chosen kind makes a Wisdom saving throw when it comes within 120 feet of the target. Your choice of antipathy or sympathy determines what happens to a creature when it fails that save: **Antipathy.** The creature has the Frightened condition. The Frightened creature must use its movement on its turns to get as far away as possible from the target, moving by the safest route. **Sympathy.** The creature has the Charmed condition. The Charmed creature must use its movement on its turns to get as close as possible to the target, moving by the safest route. If the creature is within 5 feet of the target, the creature can\u2019t willingly move away. If the target damages the Charmed creature, that creature can make a Wisdom saving throw to end the effect, as described below. **Ending the Effect.** If the Frightened or Charmed creature ends its turn more than 120 feet away from the target, the creature makes a Wisdom saving throw. On a successful save, the creature is no longer affected by the target. A creature that successfully saves against this effect is immune to it for 1 minute, after which it can be affected again."
            },
            {
                "name": "Befuddlement",
                "school": "Enchantment",
                "time": "Action",
                "range": "150 feet",
                "comp": "V, S, M (a key ring with no keys)",
                "duration": "Instantaneous",
                "desc": "You blast the mind of a creature that you can see within range. The target makes an Intelligence saving throw. On a failed save, the target takes 10d12 Psychic damage and can't cast spells or take the Magic action. At the end of every 30 days, the target repeats the save, ending the effect on a success. The effect can also be ended by the Greater Restoration, Heal, or Wish spell. On a successful save, the target takes half as much damage only."
            },
            {
                "name": "Dominate Monster",
                "school": "Enchantment",
                "time": "Action",
                "range": "60 feet",
                "comp": "V, S",
                "duration": "Concentration, up to 1 hour",
                "desc": "One creature you can see within range must succeed on a Wisdom saving throw or have the Charmed condition for the duration. The target has Advantage on the save if you or your allies are fighting it. Whenever the target takes damage, it repeats the save, ending the spell on itself on a success. You have a telepathic link with the Charmed target while the two of you are on the same plane of existence. On your turn, you can use this link to issue commands to the target (no action required), such as \u201cAttack that creature,\u201d \u201cMove over there,\u201d or \u201cFetch that object.\u201d The target does its best to obey on its turn. If it completes an order and doesn\u2019t receive further direction from you, it acts and moves as it likes, focusing on protecting itself. You can command the target to take a Reaction but must take your own Reaction to do so. **Using a Higher-Level Spell Slot.** Your Concentration can last longer with a level 9 spell slot (up to 8 hours)."
            },
            {
                "name": "Entrancing Mirrors",
                "school": "Illusion",
                "time": "Action",
                "range": "90 feet",
                "comp": "V, S, M (a mirror shard)",
                "duration": "Concentration, up to 1 minute",
                "desc": "You create dozens of illusory mirrors to confuse up to three creatures of your choice that you can see within range. Each target makes an Intelligence saving throw. On a failed save, a target takes 7d6 Psychic damage and has the Stunned condition. While the target is Stunned, its Speed is halved. On a successful save, a target takes half as much damage only. A Stunned target repeats the Intelligence saving throw at the end of each of its turns, ending the spell on itself on a success."
            },
            {
                "name": "Glibness",
                "school": "Enchantment",
                "time": "Action",
                "range": "Self",
                "comp": "V",
                "duration": "1 hour",
                "desc": "Until the spell ends, when you make a Charisma check, you can replace the number you roll with a 15. Additionally, no matter what you say, magic that would determine if you are telling the truth indicates that you are being truthful."
            },
            {
                "name": "Mind Blank",
                "school": "Abjuration",
                "time": "Action",
                "range": "Touch",
                "comp": "V, S",
                "duration": "24 hours",
                "desc": "Until the spell ends, one willing creature you touch has Immunity to Psychic damage and the Charmed condition. The target is also unaffected by anything that would sense its emotions or alignment, read its thoughts, or magically detect its location, and no spell - not even Wish - can gather information about the target, observe it remotely, or control its mind."
            }
        ],
        "Level 9": [
            {
                "name": "Foresight",
                "school": "Divination",
                "time": "1 minute",
                "range": "Touch",
                "comp": "V, S, M (a hummingbird feather)",
                "duration": "8 hours",
                "desc": "You touch a willing creature and bestow a limited ability to see into the immediate future. For the duration, the target has Advantage on D20 Tests, and other creatures have Disadvantage on attack rolls against it. The spell ends early if you cast it again."
            },
            {
                "name": "Power Word Heal",
                "school": "Enchantment",
                "time": "Action",
                "range": "60 feet",
                "comp": "V",
                "duration": "Instantaneous",
                "desc": "A wave of healing energy washes over one creature you can see within range. The target regains all its Hit Points. If the creature has the Charmed, Frightened, Paralyzed, Poisoned, or Stunned condition, the condition ends. If the creature has the Prone condition, it can use its Reaction to stand up."
            },
            {
                "name": "Power Word Kill",
                "school": "Enchantment",
                "time": "Action",
                "range": "60 feet",
                "comp": "V",
                "duration": "Instantaneous",
                "desc": "You compel one creature you can see within range to die. If the target has 100 Hit Points or fewer, it dies. Otherwise, it takes 12d12 Psychic damage."
            },
            {
                "name": "Prismatic Wall",
                "school": "Abjuration",
                "time": "Action",
                "range": "60 feet",
                "comp": "V, S",
                "duration": "10 minutes",
                "desc": "A shimmering, multicolored plane of light forms a vertical opaque wall\u2014up to 90 feet long, 30 feet high, and 1 inch thick - centered on a point within range. Alternatively, you shape the wall into a globe up to 30 feet in diameter centered on a point within range. The wall lasts for the duration. If you position the wall in a space occupied by a creature, the spell ends instantly without effect. The wall sheds Bright Light within 100 feet and Dim Light for an additional 100 feet. You and creatures you designate when you cast the spell can pass through and be near the wall without harm. If another creature that can see the wall moves within 20 feet of it or starts its turn there, the creature must succeed on a Constitution saving throw or have the Blinded condition for 1 minute. The wall consists of seven layers, each with a different color. When a creature reaches into or passes through the wall, it does so one layer at a time through all the layers. Each layer forces the creature to make a Dexterity saving throw or be affected by that layer\u2019s properties as described in the Prismatic Layers table. The wall, which has AC 10, can be destroyed one layer at a time, in order from red to violet, by means specific to each layer. If a layer is destroyed, it is gone for the duration. Antimagic Field has no effect on the wall, and Dispel Magic can affect only the violet layer."
            },
            {
                "name": "True Polymorph",
                "school": "Transmutation",
                "time": "Action",
                "range": "30 feet",
                "comp": "V, S, M (a drop of mercury, a dollop of gum arabic, and a wisp of smoke)",
                "duration": "Concentration, up to 1 hour",
                "desc": "Choose one creature or nonmagical object that you can see within range. The creature shape-shifts into a different creature or a nonmagical object, or the object shape-shifts into a creature (the object must be neither worn nor carried). The transformation lasts for the duration or until the target dies or is destroyed, but if you maintain Concentration on this spell for the full duration, the spell lasts until dispelled. An unwilling creature can make a Wisdom saving throw, and if it succeeds, it isn't affected by this spell. **Creature into Creature.** If you turn a creature into another kind of creature, the new form can be any kind you choose that has a Challenge Rating equal to or less than the target\u2019s Challenge Rating or level. The target's game statistics are replaced by the stat block of the new form, but it retains its Hit Points, Hit Point Dice, alignment, and personality. The target gains a number of Temporary Hit Points equal to the Hit Points of the new form. These Temporary Hit Points vanish if any remain when the spell ends. The target is limited in the actions it can perform by the anatomy of its new form, and it can't speak or cast spells. The target's gear melds into the new form. The creature can't use or otherwise benefit from any of that equipment. **Object into Creature.** You can turn an object into any kind of creature, as long as the creature's size is no larger than the object's size and the creature has a Challenge Rating of 9 or lower. The creature is Friendly to you and your allies. In combat, it takes its turns immediately after yours, and it obeys your commands. If the spell lasts more than an hour, you no longer control the creature. It might remain Friendly to you, depending on how you have treated it. **Creature into Object.** If you turn a creature into an object, it transforms along with whatever it is wearing and carrying into that form, as long as the object's size is no larger than the creature's size. The creature's statistics become those of the object, and the creature has no memory of time spent in this form after the spell ends and it returns to normal."
            },
            {
                "name": "Vision of Elapsing Eons",
                "school": "Illusion",
                "time": "Action",
                "range": "120 feet",
                "comp": "V, S",
                "duration": "1 minute",
                "desc": "You trick a creature you can see within range into believing it is watching itself and its surroundings crumble away, as if eons were passing in moments. The target must succeed on an Intelligence saving throw or take 10d12 Psychic damage and have the Paralyzed condition for the duration."
            }
        ]
    },
    "Warlock": {
        "Cantrips": [
            {
                "name": "Blade Ward",
                "school": "Abjuration",
                "time": "Action",
                "range": "Self",
                "comp": "V, S",
                "duration": "Concentration, up to 1 minute",
                "desc": "Whenever a creature makes an attack roll against you before the spell ends, the attacker subtracts 1d4 from the attack roll."
            },
            {
                "name": "Chill Touch",
                "school": "Necromancy",
                "time": "Action",
                "range": "Touch",
                "comp": "V, S",
                "duration": "Instantaneous",
                "desc": "Channeling the chill of the grave, make a melee spell attack against a target within reach. On a hit, the target takes 1d10 Necrotic damage, and it can\u2019t regain Hit Points until the end of your next turn. **Cantrip Upgrade.** The damage increases by 1d10 when you reach levels 5 (2d10), 11 (3d10), and 17 (4d10)."
            },
            {
                "name": "Eldritch Blast",
                "school": "Evocation",
                "time": "Action",
                "range": "120 feet",
                "comp": "V, S",
                "duration": "Instantaneous",
                "desc": "You hurl a beam of crackling energy. Make a ranged spell attack against one creature or object in range. On a hit, the target takes 1d10 Force damage. **Cantrip Upgrade.** The spell creates two beams at level 5, three beams at level 11, and four beams at level 17. You can direct the beams at the same target or at different ones. Make a separate attack roll for each beam."
            },
            {
                "name": "Friends",
                "school": "Enchantment",
                "time": "Action",
                "range": "10 feet",
                "comp": "S, M (some makeup)",
                "duration": "Concentration, up to 1 minute",
                "desc": "You magically emanate a sense of friendship toward one creature you can see within range. The target must succeed on a Wisdom saving throw or have the Charmed condition for the duration. The target succeeds automatically if it isn\u2019t a Humanoid, if you\u2019re fighting it, or if you have cast this spell on it within the past 24 hours. The spell ends early if the target takes damage or if you make an attack roll, deal damage, or force anyone to make a saving throw. When the spell ends, the target knows it was Charmed by you."
            },
            {
                "name": "Mage Hand",
                "school": "Conjuration",
                "time": "Action",
                "range": "30 feet",
                "comp": "V, S",
                "duration": "1 minute",
                "desc": "A spectral, floating hand appears at a point you choose within range. The hand lasts for the duration. The hand vanishes if it is ever more than 30 feet away from you or if you cast this spell again. When you cast the spell, you can use the hand to manipulate an object, open an unlocked door or container, stow or retrieve an item from an open container, or pour the contents out of a vial. As a Magic action on your later turns, you can control the hand thus again. As part of that action, you can move the hand up to 30 feet. The hand can\u2019t attack, activate magic items, or carry more than 10 pounds."
            },
            {
                "name": "Mind Sliver",
                "school": "Enchantment",
                "time": "Action",
                "range": "60 feet",
                "comp": "V",
                "duration": "1 round",
                "desc": "You try to temporarily sliver the mind of one creature you can see within range. The target must succeed on an Intelligence saving throw or take 1d6 Psychic damage and subtract 1d4 from the next saving throw it makes before the end of your next turn. **Cantrip Upgrade.** The damage increases by 1d6 when you reach levels 5 (2d6), 11 (3d6), and 17 (4d6)."
            },
            {
                "name": "Minor Illusion",
                "school": "Illusion",
                "time": "Action",
                "range": "30 feet",
                "comp": "S, M (a bit of fleece)",
                "duration": "1 minute",
                "desc": "You create a sound or an image of an object within range that lasts for the duration. See the descriptions below for the effects of each. The illusion ends if you cast this spell again. If a creature takes a Study action to examine the sound or image, the creature can determine that it is an illusion with a successful Intelligence (Investigation) check against your spell save DC. If a creature discerns the illusion for what it is, the illusion becomes faint to the creature. **Sound.** If you create a sound, its volume can range from a whisper to a scream. It can be your voice, someone else\u2019s voice, a lion\u2019s roar, a beating of drums, or any other sound you choose. The sound continues unabated throughout the duration, or you can make discrete sounds at different times before the spell ends. **Image.** If you create an image of an object\u2014such as a chair, muddy footprints, or a small chest\u2014it must be no larger than a 5-foot Cube. The image can\u2019t create sound, light, smell, or any other sensory effect. Physical interaction with the image reveals it to be an illusion, since things can pass through it."
            },
            {
                "name": "Poison Spray",
                "school": "Necromancy",
                "time": "Action",
                "range": "30 feet",
                "comp": "V, S",
                "duration": "Instantaneous",
                "desc": "You spray toxic mist at a creature within range. Make a ranged spell attack against the target. On a hit, the target takes 1d12 Poison damage. **Cantrip Upgrade.** The damage increases by 1d12 when you reach levels 5 (2d12), 11 (3d12), and 17 (4d12)."
            },
            {
                "name": "Prestidigitation",
                "school": "Transmutation",
                "time": "Action",
                "range": "10 feet",
                "comp": "V, S",
                "duration": "Up to 1 hour",
                "desc": "You create a magical effect within range. Choose the effect from the options below. If you cast this spell multiple times, you can have up to three of its non-instantaneous effects active at a time. **Sensory Effect.** You create an instantaneous, harmless sensory effect, such as a shower of sparks, a puff of wind, faint musical notes, or an odd odor. **Fire Play.** You instantaneously light or snuff out a candle, a torch, or a small campfire. **Clean or Soil.** You instantaneously clean or soil an object no larger than 1 cubic foot. **Minor Sensation.** You chill, warm, or flavor up to 1 cubic foot of nonliving material for 1 hour. **Magic Mark.** You make a color, a small mark, or a symbol appear on an object or a surface for 1 hour. **Minor Creation.** You create a nonmagical trinket or an illusory image that can fit in your hand. It lasts until the end of your next turn. A trinket can deal no damage and has no monetary worth."
            },
            {
                "name": "Spare the Dying",
                "school": "Necromancy",
                "time": "Action",
                "range": "30 feet",
                "comp": "V, S",
                "duration": "Instantaneous",
                "desc": "You touch a creature (or target a creature within 30 feet via Among the Dead) that has 0 Hit Points. That creature becomes Stable."
            },
            {
                "name": "Thunderclap",
                "school": "Evocation",
                "time": "Action",
                "range": "Self",
                "comp": "S",
                "duration": "Instantaneous",
                "desc": "Each creature in a 5-foot Emanation originating from you must succeed on a Constitution saving throw or take 1d6 Thunder damage. The spell\u2019s thunderous sound can be heard up to 100 feet away. **Cantrip Upgrade.** The damage increases by 1d6 when you reach levels 5 (2d6), 11 (3d6), and 17 (4d6)."
            },
            {
                "name": "Toll the Dead",
                "school": "Necromancy",
                "time": "Action",
                "range": "60 feet",
                "comp": "V, S",
                "duration": "Instantaneous",
                "desc": "You point at one creature you can see within range, and the single chime of a dolorous bell is audible within 10 feet of the target. The target must succeed on a Wisdom saving throw or take 1d8 Necrotic damage. If the target is missing any of its Hit Points, it instead takes 1d12 Necrotic damage. **Cantrip Upgrade.** The damage increases by one die when you reach levels 5 (2d8 or 2d12), 11 (3d8 or 3d12), and 17 (4d8 or 4d12)."
            },
            {
                "name": "True Strike",
                "school": "Divination",
                "time": "Action",
                "range": "Self",
                "comp": "S, M (a weapon with which you have proficiency and that is worth 1+ CP)",
                "duration": "Instantaneous",
                "desc": "Guided by a flash of magical insight, you make one attack with the weapon used in the spell\u2019s casting. The attack uses your spellcasting ability for the attack and damage rolls instead of using Strength or Dexterity. If the attack deals damage, it can be Radiant damage or the weapon\u2019s normal damage type (your choice). **Cantrip Upgrade.** Whether you deal Radiant damage or the weapon\u2019s normal damage type, the attack deals extra Radiant damage when you reach levels 5 (1d6), 11 (2d6), and 17 (3d6)."
            }
        ],
        "Level 1": [
            {
                "name": "Armor of Agathys",
                "school": "Abjuration",
                "time": "Bonus Action",
                "range": "Self",
                "comp": "V, S, M (a shard of blue glass)",
                "duration": "1 Hour",
                "desc": "Protective magical frost surrounds you. You gain 5 Temporary Hit Points. If a creature hits you with a melee attack roll before the spell ends, the creature takes 5 Cold damage. The spell ends early if you have no Temporary Hit Points. **Using a Higher-Level Spell Slot.** The Temporary Hit Points and the Cold damage both increase by 5 for each spell slot level above 1."
            },
            {
                "name": "Arms of Hadar",
                "school": "Conjuration",
                "time": "Action",
                "range": "Self",
                "comp": "V, S",
                "duration": "Instantaneous",
                "desc": "Invoking Hadar, you cause tendrils to erupt from yourself. Each creature in a 10-foot Emanation originating from you makes a Strength saving throw. On a failed save, a target takes 2d6 Necrotic damage and can\u2019t take Reactions until the start of its next turn. On a successful save, a target takes half as much damage only. **Using a Higher-Level Spell Slot.** The damage increases by 1d6 for each spell slot level above 1."
            },
            {
                "name": "Bane",
                "school": "Enchantment",
                "time": "Action",
                "range": "30 feet",
                "comp": "V, S, M (a drop of blood)",
                "duration": "Concentration, up to 1 minute",
                "desc": "Up to three creatures of your choice that you can see within range must each make a Charisma saving throw. Whenever a target that fails this save makes an attack roll or a saving throw before the spell ends, the target must subtract 1d4 from the attack roll or save. **Using a Higher-Level Spell Slot.** You can target one additional creature for each spell slot level above 1."
            },
            {
                "name": "Charm Person",
                "school": "Enchantment",
                "time": "Action",
                "range": "30 feet",
                "comp": "V, S",
                "duration": "1 hour",
                "desc": "One Humanoid you can see within range makes a Wisdom saving throw. It does so with Advantage if you or your allies are fighting it. On a failed save, the target has the Charmed condition until the spell ends or until you or your allies damage it. The Charmed creature is Friendly to you. When the spell ends, the target knows it was Charmed by you. **Using a Higher-Level Spell Slot.** You can target one additional creature for each spell slot level above 1."
            },
            {
                "name": "Comprehend Languages",
                "school": "Divination",
                "time": "Action or Ritual",
                "range": "Self",
                "comp": "V, S, M (a pinch of soot and salt)",
                "duration": "1 hour",
                "desc": "For the duration, you understand the literal meaning of any language that you hear or see signed. You also understand any written language that you see, but you must be touching the surface on which the words are written. It takes about 1 minute to read one page of text. This spell doesn't decode symbols or secret messages."
            },
            {
                "name": "Detect Magic",
                "school": "Divination",
                "time": "Action or Ritual",
                "range": "Self",
                "comp": "V, S",
                "duration": "Concentration, up to 10 minutes",
                "desc": "For the duration, you sense the presence of magical effects within 30 feet of yourself. If you sense such effects, you can take the Magic action to see a faint aura around any visible creature or object in the area that bears the magic, and if an effect was created by a spell, you learn the spell's school of magic. The spell is blocked by 1 foot of stone, dirt, or wood; 1 inch of metal; or a thin sheet of lead."
            },
            {
                "name": "Expeditious Retreat",
                "school": "Transmutation",
                "time": "Bonus Action",
                "range": "Self",
                "comp": "V, S",
                "duration": "Concentration, up to 10 minutes",
                "desc": "You take the Dash action, and until the spell ends, you can take that action again as a Bonus Action."
            },
            {
                "name": "Hellish Rebuke",
                "school": "Evocation",
                "time": "Reaction, which you take in response to taking damage from a creature that you can see within 60 feet of yourself",
                "range": "60 feet",
                "comp": "V, S",
                "duration": "Instantaneous",
                "desc": "The creature that damaged you is momentarily surrounded by green flames. It makes a Dexterity saving throw, taking 2d10 Fire damage on a failed save or half as much damage on a successful one. **Using a Higher-Level Spell Slot.** The damage increases by 1d10 for each spell slot level above 1."
            },
            {
                "name": "Hex",
                "school": "Enchantment",
                "time": "Bonus Action",
                "range": "90 feet",
                "comp": "V, S, M (the petrified eye of a newt)",
                "duration": "Concentration, up to 1 hour",
                "desc": "You place a curse on a creature that you can see within range. Until the spell ends, you deal an extra 1d6 Necrotic damage to the target whenever you hit it with an attack roll. Also, choose one ability when you cast the spell. The target has Disadvantage on ability checks made with the chosen ability. If the target drops to 0 Hit Points before this spell ends, you can take a Bonus Action on a later turn to curse a new creature. **Using a Higher-Level Spell Slot.** Your Concentration can last longer with a spell slot of level 2 (up to 4 hours), 3\u20134 (up to 8 hours), or 5+ (24 hours)."
            },
            {
                "name": "Illusory Script",
                "school": "Illusion",
                "time": "1 minute or Ritual",
                "range": "Touch",
                "comp": "S, M (ink worth 10+ GP, which the spell consumes)",
                "duration": "10 days",
                "desc": "You write on parchment, paper, or another suitable material and imbue it with an illusion that lasts for the duration. To you and any creatures you designate when you cast the spell, the writing appears normal, seems to be written in your hand, and conveys whatever meaning you intended when you wrote the text. To all others, the writing appears as if it were written in an unknown or magical script that is unintelligible. Alternatively, the illusion can alter the meaning, handwriting, and language of the text, though the language must be one you know. If the spell is dispelled, the original script and the illusion both disappear. A creature that has Truesight can read the hidden message."
            },
            {
                "name": "Protection from Evil and Good",
                "school": "Abjuration",
                "time": "Action",
                "range": "Touch",
                "comp": "V, S, M (a flask of Holy Water worth 25+ GP, which the spell consumes)",
                "duration": "Concentration up to 10 minutes",
                "desc": "Until the spell ends, one willing creature you touch is protected against creatures that are Aberrations, Celestials, Elementals, Fey, Fiends, or Undead. The protection grants several benefits. Creatures of those types have Disadvantage on attack rolls against the target. The target also can\u2019t be possessed by or gain the Charmed or Frightened conditions from them. If the target is already possessed, Charmed, or Frightened by such a creature, the target has Advantage on any new saving throw against the relevant effect."
            },
            {
                "name": "Speak with Animals",
                "school": "Divination",
                "time": "Action or Ritual",
                "range": "Self",
                "comp": "V, S",
                "duration": "10 minutes",
                "desc": "For the duration, you can comprehend and verbally communicate with Beasts, and you can use any of the Influence action\u2019s skill options with them. Most Beasts have little to say about topics that don\u2019t pertain to survival or companionship, but at minimum, a Beast can give you information about nearby locations and monsters, including whatever it has perceived within the past day."
            },
            {
                "name": "Tasha's Hideous Laughter",
                "school": "Enchantment",
                "time": "Action",
                "range": "30 feet",
                "comp": "V, S, M (a tart and a feather)",
                "duration": "Concentration, up to 1 minute",
                "desc": "One creature of your choice that you can see within range makes a Wisdom saving throw. On a failed save, it has the Prone and Incapacitated conditions for the duration. During that time, it laughs uncontrollably if it\u2019s capable of laughter, and it can\u2019t end the Prone condition on itself. At the end of each of its turns and each time it takes damage, it makes another Wisdom saving throw. The target has Advantage on the save if the save is triggered by damage. On a successful save, the spell ends. **Using a Higher-Level Spell Slot.** You can target one additional creature for each spell slot level above 1."
            },
            {
                "name": "Unseen Servant",
                "school": "Conjuration",
                "time": "Action or Ritual",
                "range": "60 feet",
                "comp": "V, S, M (a bit of string and of wood)",
                "duration": "1 hour",
                "desc": "This spell creates an Invisible, mindless, shapeless, Medium force that performs simple tasks at your command until the spell ends. The servant springs into existence in an unoccupied space on the ground within range. It has AC 10, 1 Hit Point, and a Strength of 2, and it can\u2019t attack. If it drops to 0 Hit Points, the spell ends. Once on each of your turns as a Bonus Action, you can mentally command the servant to move up to 15 feet and interact with an object. The servant can perform simple tasks that a human could do, such as fetching things, cleaning, mending, folding clothes, lighting fires, serving food, and pouring drinks. Once you give the command, the servant performs the task to the best of its ability until it completes the task, then waits for your next command. If you command the servant to perform a task that would move it more than 60 feet away from you, the spell ends."
            },
            {
                "name": "Witch Bolt",
                "school": "Evocation",
                "time": "Action",
                "range": "60 feet",
                "comp": "V, S, M (a twig struck by lightning)",
                "duration": "Concentration, up to 1 minute",
                "desc": "A beam of crackling energy lances toward a creature within range, forming a sustained arc of lightning between you and the target. Make a ranged spell attack against it. On a hit, the target takes 2d12 Lightning damage. On each of your subsequent turns, you can take a Bonus Action to deal 1d12 Lightning damage to the target automatically, even if the first attack missed. The spell ends if the target is ever outside the spell\u2019s range or if it has Total Cover from you. **Using a Higher-Level Spell Slot.** The initial damage increases by 1d12 for each spell slot level above 1."
            }
        ],
        "Level 2": [
            {
                "name": "Battle Familiar",
                "school": "Conjuration",
                "time": "Action",
                "range": "10 feet",
                "comp": "V, S, M (a diamond worth 25+ GP)",
                "duration": "1 hour",
                "desc": "You conjure a familiar imbued with magical might. The familiar appears in an unoccupied space within range; resembles an animal of your choice but is a Celestial, Fey, or Fiend (your choice); and uses the **Battle Familiar** stat block. When you cast this spell, choose the Brute, Flyer, or Stalker form. The choice determines certain details in the stat block. **Combat.** The familiar is an ally to you and your allies. It rolls its own Initiative and acts on its own turn. **Disappearance of the Familiar.** The battle familiar disappears when the spell ends, if it drops to 0 Hit Points, or if you die. When it disappears, it leaves behind in its space anything it was wearing or carrying. If you cast this spell again, you decide whether you summon the familiar that disappeared or a different one. **One Familiar at a Time.** You can\u2019t have more than one familiar at a time. If you cast this spell while you already have a familiar from this spell, that familiar is replaced by the new one. If you have a familiar from the Find Familiar spell when you cast this spell, you empower your existing familiar rather than conjuring a new one. For the duration, your familiar can attack in addition to taking other actions as normal, and your familiar\u2019s game statistics are replaced by the **Battle Familiar** stat block, but it retains its creature type, alignment, Hit Points, Hit Point Dice, and any features granted by the Find Familiar spell. Your familiar gains a number of Temporary Hit Points equal to the Hit Points of the battle familiar. *Battle Familiar* ends early if the familiar has no more Temporary Hit Points left, and these Temporary Hit Points vanish if any remain when *Battle Familiar* ends. Your familiar reverts to its previous form when *Battle Familiar* ends. **Using a Higher-Level Spell Slot.** Use the spell slot\u2019s level for the spell\u2019s level in the stat block."
            },
            {
                "name": "Cloud Of Daggers",
                "school": "Conjuration",
                "time": "Action",
                "range": "60 feet",
                "comp": "V, S, M (a sliver of glass)",
                "duration": "Concentration, up to 1 minute",
                "desc": "You conjure spinning daggers in a 5-foot Cube centered on a point within range. Each creature in that area takes 4d4 Slashing damage. A creature also takes this damage if it enters the Cube or ends its turn there or if the Cube moves into its space. A creature takes this damage only once per turn. On your later turns, you can take a Magic action to teleport the Cube up to 30 feet. **Using a Higher-Level Spell Slot.** The damage increases by 2d4 for each spell slot level above 2."
            },
            {
                "name": "Crown Of Madness",
                "school": "Enchantment",
                "time": "Action",
                "range": "120 feet",
                "comp": "V, S",
                "duration": "Concentration, up to 1 minute",
                "desc": "One creature that you can see within range must succeed on a Wisdom saving throw or have the Charmed condition for the duration. The creature succeeds automatically if it isn\u2019t Humanoid. A spectral crown appears on the Charmed target's head, and it must use its action before moving on each of its turns to make a melee attack against a creature other than itself that you mentally choose. The target can act normally on its turn if you choose no creature or if no creature is within its reach. The target repeats the save at the end of each of its turns, ending the spell on itself on a success. On your later turns, you must take the Magic action to maintain control of the target, or the spell ends."
            },
            {
                "name": "Darkness",
                "school": "Evocation",
                "time": "Action",
                "range": "60 feet",
                "comp": "V, M (bat fur and a piece of coal)",
                "duration": "Concentration, up to 10 minutes",
                "desc": "For the duration, magical Darkness spreads from a point within range and fills a 15-foot-radius Sphere. Darkvision can\u2019t see through it, and nonmagical light can\u2019t illuminate it. Alternatively, you cast the spell on an object that isn\u2019t being worn or carried, causing the Darkness to fill a 15-foot Emanation originating from that object. Covering that object with something opaque, such as a bowl or helm, blocks the Darkness. If any of this spell\u2019s area overlaps with an area of Bright Light or Dim Light created by a spell of level 2 or lower, that other spell is dispelled."
            },
            {
                "name": "Dueling Ground",
                "school": "Abjuration",
                "time": "10 minutes or Ritual",
                "range": "Touch",
                "comp": "V, S, M (a silk flag worth 100+ GP)",
                "duration": "1 hour",
                "desc": "You create a magical dueling ground bounded by a glowing, rune-scribed circle in a 15-foot-radius Sphere centered on a point on the ground you touch. As part of creating the dueling ground, you designate two willing creatures within the Sphere as the targets. The spell ends early if a creature other than one of the targets enters the Sphere. If a target drops to 0 Hit Points while in the dueling ground, the target is Stable and teleports to the nearest unoccupied space outside the dueling ground. If a target is subjected to an effect that would kill it instantly without dealing damage while in the dueling ground, the target doesn\u2019t die and instead has 0 Hit Points and the Unconscious condition, is Stable, and teleports to the nearest unoccupied space outside the dueling ground. When only one target remains in the dueling ground, runes matching those on the ground around the Sphere briefly flash around the remaining target\u2019s head like a crown. **Using a Higher-Level Spell Slot.** You can target one additional willing creature for each spell slot level above 2."
            },
            {
                "name": "Enthrall",
                "school": "Enchantment",
                "time": "Action",
                "range": "60 feet",
                "comp": "V, S",
                "duration": "Concentration, up to 1 minute",
                "desc": "You weave a distracting string of words, causing creatures of your choice that you can see within range to make a Wisdom saving throw. Any creature you or your companions are fighting automatically succeeds on this save. On a failed save, a target has a \u221210 penalty to Wisdom (Perception) checks and Passive Perception until the spell ends."
            },
            {
                "name": "Hold Person",
                "school": "Enchantment",
                "time": "Action",
                "range": "60 feet",
                "comp": "V, S, M (a straight piece of iron)",
                "duration": "Concentration, up to 1 minute",
                "desc": "Choose a Humanoid that you can see within range. The target must succeed on a Wisdom saving throw or have the Paralyzed condition for the duration. At the end of each of its turns, the target repeats the save, ending the spell on itself on a success. **Using a Higher-Level Spell Slot.** You can target one additional Humanoid for each spell slot level above 2."
            },
            {
                "name": "Invisibility",
                "school": "Illusion",
                "time": "Action",
                "range": "Touch",
                "comp": "V, S, M (an eyelash in gum arabic)",
                "duration": "Concentration, up to 1 hour",
                "desc": "A creature you touch has the Invisible condition until the spell ends. The spell ends early immediately after the target makes an attack roll, deals damage, or casts a spell. **Using a Higher-Level Spell Slot.** You can target one additional creature for each spell slot level above 2."
            },
            {
                "name": "Mind Spike",
                "school": "Divination",
                "time": "Action",
                "range": "120 feet",
                "comp": "S",
                "duration": "Concentration, up to 1 hour",
                "desc": "You drive a spike of psionic energy into the mind of one creature you can see within range. The target makes a Wisdom saving throw, taking 3d8 Psychic damage on a failed save or half as much damage on a successful one. On a failed save, you also always know the target\u2019s location until the spell ends, but only while the two of you are on the same plane of existence. While you have this knowledge, the target can\u2019t become hidden from you, and if it has the Invisible condition, it gains no benefit from that condition against you. **Using a Higher-Level Spell Slot.** The damage increases by 1d8 for each spell slot level above 2."
            },
            {
                "name": "Mirror Image",
                "school": "Illusion",
                "time": "Action",
                "range": "Self",
                "comp": "V, S",
                "duration": "1 minute",
                "desc": "Three illusory duplicates of yourself appear in your space. Until the spell ends, the duplicates move with you and mimic your actions, shifting position so it\u2019s impossible to track which image is real. Each time a creature hits you with an attack roll during the spell\u2019s duration, roll a d6 for each of your remaining duplicates. If any of the d6s rolls a 3 or higher, one of the duplicates is hit instead of you, and the duplicate is destroyed. The duplicates otherwise ignore all other damage and effects. The spell ends when all three duplicates are destroyed. A creature is unaffected by this spell if it has the Blinded condition, Blindsight, or Truesight."
            },
            {
                "name": "Misty Step",
                "school": "Conjuration",
                "time": "Bonus Action",
                "range": "Self",
                "comp": "V",
                "duration": "Instantaneous",
                "desc": "Briefly surrounded by silvery mist, you teleport up to 30 feet to an unoccupied space you can see."
            },
            {
                "name": "Ray of Enfeeblement",
                "school": "Necromancy",
                "time": "Action",
                "range": "60 feet",
                "comp": "V, S",
                "duration": "Concentration, up to 1 minute",
                "desc": "A beam of enervating energy shoots from you toward a creature within range. The target must make a Constitution saving throw. On a successful save, the target has Disadvantage on the next attack roll it makes until the start of your next turn. On a failed save, the target has Disadvantage on Strength-based D20 Tests for the duration. During that time, it also subtracts 1d8 from all its damage rolls. The target repeats the save at the end of each of its turns, ending the spell on a success."
            },
            {
                "name": "Spider Climb",
                "school": "Transmutation",
                "time": "Action",
                "range": "Touch",
                "comp": "V, S, M (a drop of bitumen and a spider)",
                "duration": "Concentration, up to 1 hour",
                "desc": "Until the spell ends, one willing creature you touch gains the ability to move up, down, and across vertical surfaces and along ceilings, while leaving its hands free. The target also gains a Climb Speed equal to its Speed. **Using a Higher-Level Spell Slot.** You can target one additional creature for each spell slot level above 2."
            },
            {
                "name": "Suggestion",
                "school": "Enchantment",
                "time": "Action",
                "range": "30 feet",
                "comp": "V, M (a drop of honey)",
                "duration": "Concentration, up to 8 hours",
                "desc": "You suggest a course of activity\u2014described in no more than 25 words\u2014to one creature you can see within range that can hear and understand you. The suggestion must sound achievable and not involve anything that would obviously deal damage to the target or its allies. For example, you could say, \u201cFetch the key to the cult\u2019s treasure vault, and give the key to me.\u201d Or you could say, \u201cStop fighting, leave this library peacefully, and don\u2019t return.\u201d The target must succeed on a Wisdom saving throw or have the Charmed condition for the duration or until you or your allies deal damage to the target. The Charmed target pursues the suggestion to the best of its ability. The suggested activity can continue for the entire duration, but if the suggested activity can be completed in a shorter time, the spell ends for the target upon completing it."
            },
            {
                "name": "Uncertain Footing",
                "school": "Illusion",
                "time": "Action",
                "range": "120 feet",
                "comp": "V, S, M (a distorted lens)",
                "duration": "Concentration, up to 1 minute",
                "desc": "You create illusory obstacles such as rocks or spikes in an attempt to confuse up to three creatures you can see within range, affecting their ability to move. Each target makes an Intelligence saving throw. On a failed save, a target\u2019s Speed is halved, and it can\u2019t take the Dash action. A hampered target repeats the save at the end of each of its turns, ending the spell on itself on a success."
            }
        ],
        "Level 3": [
            {
                "name": "Astral Flood",
                "school": "Evocation",
                "time": "Action",
                "range": "Self",
                "comp": "V, S, M (a mixture of water and powdered silver)",
                "duration": "Instantaneous",
                "desc": "You channel energy from the Astral Sea to unleash a torrent of magic from yourself. Choose Cold or Radiant for the type of energy channeled. Each creature in a 30-foot Cone originating from you makes a Dexterity saving throw. On a failed save, the target takes 4d10 damage of the chosen type and suffers an additional effect determined by the damage type: **Cold Damage.** The target has Disadvantage on the next D20 Test it makes before the end of your next turn. **Radiant Damage.** The target has the Blinded condition until the end of your next turn. On a successful save, the target takes half as much damage only. **Using a Higher-Level Spell Slot:** The damage increases by 1d10 for each spell slot above 3."
            },
            {
                "name": "Counterspell",
                "school": "Abjuration",
                "time": "Reaction, which you take when you see a creature within 60 feet of yourself casting a spell with Verbal, Somatic, or Material components",
                "range": "60 feet",
                "comp": "S",
                "duration": "Instantaneous",
                "desc": "You attempt to interrupt a creature in the process of casting a spell. The creature makes a Constitution saving throw. On a failed save, the spell dissipates with no effect, and the action, Bonus Action, or Reaction used to cast it is wasted. If that spell was cast with a spell slot, the slot isn\u2019t expended."
            },
            {
                "name": "Dispel Magic",
                "school": "Abjuration",
                "time": "Action",
                "range": "120 feet",
                "comp": "V, S",
                "duration": "Instantaneous",
                "desc": "Choose one creature, object, or magical effect within range. Any ongoing spell of level 3 or lower on the target ends. For each ongoing spell of level 4 or higher on the target, make an ability check using your spellcasting ability (DC 10 plus that spell\u2019s level). On a successful check, the spell ends. **Using a Higher-Level Spell Slot.** You automatically end a spell on the target if the spell\u2019s level is equal to or less than the level of the spell slot you use."
            },
            {
                "name": "Fear",
                "school": "Illusion",
                "time": "Action",
                "range": "Self",
                "comp": "V, S, M (a white feather)",
                "duration": "Concentration, up to 1 minute",
                "desc": "Each creature in a 30-foot Cone must succeed on a Wisdom saving throw or drop whatever it is holding and have the Frightened condition for the duration. A Frightened creature takes the Dash action and moves away from you by the safest route on each of its turns unless there is nowhere to move. If the creature ends its turn in a space where it doesn\u2019t have line of sight to you, the creature makes a Wisdom saving throw. On a successful save, the spell ends on that creature."
            },
            {
                "name": "Fly",
                "school": "Transmutation",
                "time": "Action",
                "range": "Touch",
                "comp": "V, S, M (a feather)",
                "duration": "Concentration, up to 10 minutes",
                "desc": "You touch a willing creature. For the duration, the target gains a Fly Speed of 60 feet and can hover. When the spell ends, the target falls if it is still aloft unless it can stop the fall. **Using a Higher-Level Spell Slot.** You can target one additional creature for each spell slot level above 3."
            },
            {
                "name": "Gaseous Form",
                "school": "Transmutation",
                "time": "Action",
                "range": "Touch",
                "comp": "V, S, M (a bit of gauze)",
                "duration": "Concentration, up to 1 hour",
                "desc": "A willing creature you touch shape-shifts, along with everything it\u2019s wearing and carrying, into a misty cloud for the duration. The spell ends on the target if it drops to 0 Hit Points or if it takes a Magic action to end the spell on itself. While in this form, the target\u2019s only method of movement is a Fly Speed of 10 feet, and it can hover. The target can enter and occupy the space of another creature. The target has Resistance to Bludgeoning, Piercing, and Slashing damage; it has Immunity to the Prone condition; and it has Advantage on Strength, Dexterity, and Constitution saving throws. The target can pass through narrow openings, but it treats liquids as though they were solid surfaces. The target can\u2019t talk or manipulate objects, and any objects it was carrying or holding can\u2019t be dropped, used, or otherwise interacted with. Finally, the target can\u2019t attack or cast spells. **Using a Higher-Level Spell Slot.** You can target one additional creature for each spell slot level above 3."
            },
            {
                "name": "Hunger of Hadar",
                "school": "Conjuration",
                "time": "Action",
                "range": "150 feet",
                "comp": "V, S, M (a pickled tentacle)",
                "duration": "Concentration, up to 1 minute",
                "desc": "You open a gateway to the Far Realm, a region infested with unspeakable horrors. A 20-foot-radius Sphere of Darkness appears, centered on a point with range and lasting for the duration. The Sphere is Difficult Terrain, and it is filled with strange whispers and slurping noises, which can be heard up to 30 feet away. No light, magical or otherwise, can illuminate the area, and creatures fully within it have the Blinded condition. Any creature that starts its turn in the area takes 2d6 Cold damage. Any creature that ends its turn there must succeed on a Dexterity saving throw or take 2d6 Acid damage from otherworldly tentacles. **Using a Higher-Level Spell Slot.** The Cold or Acid damage (your choice) increases by 1d6 for each spell slot level above 3."
            },
            {
                "name": "Hypnotic Pattern",
                "school": "Illusion",
                "time": "Action",
                "range": "120 feet",
                "comp": "S, M (a pinch of confetti)",
                "duration": "Concentration, up to 1 minute",
                "desc": "You create a twisting pattern of colors in a 30-foot Cube within range. The pattern appears for a moment and vanishes. Each creature in the area who can see the pattern must succeed on a Wisdom saving throw or have the Charmed condition for the duration. While Charmed, the creature has the Incapacitated condition and a Speed of 0. The spell ends for an affected creature if it takes any damage or if someone else uses an action to shake the creature out of its stupor."
            },
            {
                "name": "Inflict Doubt",
                "school": "Enchantment",
                "time": "Action",
                "range": "120 feet",
                "comp": "V, S",
                "duration": "Concentration, up to 1 minute",
                "desc": "You inflict self-doubt on a creature you can see within range. The target must succeed on a Wisdom saving throw or have Disadvantage on D20 Tests for the duration. At the end of each of its turns, the target repeats the save, ending the spell on itself on a success."
            },
            {
                "name": "Magic Circle",
                "school": "Abjuration",
                "time": "1 minute",
                "range": "10 feet",
                "comp": "V, S, M (salt and powdered silver worth 100+ GP, which the spell consumes)",
                "duration": "1 hour",
                "desc": "You create a 10-foot-radius, 20-foot-tall Cylinder of magical energy centered on a point on the ground that you can see within range. Glowing runes appear wherever the Cylinder intersects with the floor or other surface. Choose one or more of the following types of creatures: Celestials, Elementals, Fey, Fiends, or Undead. The circle affects a creature of the chosen type in the following ways: Each time you cast this spell, you can cause its magic to operate in the reverse direction, preventing a creature of the specified type from leaving the Cylinder and protecting targets outside it. **Using a Higher-Level Spell Slot.** The duration increases by 1 hour for each spell slot level above 3."
            },
            {
                "name": "Major Image",
                "school": "Illusion",
                "time": "Action",
                "range": "120 feet",
                "comp": "V, S, M (a bit of fleece)",
                "duration": "Concentration, up to 10 minutes",
                "desc": "You create the image of an object, a creature, or some other visible phenomenon that is no larger than a 20-foot Cube. The image appears at a spot that you can see within range and lasts for the duration. It seems real, including sounds, smells, and temperature appropriate to the thing depicted, but it can\u2019t deal damage or cause conditions. If you are within range of the illusion, you can take a Magic action to cause the image to move to any other spot within range. As the image changes location, you can alter its appearance so that its movements appear natural for the image. For example, if you create an image of a creature and move it, you can alter the image so that it appears to be walking. Similarly, you can cause the illusion to make different sounds at different times, even making it carry on a conversation, for example. Physical interaction with the image reveals it to be an illusion, for things can pass through it. A creature that takes a Study action to examine the image can determine that it is an illusion with a successful Intelligence (Investigation) check against your spell save DC. If a creature discerns the illusion for what it is, the creature can see through the image, and its other sensory qualities become faint to the creature. **Using a Higher-Level Spell Slot.** The spell lasts until dispelled, without requiring Concentration, if cast with a level 4+ spell slot."
            },
            {
                "name": "Remove Curse",
                "school": "Abjuration",
                "time": "Action",
                "range": "Touch",
                "comp": "V, S",
                "duration": "Instantaneous",
                "desc": "At your touch, all curses affecting one creature or object end. If the object is a cursed magic item, its curse remains, but the spell breaks its owner\u2019s Attunement to the object so it can be removed or discarded."
            },
            {
                "name": "Summon Fey",
                "school": "Conjuration",
                "time": "Action",
                "range": "90 feet",
                "comp": "V, S, M (a gilded flower worth 300+ GP)",
                "duration": "Concentration, up to 1 hour",
                "desc": "You call forth a Fey spirit. It manifests in an unoccupied space that you can see within range and uses the **Fey Spirit** stat block. When you cast the spell, choose a mood: Fuming, Mirthful, or Tricksy. The creature resembles a Fey creature of your choice marked by the chosen mood, which determines certain details in its stat block. The creature disappears when it drops to 0 Hit Points or when the spell ends. The creature is an ally to you and your allies. In combat, the creature shares your Initiative count, but it takes its turn immediately after yours. It obeys your verbal commands (no action required by you). If you don\u2019t issue any, it takes the Dodge action and uses its movement to avoid danger. **Using a Higher-Level Spell Slot.** Use the spell slot\u2019s level for the spell\u2019s level in the stat block."
            },
            {
                "name": "Summon Undead",
                "school": "Necromancy",
                "time": "Action",
                "range": "90 feet",
                "comp": "V, S, M (a gilded skull worth 300+ GP)",
                "duration": "Concentration, up to 1 hour",
                "desc": "You call forth an Undead spirit. It manifests in an unoccupied space that you can see within range and uses the **Undead Spirit** stat block. When you cast the spell, choose the creature\u2019s form: Ghostly, Putrid, or Skeletal. The spirit resembles an Undead creature with the chosen form, which determines certain details in its stat block. The creature disappears when it drops to 0 Hit Points or when the spell ends. The creature is an ally to you and your allies. In combat, the creature shares your Initiative count, but it takes its turn immediately after yours. It obeys your verbal commands (no action required by you). If you don\u2019t issue any, it takes the Dodge action and uses its movement to avoid danger. **Using a Higher-Level Spell Slot.** Use the spell slot\u2019s level for the spell\u2019s level in the stat block."
            },
            {
                "name": "Tongues",
                "school": "Divination",
                "time": "Action",
                "range": "Touch",
                "comp": "V, M (a miniature ziggurat)",
                "duration": "1 hour",
                "desc": "This spell grants the creature you touch the ability to understand any spoken or signed language that it hears or sees. Moreover, when the target communicates by speaking or signing, any creature that knows at least one language can understand it if that creature can hear the speech or see the signing."
            },
            {
                "name": "Vampiric Touch",
                "school": "Necromancy",
                "time": "Action",
                "range": "Self",
                "comp": "V, S",
                "duration": "Concentration, up to 1 minute",
                "desc": "The touch of your shadow-wreathed hand can siphon life force from others to heal your wounds. Make a melee spell attack against one creature within reach. On a hit, the target takes 3d6 Necrotic damage, and you regain Hit Points equal to half the amount of Necrotic damage dealt. Until the spell ends, you can make the attack again on each of your turns as a Magic action, targeting the same creature or a different one. **Using a Higher-Level Spell Slot.** The damage increases by 1d6 for each spell slot level above 3."
            }
        ],
        "Level 4": [
            {
                "name": "Backlash",
                "school": "Abjuration",
                "time": "Reaction, which you take in response to taking damage",
                "range": "60 feet",
                "comp": "V",
                "duration": "Instantaneous",
                "desc": "You ward yourself against destructive energy, reducing the damage taken by 4d6 plus your spellcasting ability modifier. If the triggering damage was from a creature within range, you can force the creature to make a Constitution saving throw. The creature takes 4d6 Force damage on a failed save or half as much damage on a successful one. **Using a Higher-Level Spell Slot.** The damage reduction and Force damage from this spell both increase by 1d6 for every spell slot level above 4."
            },
            {
                "name": "Banishment",
                "school": "Abjuration",
                "time": "Action",
                "range": "30 feet",
                "comp": "V, S, M (a pentacle)",
                "duration": "Concentration, up to 1 minute",
                "desc": "One creature that you can see within range must succeed on a Charisma saving throw or be transported to a harmless demiplane for the duration. While there, the target has the Incapacitated condition. When the spell ends, the target reappears in the space it left or in the nearest unoccupied space if that space is occupied. If the target is an Aberration, a Celestial, an Elemental, a Fey, or a Fiend, the target doesn't return if the spell lasts for 1 minute. The target is instead transported to a random location on a plane (DM\u2019s choice) associated with its creature type. **Using a Higher-Level Spell Slot.** You can target one additional creature for each spell slot level above 4."
            },
            {
                "name": "Blight",
                "school": "Necromancy",
                "time": "Action",
                "range": "30 feet",
                "comp": "V, S",
                "duration": "Instantaneous",
                "desc": "A creature that you can see within range makes a Constitution saving throw, taking 8d8 Necrotic damage on a failed save or half as much damage on a successful one. A Plant creature automatically fails the save. Alternatively, target a nonmagical plant that isn\u2019t a creature, such as a tree or shrub. It doesn\u2019t make a save; it simply withers and dies. **Using a Higher-Level Spell Slot.** The damage increases by 1d8 for each spell slot level above 4."
            },
            {
                "name": "Charm Monster",
                "school": "Enchantment",
                "time": "Action",
                "range": "30 feet",
                "comp": "V, S",
                "duration": "1 hour",
                "desc": "One creature you can see within range makes a Wisdom saving throw. It does so with Advantage if you or your allies are fighting it. On a failed save, the target has the Charmed condition until the spell ends or until you or your allies damage it. The Charmed creature is Friendly to you. When the spell ends, the target knows it was Charmed by you. **Using a Higher-Level Spell Slot.** You can target one additional creature for each spell slot level above 4."
            },
            {
                "name": "Dimension Door",
                "school": "Conjuration",
                "time": "Action",
                "range": "500 feet",
                "comp": "V",
                "duration": "Instantaneous",
                "desc": "You teleport to a location within range. You arrive at exactly the spot desired. It can be a place you can see, one you can visualize, or one you can describe by stating distance and direction, such as \u201c200 feet straight downward\u201d or \u201c300 feet upward to the northwest at a 45-degree angle.\u201d You can also teleport one willing creature. The creature must be within 5 feet of you when you teleport, and it teleports to a space within 5 feet of your destination space. If you, the other creature, or both would arrive in a space occupied by a creature or completely filled by one or more objects, you and any creature traveling with you each take 4d6 Force damage, and the teleportation fails."
            },
            {
                "name": "Distorted Distance",
                "school": "Illusion",
                "time": "Action",
                "range": "120 feet",
                "comp": "V, S",
                "duration": "Concentration, up to 10 minutes",
                "desc": "You create an illusory spatial dilation that fills a 60-foot-radius Sphere centered on a point within range. For each creature you can see in the Sphere, you can choose one of the following effects for it: **Dizzying Elongation.** The creature makes an Intelligence saving throw. On a failed save, the creature takes 2d10 Psychic damage, and the Sphere is Difficult Terrain for it until the end of its turn. **Shortened Space.** The creature\u2019s Speed increases by 20 feet until the end of its next turn. Until the spell ends, whenever a creature enters the Sphere or ends its turn there, you can choose for it to receive one of these effects. A creature can be affected by this spell only once per turn."
            },
            {
                "name": "Doomtide",
                "school": "Conjuration",
                "time": "Action",
                "range": "120 feet",
                "comp": "V, S, M (soot and a dried eel)",
                "duration": "Concentration, up to 1 minute",
                "desc": "You create a 20-foot-radius Sphere of inky fog within range. The fog is magical Darkness and lasts for the duration or until a strong wind (such as the one created by the Gust of Wind spell) disperses it, ending the spell. Each creature in the Sphere when it appears makes a Wisdom saving throw. On a failed save, a creature takes 5d6 Psychic damage and subtracts 1d6 from its saving throws until the end of its next turn. On a successful save, a creature takes half as much damage only. A creature also makes this save when the Sphere moves into its space, when it enters the Sphere, or when it ends its turn inside the Sphere. A creature makes this save only once per turn. The Sphere moves 10 feet away from you at the start of each of your turns. **Casting as a Circle Spell.** Casting this as a Circle spell requires a minimum of five secondary casters. In addition to the spell\u2019s usual components, you must provide a special component (a string of three black pearls from Pandemonium), which the spell consumes. The spell\u2019s range increases to 1 mile, and its duration increases to until dispelled (no Concentration required). The spell ends early if any caster who participated in this casting contributes to another casting of Doomtide as a Circle spell. When the spell is cast, each secondary caster must expend a level 3+ spell slot; otherwise, the spell fails."
            },
            {
                "name": "Festering Blast",
                "school": "Universal",
                "time": "Action",
                "range": "Self",
                "comp": "V, S",
                "duration": "1 minute",
                "desc": "Level 4 Necromancy (Druid, Sorcerer, Warlock, Wizard) A 60-foot-long, 10-foot-wide Line of miasma blasts from you in a direction you choose. Each creature in the Line must make a Constitution saving throw. On a failed save, a target takes 4d10 Necrotic damage and has the Poisoned condition for the duration. A creature Poisoned by this spell takes 2d10 Poison damage at the start of each of its turns. At the end of each of its turns, a Poisoned target repeats the save, ending the spell on itself on a success. **Using a Higher-Level Spell Slot.** The initial damage increases by 1d10 for each spell slot level above 4."
            },
            {
                "name": "Hallucinatory Terrain",
                "school": "Illusion",
                "time": "10 minutes",
                "range": "300 feet",
                "comp": "V, S, M (a mushroom)",
                "duration": "24 hours",
                "desc": "You make natural terrain in a 150-foot Cube in range look, sound, and smell like another sort of natural terrain. Thus, open fields or a road can be made to resemble a swamp, hill, crevasse, or some other difficult or impassable terrain. A pond can be made to seem like a grassy meadow, a precipice like a gentle slope, or a rock-strewn gully like a wide and smooth road. Manufactured structures, equipment, and creatures within the area aren\u2019t changed. The tactile characteristics of the terrain are unchanged, so creatures entering the area are likely to notice the illusion. If the difference isn\u2019t obvious by touch, a creature examining the illusion can take the Study action to make an Intelligence (Investigation) check against your spell save DC to disbelieve it. If a creature discerns that the terrain is illusory, the creature sees a vague image superimposed on the real terrain."
            },
            {
                "name": "Summon Aberration",
                "school": "Conjuration",
                "time": "Action",
                "range": "90 feet",
                "comp": "V, S, M (a pickled tentacle and an eyeball in a platinum-inlaid vial worth 400+ GP)",
                "duration": "Concentration, up to 1 hour",
                "desc": "You call forth an aberrant spirit. It manifests in an unoccupied space that you can see within range and uses the **Aberrant Spirit** stat block. When you cast the spell, choose Beholderkin, Mind Flayer, or Slaad. The creature resembles an Aberration of that kind, which determines certain details in its stat block. The creature disappears when it drops to 0 Hit Points or when the spell ends. The creature is an ally to you and your allies. In combat, it shares your Initiative count, but it takes its turn immediately after yours. It obeys your verbal commands (no action required by you). If you don\u2019t issue any, it takes the Dodge action and uses its movement to avoid danger. **Using a Higher-Level Spell Slot.** Use the spell slot\u2019s level for the spell\u2019s level in the stat block."
            },
            {
                "name": "Zone of Amicability",
                "school": "Enchantment",
                "time": "Action",
                "range": "Self",
                "comp": "V, S",
                "duration": "10 minutes",
                "desc": "A magical zone of amicability radiates from you in a 60-foot Emanation for the duration. When you make an ability check to influence a creature in that area, you can treat a d20 roll of 9 or lower as a 10."
            }
        ],
        "Level 5": [
            {
                "name": "Contact Other Plane",
                "school": "Divination",
                "time": "1 minute or Ritual",
                "range": "Self",
                "comp": "V",
                "duration": "1 minute",
                "desc": "You mentally contact a demigod, the spirit of a long-dead sage, or some other knowledgeable entity from another plane. Contacting this otherworldly intelligence can break your mind. When you cast this spell, make a DC 15 Intelligence saving throw. On a successful save, you can ask the entity up to five questions. You must ask your questions before the spell ends. The DM answers each question with one word, such as \u201cyes,\u201d \u201cno,\u201d \u201cmaybe,\u201d \u201cnever,\u201d \u201cirrelevant,\u201d or \u201cunclear\u201d (if the entity doesn\u2019t know the answer to the question). If a one-word answer would be misleading, the DM might instead offer a short phrase as an answer. On a failed save, you take 6d6 Psychic damage and have the Incapacitated condition until you finish a Long Rest. A Greater Restoration spell cast on you ends this effect."
            },
            {
                "name": "Dream",
                "school": "Illusion",
                "time": "1 minute",
                "range": "Special",
                "comp": "V, S, M (a handful of sand)",
                "duration": "8 hours",
                "desc": "You target a creature you know on the same plane of existence. You or a willing creature you touch enters a trance state to act as a dream messenger. While in the trance, the messenger is Incapacitated and has a Speed of 0. If the target is asleep, the messenger appears in the target\u2019s dreams and can converse with the target as long as it remains asleep, through the spell\u2019s duration. The messenger can also shape the dream\u2019s environment, creating landscapes, objects, and other images. The messenger can emerge from the trance at any time, ending the spell. The target recalls the dream perfectly upon waking. If the target is awake when you cast the spell, the messenger knows it and can either end the trance (and the spell) or wait for the target to sleep, at which point the messenger enters its dreams. You can make the messenger terrifying to the target. If you do so, the messenger can deliver a message of no more than ten words, and then the target makes a Wisdom saving throw. On a failed save, the target gains no benefit from its rest, and it takes 3d6 Psychic damage when it wakes up."
            },
            {
                "name": "Enervation",
                "school": "Necromancy",
                "time": "Action",
                "range": "60 feet",
                "comp": "V, S",
                "duration": "Concentration, up to 1 minute",
                "desc": "A tendril of inky darkness reaches out from you to drain life from a creature you can see within range. The target makes a Dexterity saving throw. On a failed save, the target takes 6d8 Necrotic damage. On each of your subsequent turns, you can take a Bonus Action to deal 2d8 Necrotic damage to the target automatically. The spell ends if the target is ever outside the spell\u2019s range or it has Total Cover from you. On a successful save, the target takes half the initial damage only, and the spell ends. Whenever this spell deals damage to a target, you regain Hit Points equal to half the amount of Necrotic damage dealt. **Using a Higher-Level Spell Slot.** The initial damage increases by 1d8 for each spell slot level above 5."
            },
            {
                "name": "Grave Ground",
                "school": "Necromancy",
                "time": "Action",
                "range": "120 feet",
                "comp": "V, S, M (a handful of grave dirt)",
                "duration": "Concentration, up to 1 minute",
                "desc": "Skeletal hands burst from an area on the ground within range. The area consists of up to four 10-foot squares, which you arrange as you like. Each square must be contiguous with at least one other square. That area is Difficult Terrain for your enemies. Any enemy in that area when the skeletal hands appear makes a Strength saving throw. On a failed save, a creature takes 6d6 Necrotic damage, and until the end of its next turn, the creature subtracts 1d6 from all its damage rolls. An enemy also makes this save if it enters the area or ends its turn there. A creature makes this save only once per turn. **Using a Higher-Level Spell Slot.** The damage increases by 1d6 for each spell slot level above 5."
            },
            {
                "name": "Hold Monster",
                "school": "Enchantment",
                "time": "Action",
                "range": "90 feet",
                "comp": "V, S, M (a straight piece of iron)",
                "duration": "Concentration, up to 1 minute",
                "desc": "Choose a creature that you can see within range. The target must succeed on a Wisdom saving throw or have the Paralyzed condition for the duration. At the end of each of its turns, the target repeats the save, ending the spell on itself on a success. **Using a Higher-Level Spell Slot.** You can target one additional creature for each spell slot level above 5."
            },
            {
                "name": "Jallarzi's Storm of Radiance",
                "school": "Evocation",
                "time": "Action",
                "range": "120 feet",
                "comp": "V, S, M (a pinch of phosphorus)",
                "duration": "Concentration, up to 1 minute",
                "desc": "You unleash a storm of flashing light and raging thunder in a 10-foot-radius, 40-foot-high Cylinder centered on a point you can see within range. While in this area, creatures have the Blinded and Deafened conditions, and they can\u2019t cast spells with a Verbal component. When the storm appears, each creature in it makes a Constitution saving throw, taking 2d10 Radiant damage and 2d10 Thunder damage on a failed save or half as much damage on a successful one. A creature also makes this save when it enters the spell\u2019s area for the first time on a turn or ends its turn there. A creature makes this save only once per turn. **Using a Higher-Level Spell Slot.** The Radiant and Thunder damage increase by 1d10 for each spell slot level above 5."
            },
            {
                "name": "Mislead",
                "school": "Illusion",
                "time": "Action",
                "range": "Self",
                "comp": "S",
                "duration": "Concentration, up to 1 hour",
                "desc": "You gain the Invisible condition at the same time that an illusory double of you appears where you are standing. The double lasts for the duration, but the invisibility ends immediately after you make an attack roll, deal damage, or cast a spell. As a Magic action, you can move the illusory double up to twice your Speed and make it gesture, speak, and behave in whatever way you choose. It is intangible and invulnerable. You can see through its eyes and hear through its ears as if you were located where it is."
            },
            {
                "name": "Negative Energy Flood",
                "school": "Necromancy",
                "time": "Action",
                "range": "60 feet",
                "comp": "V, M (a broken bone and a square of black silk)",
                "duration": "Instantaneous",
                "desc": "You send ribbons of negative energy at one creature you can see within range. If the target isn\u2019t Undead, it makes a Constitution saving throw, taking 3d10 + 25 Necrotic damage on a failed save or half as much damage on a successful one. A Humanoid killed by this spell rises at the start of your next turn as a Zombie that follows your verbal orders for 24 hours, after which it acts according to its nature. If the target is Undead, it gains 3d10 Temporary Hit Points. **Using a Higher-Level Spell Slot.** The damage increases by 1d10 for each spell slot level above 5."
            },
            {
                "name": "Planar Binding",
                "school": "Abjuration",
                "time": "1 hour",
                "range": "60 feet",
                "comp": "V, S, M (a jewel worth 1,000+ GP, which the spell consumes)",
                "duration": "24 hours",
                "desc": "You attempt to bind a Celestial, an Elemental, a Fey, or a Fiend to your service. The creature must be within range for the entire casting of the spell. (Typically, the creature is first summoned into the center of the inverted version of the Magic Circle spell to trap it while this spell is cast.) At the completion of the casting, the target must succeed on a Charisma saving throw or be bound to serve you for the duration. If the creature was summoned or created by another spell, that spell\u2019s duration is extended to match the duration of this spell. A bound creature must follow your commands to the best of its ability. You might command the creature to accompany you on an adventure, to guard a location, or to deliver a message. If the creature is Hostile, it strives to twist your commands to achieve its own objectives. If the creature carries out your commands completely before the spell ends, it travels to you to report this fact if you are on the same plane of existence. If you are on a different plane, it returns to the place where you bound it and remains there until the spell ends. **Using a Higher-Level Spell Slot.** The duration increases with a spell slot of level 6 (10 days), 7 (30 days), 8 (180 days), and 9 (366 days)."
            },
            {
                "name": "Scrying",
                "school": "Divination",
                "time": "10 minutes",
                "range": "Self",
                "comp": "V, S, M (a focus worth 1,000+ GP, such as a crystal ball, mirror, or water-filled font)",
                "duration": "Concentration, up to 10 minutes",
                "desc": "You can see and hear a creature you choose that is on the same plane of existence as you. The target makes a Wisdom saving throw, which is modified (see the tables below) by how well you know the target and the sort of physical connection you have to it. The target doesn\u2019t know what it is making the save against, only that it feels uneasy. On a successful save, the target isn\u2019t affected, and you can\u2019t use this spell on it again for 24 hours. On a failed save, the spell creates an Invisible, intangible sensor within 10 feet of the target. You can see and hear through the sensor as if you were there. The sensor moves with the target, remaining within 10 feet of it for the duration. If something can see the sensor, it appears as a luminous orb about the size of your fist. Instead of targeting a creature, you can target a location you have seen. When you do so, the sensor appears at that location and doesn\u2019t move."
            },
            {
                "name": "Spirit Lantern",
                "school": "Necromancy",
                "time": "Action",
                "range": "Self",
                "comp": "V, S, M (a black lantern)",
                "duration": "10 minutes",
                "desc": "You conjure a floating, ghostly black lantern that hovers above you and sheds Dim Light in a 60-foot radius. When an enemy dies within this Dim Light, a fragment of the creature\u2019s soul flies into the lantern. The lantern can hold a number of soul fragments equal to your spellcasting ability modifier, and those fragments dissipate when the spell ends. As a Bonus Action, you can expend a soul fragment to create one of the following effects. **Drain Life.** The soul fragment darts at a creature of your choice that you can see within 60 feet of yourself. The target makes a Constitution saving throw, taking Necrotic damage equal to 4d8 plus your spellcasting ability modifier on a failed save or half as much damage on a successful one. **Repair Undead.** The soul fragment flies into an Undead creature of your choice that you can see within 60 feet of yourself. That creature regains Hit Points equal to 4d8 plus your spellcasting ability modifier. **Ward Ally.** The soul fragment darts around a creature of your choice that you can see within 60 feet of yourself. Other creatures have Disadvantage on attack rolls against the chosen creature until the start of your next turn."
            },
            {
                "name": "Synaptic Static",
                "school": "Enchantment",
                "time": "Action",
                "range": "120 feet",
                "comp": "V, S",
                "duration": "Instantaneous",
                "desc": "You cause psychic energy to erupt at a point within range. Each creature in a 20-foot-radius Sphere centered on that point makes an Intelligence saving throw, taking 8d6 Psychic damage on a failed save or half as much damage on a successful one. On a failed save, a target also has muddled thoughts for 1 minute. During that time, it subtracts 1d6 from all its attack rolls and ability checks, as well as any Constitution saving throws to maintain Concentration. The target makes an Intelligence saving throw at the end of each of its turns, ending the effect on itself on a success."
            },
            {
                "name": "Teleportation Circle",
                "school": "Conjuration",
                "time": "1 minute",
                "range": "10 feet",
                "comp": "V, M (rare inks worth 50+ GP, which the spell consumes)",
                "duration": "1 round",
                "desc": "As you cast the spell, you draw a 5-foot-radius circle on the ground inscribed with sigils that link your location to a permanent teleportation circle of your choice whose sigil sequence you know and that is on the same plane of existence as you. A shimmering portal opens within the circle you drew and remains open until the end of your next turn. Any creature that enters the portal instantly appears within 5 feet of the destination circle or in the nearest unoccupied space if that space is occupied. Many major temples, guildhalls, and other important places have permanent teleportation circles. Each circle includes a unique sigil sequence\u2014a string of runes arranged in a particular pattern. When you first gain the ability to cast this spell, you learn the sigil sequences for two destinations on the Material Plane, determined by the DM. You might learn additional sigil sequences during your adventures. You can commit a new sigil sequence to memory after studying it for 1 minute. You can create a permanent teleportation circle by casting this spell in the same location every day for 365 days."
            },
            {
                "name": "Waves of Exhaustion",
                "school": "Necromancy",
                "time": "Bonus Action",
                "range": "Self",
                "comp": "V, S, M (a piece of dried meat)",
                "duration": "Concentration, up to 1 minute",
                "desc": "You evoke a nimbus of flickering gray light around your body. For the duration, you can take a Magic action to emit a wave of gray light in a 60-foot Cone. Creatures in that area must succeed on a Constitution saving throw or gain 1 Exhaustion level. This spell can\u2019t increase a creature\u2019s Exhaustion level above 4. Exhaustion levels gained from this spell are removed when the spell ends."
            }
        ],
        "Level 6": [
            {
                "name": "Arcane Gate",
                "school": "Conjuration",
                "time": "Action",
                "range": "500 feet",
                "comp": "V, S",
                "duration": "Concentration, up to 10 minutes",
                "desc": "You create linked teleportation portals. Choose two Large, unoccupied spaces on the ground that you can see, one space within range and the other one within 10 feet of you. A circular portal opens in each of those spaces and remains for the duration. The portals are two-dimensional glowing rings filled with mist that blocks sight. They hover inches from the ground and are perpendicular to it. A portal is open on only one side (you choose which). Anything entering the open side of a portal exits from the open side of the other portal as if the two were adjacent to each other. As a Bonus Action, you can change the facing of the open sides."
            },
            {
                "name": "Circle Of Death",
                "school": "Necromancy",
                "time": "Action",
                "range": "150 feet",
                "comp": "V, S, M (the powder of a crushed black pearl worth 500+ GP)",
                "duration": "Instantaneous",
                "desc": "Negative energy ripples out in a 60-foot-radius Sphere from a point you choose within range. Each creature in that area makes a Constitution saving throw, taking 8d8 Necrotic damage on a failed save or half as much damage on a successful one. **Using a Higher-Level Spell Slot.** The damage increases by 2d8 for each spell slot level above 6."
            },
            {
                "name": "Create Undead",
                "school": "Necromancy",
                "time": "1 minute",
                "range": "10 feet",
                "comp": "V, S, M (one 150+ GP black onyx stone for each corpse)",
                "duration": "Instantaneous",
                "desc": "You can cast this spell only at night. Choose up to three corpses of Medium or Small Humanoids within range. Each one becomes a Ghoul under your control (see the Monster Manual for its stat block). As a Bonus Action on each of your turns, you can mentally command any creature you animated with this spell if the creature is within 120 feet of you (if you control multiple creatures, you can command any of them at the same time, issuing the same command to them). You decide what action the creature will take and where it will move on its next turn, or you can issue a general command, such as to guard a particular place. If you issue no commands, the creature takes the Dodge action and moves only to avoid harm. Once given an order, the creature continues to follow the order until its task is complete. The creature is under your control for 24 hours, after which it stops obeying any command you\u2019ve given it. To maintain control of the creature for another 24 hours, you must cast this spell on the creature before the current 24-hour period ends. This use of the spell reasserts your control over up to three creatures you have animated with this spell rather than animating new ones. **Using a Higher-Level Spell Slot.** If you use a level 7 spell slot, you can animate or reassert control over four Ghouls. If you use a level 8 spell slot, you can animate or reassert control over five Ghouls or two Ghasts or Wights. If you use a level 9 spell slot, you can animate or reassert control over six Ghouls, three Ghasts or Wights, or two Mummies. See the Monster Manual for these stat blocks."
            },
            {
                "name": "Eyebite",
                "school": "Necromancy",
                "time": "Action",
                "range": "Self",
                "comp": "V, S",
                "duration": "Concentration, up to 1 minute",
                "desc": "For the duration, your eyes become an inky void. One creature of your choice within 60 feet of you that you can see must succeed on a Wisdom saving throw or be affected by one of the following effects of your choice for the duration. On each of your turns until the spell ends, you can take a Magic action to target another creature but can\u2019t target a creature again if it has succeeded on a save against this casting of the spell. **Asleep.** The target has the Unconscious condition. It wakes up if it takes any damage or if another creature takes an action to shake it awake. **Panicked.** The target has the Frightened condition. On each of its turns, the Frightened target must take the Dash action and move away from you by the safest and shortest route available. If the target moves to a space at least 60 feet away from you where it can\u2019t see you, this effect ends. **Sickened.** The target has the Poisoned condition."
            },
            {
                "name": "Summon Fiend",
                "school": "Conjuration",
                "time": "Action",
                "range": "90 feet",
                "comp": "V, S, M (a bloody vial worth 600+ GP)",
                "duration": "Concentration, up to 1 hour",
                "desc": "You call forth a fiendish spirit. It manifests in an unoccupied space that you can see within range and uses the **Fiendish Spirit** stat block. When you cast the spell, choose Demon, Devil, or Yugoloth. The creature resembles a Fiend of the chosen type, which determines certain details in its stat block. The creature disappears when it drops to 0 Hit Points or when the spell ends. The creature is an ally to you and your allies. In combat, the creature shares your Initiative count, but it takes its turn immediately after yours. It obeys your verbal commands (no action required by you). If you don\u2019t issue any, it takes the Dodge action and uses its movement to avoid danger. **Using a Higher-Level Spell Slot.** Use the spell slot\u2019s level for the spell\u2019s level in the stat block."
            },
            {
                "name": "Tasha's Bubbling Cauldron",
                "school": "Conjuration",
                "time": "Action",
                "range": "5 feet",
                "comp": "V, S, M (a gilded ladle worth 500+ GP)",
                "duration": "10 minutes",
                "desc": "You conjure a claw-footed cauldron filled with bubbling liquid. The cauldron appears in an unoccupied space on the ground within 5 feet of you and lasts for the duration. The cauldron can't be moved and disappears when the spell ends, along with the bubbling liquid inside it. The liquid in the cauldron duplicates the properties of a Common or an Uncommon potion of your choice (such as a Potion of Healing). As a Bonus Action, you or an ally can reach into the cauldron and withdraw one potion of that kind. The potion is contained in a vial that disappears when the potion is consumed. The cauldron can produce a number of these potions equal to your spellcasting ability modifier (minimum 1). When the last of these potions is withdrawn from the cauldron, the cauldron disappears, and the spell ends. Potions obtained from the cauldron that aren't consumed disappear when you cast this spell again."
            },
            {
                "name": "True Seeing",
                "school": "Divination",
                "time": "Action",
                "range": "Touch",
                "comp": "V, S, M (mushroom powder worth 25+ GP, which the spell consumes)",
                "duration": "1 hour",
                "desc": "For the duration, the willing creature you touch has Truesight with a range of 120 feet."
            }
        ],
        "Level 7": [
            {
                "name": "Aura of Evasion",
                "school": "Abjuration",
                "time": "Action",
                "range": "Self",
                "comp": "V, S",
                "duration": "Concentration, up to 1 minute",
                "desc": "An aura of alacrity radiates from you in a 30-foot Emanation for the duration. While in the aura, you and your allies have Advantage on Dexterity saving throws. When an affected creature is subjected to an effect that allows it to make a Dexterity saving throw to take only half damage, it takes no damage if it succeeds on the save and only half damage if it fails. A creature with the Incapacitated condition doesn\u2019t gain any benefit from being in the aura."
            },
            {
                "name": "Etherealness",
                "school": "Conjuration",
                "time": "Action",
                "range": "Self",
                "comp": "V, S",
                "duration": "Up to 8 hours",
                "desc": "You step into the border regions of the Ethereal Plane, where it overlaps with your current plane. You remain in the Border Ethereal for the duration. During this time, you can move in any direction. If you move up or down, every foot of movement costs an extra foot. You can perceive the plane you left, which looks gray, and you can\u2019t see anything there more than 60 feet away. While on the Ethereal Plane, you can affect and be affected only by creatures, objects, and effects on that plane. Creatures that aren\u2019t on the Ethereal Plane can\u2019t perceive or interact with you unless a feature gives them the ability to do so. When the spell ends, you return to the plane you left in the spot that corresponds to your space in the Border Ethereal. If you appear in an occupied space, you are shunted to the nearest unoccupied space and take Force damage equal to twice the number of feet you are moved. This spell ends instantly if you cast it while you are on the Ethereal Plane or a plane that doesn\u2019t border it, such as one of the Outer Planes. **Using a Higher-Level Spell Slot.** You can target up to three willing creatures (including yourself) for each spell slot level above 7. The creatures must be within 10 feet of you when you cast the spell."
            },
            {
                "name": "Finger of Death",
                "school": "Necromancy",
                "time": "Action",
                "range": "60 feet",
                "comp": "V, S",
                "duration": "Instantaneous",
                "desc": "You unleash negative energy toward a creature you can see within range. The target makes a Constitution saving throw, taking 7d8 + 30 Necrotic damage on a failed save or half as much damage on a successful one. A Humanoid killed by this spell rises at the start of your next turn as a Zombie (see appendix B) that follows your verbal orders."
            },
            {
                "name": "Forcecage",
                "school": "Evocation",
                "time": "Action",
                "range": "100 feet",
                "comp": "V, S, M (ruby dust worth 1,500+ GP, which the spell consumes)",
                "duration": "Concentration, up to 1 hour",
                "desc": "An immobile, Invisible, Cube-shaped prison composed of magical force springs into existence around an area you choose within range. The prison can be a cage or a solid box, as you choose. A prison in the shape of a cage can be up to 20 feet on a side and is made from 1/2-inch diameter bars spaced 1/2 inch apart. A prison in the shape of a box can be up to 10 feet on a side, creating a solid barrier that prevents any matter from passing through it and blocking any spells cast into or out from the area. When you cast the spell, any creature that is completely inside the cage\u2019s area is trapped. Creatures only partially within the area, or those too large to fit inside it, are pushed away from the center of the area until they are completely outside it. A creature inside the cage can\u2019t leave it by nonmagical means. If the creature tries to use teleportation or interplanar travel to leave, it must first make a Charisma saving throw. On a successful save, the creature can use that magic to exit the cage. On a failed save, the creature doesn\u2019t exit the cage and wastes the spell or effect. The cage also extends into the Ethereal Plane, blocking ethereal travel. This spell can\u2019t be dispelled by Dispel Magic."
            },
            {
                "name": "Fractured Awareness",
                "school": "Divination",
                "time": "Action",
                "range": "120 feet",
                "comp": "V, S",
                "duration": "Concentration, up to 1 minute",
                "desc": "You cause a creature to receive conflicting visions of multiple possible futures. Choose a creature you can see within range. The target makes an Intelligence saving throw. On a failed save, the target takes 12d10 Psychic damage and has Disadvantage on D20 Tests for the duration. On a successful save, the target takes half as much damage only, and the spell ends. At the end of each of its turns, an affected target repeats the save, ending the spell on a success."
            },
            {
                "name": "Plane Shift",
                "school": "Conjuration",
                "time": "Action",
                "range": "Touch",
                "comp": "V, S, M (a forked, metal rod worth 250+ GP and attuned to a plane of existence)",
                "duration": "Instantaneous",
                "desc": "You and up to eight willing creatures who link hands in a circle are transported to a different plane of existence. You can specify a target destination in general terms, such as the City of Brass on the Elemental Plane of Fire or the palace of Dispater on the second level of the Nine Hells, and you appear in or near that destination, as determined by the DM. Alternatively, if you know the sigil sequence of a teleportation circle on another plane of existence, this spell can take you to that circle. If the teleportation circle is too small to hold all the creatures you transported, they appear in the closest unoccupied spaces next to the circle."
            },
            {
                "name": "Power Word Pain",
                "school": "Enchantment",
                "time": "Action",
                "range": "60 feet",
                "comp": "V",
                "duration": "1 minute",
                "desc": "You speak a word of power that causes waves of intense pain to assail one creature you can see within range. If the target has 100 Hit Points or fewer, it takes 6d8 Force damage and has the Charmed condition for the duration. Otherwise, it takes 6d8 Force damage only. While the target is Charmed, its Speed can be no more than 10 feet, and it has Disadvantage on D20 Tests except Constitution saving throws. In addition, when the target tries to cast a spell, it must first succeed on a Constitution saving throw, or the spell dissipates with no effect, and the action, Bonus Action, or Reaction used to cast it is wasted. If that spell was cast with a spell slot, the slot isn\u2019t expended. At the end of each of its turns, the Charmed target makes a Constitution saving throw, ending the spell on itself on a successful save."
            },
            {
                "name": "Reweave Fate",
                "school": "Divination",
                "time": "Reaction, which you take when a creature you can see within 60 feet of you fails a D20 Test",
                "range": "60 feet",
                "comp": "S",
                "duration": "Instantaneous",
                "desc": "You untangle a single thread of fate to encourage a different result. The creature that failed the D20 Test can reroll it with Advantage, and the creature must use the new roll. If the D20 Test is successful, the creature gains 6d10 Temporary Hit Points from its strengthened fate."
            },
            {
                "name": "Transfix",
                "school": "Enchantment",
                "time": "Action",
                "range": "Self",
                "comp": "V, S",
                "duration": "Concentration, up to 1 minute",
                "desc": "For the duration, your appearance becomes otherworldly and alluring. One creature of your choice that you can see within 60 feet of you must succeed on a Charisma saving throw or have the Charmed condition for the duration. While Charmed, the target has the Incapacitated condition, and if the target is more than 5 feet away from you, it moves on its turn toward you by the most direct route, trying to get within 5 feet of you. If the Charmed creature ends its turn within 5 feet of you, it takes 4d8 Psychic damage. The target doesn\u2019t avoid Opportunity Attacks when moving toward you, but before moving into damaging terrain (such as lava or a pit), the target repeats the save, ending the spell on itself on a success. Until the spell ends, you can take a Magic action on subsequent turns to target another creature, but you can\u2019t target a creature again if it has succeeded on a save against this casting of the spell. **Using a Higher-Level Spell Slot.** The damage increases by 1d8 for each spell slot level above 7."
            },
            {
                "name": "Void Star",
                "school": "Necromancy",
                "time": "Action",
                "range": "120 feet",
                "comp": "V, S, M (a fragment of a meteor)",
                "duration": "Instantaneous",
                "desc": "You conjure forth a fragment of a dark star and launch it at one creature that you can see within range. Make a ranged spell attack against the target. On a hit, the target takes 6d12 Necrotic damage. Hit or miss, the target takes 3d12 Necrotic damage at the end of its next turn, and you regain Hit Points equal to that damage. **Using a Higher-Level Spell Slot.** The damage (both initial and later) increases by 1d12 for each spell slot level above 7."
            }
        ],
        "Level 8": [
            {
                "name": "Befuddlement",
                "school": "Enchantment",
                "time": "Action",
                "range": "150 feet",
                "comp": "V, S, M (a key ring with no keys)",
                "duration": "Instantaneous",
                "desc": "You blast the mind of a creature that you can see within range. The target makes an Intelligence saving throw. On a failed save, the target takes 10d12 Psychic damage and can't cast spells or take the Magic action. At the end of every 30 days, the target repeats the save, ending the effect on a success. The effect can also be ended by the Greater Restoration, Heal, or Wish spell. On a successful save, the target takes half as much damage only."
            },
            {
                "name": "Demiplane",
                "school": "Conjuration",
                "time": "Action",
                "range": "60 feet",
                "comp": "S",
                "duration": "1 hour",
                "desc": "You create a shadowy Medium door on a flat solid surface that you can see within range. This door can be opened and closed, and it leads to a demiplane that is an empty room 30 feet in each dimension, made of wood or stone (your choice). When the spell ends, the door vanishes, and any objects inside the demiplane remain there. Any creatures inside also remain unless they opt to be shunted through the door as it vanishes, landing with the Prone condition in the unoccupied spaces closest to the door\u2019s former space. Each time you cast this spell, you can create a new demiplane or connect the shadowy door to a demiplane you created with a previous casting of this spell. Additionally, if you know the nature and contents of a demiplane created by a casting of this spell by another creature, you can connect the shadowy door to that demiplane instead."
            },
            {
                "name": "Dominate Monster",
                "school": "Enchantment",
                "time": "Action",
                "range": "60 feet",
                "comp": "V, S",
                "duration": "Concentration, up to 1 hour",
                "desc": "One creature you can see within range must succeed on a Wisdom saving throw or have the Charmed condition for the duration. The target has Advantage on the save if you or your allies are fighting it. Whenever the target takes damage, it repeats the save, ending the spell on itself on a success. You have a telepathic link with the Charmed target while the two of you are on the same plane of existence. On your turn, you can use this link to issue commands to the target (no action required), such as \u201cAttack that creature,\u201d \u201cMove over there,\u201d or \u201cFetch that object.\u201d The target does its best to obey on its turn. If it completes an order and doesn\u2019t receive further direction from you, it acts and moves as it likes, focusing on protecting itself. You can command the target to take a Reaction but must take your own Reaction to do so. **Using a Higher-Level Spell Slot.** Your Concentration can last longer with a level 9 spell slot (up to 8 hours)."
            },
            {
                "name": "Entrancing Mirrors",
                "school": "Illusion",
                "time": "Action",
                "range": "90 feet",
                "comp": "V, S, M (a mirror shard)",
                "duration": "Concentration, up to 1 minute",
                "desc": "You create dozens of illusory mirrors to confuse up to three creatures of your choice that you can see within range. Each target makes an Intelligence saving throw. On a failed save, a target takes 7d6 Psychic damage and has the Stunned condition. While the target is Stunned, its Speed is halved. On a successful save, a target takes half as much damage only. A Stunned target repeats the Intelligence saving throw at the end of each of its turns, ending the spell on itself on a success."
            },
            {
                "name": "Glibness",
                "school": "Enchantment",
                "time": "Action",
                "range": "Self",
                "comp": "V",
                "duration": "1 hour",
                "desc": "Until the spell ends, when you make a Charisma check, you can replace the number you roll with a 15. Additionally, no matter what you say, magic that would determine if you are telling the truth indicates that you are being truthful."
            },
            {
                "name": "Iron Body",
                "school": "Transmutation",
                "time": "Action",
                "range": "Touch",
                "comp": "V, S, M (diamond dust worth 250+ GP, which the spell consumes)",
                "duration": "Concentration, up to 1 hour",
                "desc": "One willing creature you touch transforms into living metal. Until the spell ends, the target\u2019s Exhaustion level can\u2019t increase; the target has Resistance to Bludgeoning, Fire, Piercing, and Slashing damage; and it has Immunity to Poison damage and the Paralyzed, Petrified, and Poisoned conditions. If the target is Paralyzed, Petrified, or Poisoned when you cast the spell, those conditions immediately end for the target."
            },
            {
                "name": "Lightning Ring",
                "school": "Evocation",
                "time": "Bonus Action",
                "range": "Self",
                "comp": "V, S, M (a bit of fur and a glass ring)",
                "duration": "Concentration, up to 10 minutes",
                "desc": "A ring of crackling electricity fills a 10-foot Emanation originating from you. Whenever the Emanation enters a creature\u2019s space and whenever a creature enters the Emanation or ends its turn there, you can force that creature to make a Constitution saving throw. On a failed save, the creature takes 3d6 Lightning damage plus 3d6 Thunder damage, and it has the Deafened condition for 1 minute. On a successful save, the creature takes half as much damage only. As a Magic action while the spell is active, you can emit a 60-foot-long, 5-foot-wide Line out from you in a direction you choose. Each creature in the Line makes a Dexterity saving throw, taking 6d6 Lightning damage on a failed save or half as much damage on a successful one."
            },
            {
                "name": "Power Word Stun",
                "school": "Enchantment",
                "time": "Action",
                "range": "60 feet",
                "comp": "V",
                "duration": "Instantaneous",
                "desc": "You overwhelm the mind of one creature you can see within range. If the target has 150 Hit Points or fewer, it has the Stunned condition. Otherwise, its Speed is 0 until the start of your next turn. The Stunned target makes a Constitution saving throw at the end of each of its turns, ending the condition on itself on a success."
            }
        ],
        "Level 9": [
            {
                "name": "Astral Projection",
                "school": "Necromancy",
                "time": "1 hour",
                "range": "10 feet",
                "comp": "V, S, M (for each of the spell's targets, one jacinth worth 1,000+ GP and one silver bar worth 100+ GP, all of which the spell consumes)",
                "duration": "Until dispelled",
                "desc": "You and up to eight willing creatures within range project your astral bodies into the Astral Plane (the spell ends instantly if you are already on that plane). Each target's body is left behind in a state of suspended animation; it has the Unconscious condition, doesn't need food or air, and doesn't age. A target's astral form resembles its body in almost every way, replicating it's game statistics and possessions. The principal difference is the addition of a silvery cord that trails from between the shoulderblades of the astral form. The cord fades from view after 1 foot. If the cord is cut - which happens only when an effect states that it does so - the target's body and astral form both die. A target's astral form can travel through the Astral Plane. The moment an astral form leaves that plane, the target's body and possessions travel along the silver cord, causing the target to re-enter its body on the new plane. Any damage or other effects that apply to an astral form have no effect on the target's body and vice versa. If a target's body or astral form drops to 0 Hit Points, the spell ends for that target. The spell ends for all the targets if you take a Magic action to dismiss it. When the spell ends for a target who isn't dead, the target reappears in its body and exits the state of suspended animation."
            },
            {
                "name": "Blade of Disaster",
                "school": "Conjuration",
                "time": "Bonus Action",
                "range": "60 feet",
                "comp": "V, S",
                "duration": "Concentration, up to 1 minute",
                "desc": "You create a 3-foot-long blade-shaped planar rift that lasts for the duration. The rift appears within range in a space of your choice, and you can immediately make up to two melee spell attacks, each one against a creature or object within 5 feet of the rift. On a hit, the target takes 10d6 Force damage. This attack scores a Critical Hit if the number on the d20 is 18 or higher. As a Bonus Action on your later turns, you can move the rift up to 60 feet and repeat the two attacks against a creature or an object within 5 feet of it. You can direct the attacks at the same target or at different ones. The blade can harmlessly pass through any barrier, including ones created by spells like Wall of Force."
            },
            {
                "name": "Detonate",
                "school": "Evocation",
                "time": "Action",
                "range": "500 feet",
                "comp": "V, S, M (a piece of tinder)",
                "duration": "Instantaneous",
                "desc": "You create a magical, explosive seed inside a creature you can see within range. The target makes a Constitution saving throw, taking 10d10 Fire damage on a failed save or half as much damage on a successful one. An explosion then originates from the target. Each creature in a 60-foot Emanation originating from the target (not including the target) makes a Dexterity saving throw, with Disadvantage if this spell reduced the target to 0 Hit Points. A creature takes 10d10 Fire damage on a failed save or half as much damage on a successful one. A nonmagical object that isn\u2019t being worn or carried also takes the damage if it\u2019s in the Emanation, and the object starts burning if it\u2019s flammable."
            },
            {
                "name": "Foresight",
                "school": "Divination",
                "time": "1 minute",
                "range": "Touch",
                "comp": "V, S, M (a hummingbird feather)",
                "duration": "8 hours",
                "desc": "You touch a willing creature and bestow a limited ability to see into the immediate future. For the duration, the target has Advantage on D20 Tests, and other creatures have Disadvantage on attack rolls against it. The spell ends early if you cast it again."
            },
            {
                "name": "Gate",
                "school": "Conjuration",
                "time": "Action",
                "range": "60 feet",
                "comp": "V, S, M(a diamond worth 5,000+ GP)",
                "duration": "Concentration, up to 1 minute",
                "desc": "You conjure a portal linking an unoccupied space you can see within range to a precise location on a different plane of existence. The portal is a circular opening, which you can make 5 to 20 feet in diameter. You can orient the portal in any direction you choose. The portal lasts for the duration, and the portal's destination is visible through it. The portal has a front and a back on each plane where it appears. Travel through the portal is possible only by moving through its front. Anything that does so is instantly transported to the other plane, appearing in the unoccupied space nearest to the portal. Deities and other planar rulers can prevent portals created by this spell from opening in their presence or anywhere within their domains. When you cast this spell, you can speak the name of a specific creature (a pseudonym, title, or nickname doesn't work). If that creature is on a plane other than the one you are on, the portal opens next to the named creature and transports it to the nearest unoccupied space on your side of the portal. You gain no special power over the creature, and it is free to act as the DM deems appropriate. It might leave, attack you, or help you."
            },
            {
                "name": "Imprisonment",
                "school": "Abjuration",
                "time": "1 minute",
                "range": "30 feet",
                "comp": "V, S, M(a statuette of the target worth 5,000+ GP)",
                "duration": "Until dispelled",
                "desc": "You create a magical restraint to hold a creature that you can see within range. The target must make a Wisdom saving throw. On a successful save, the target is unaffected, and it is immune to this spell for the next 24 hours. On a failed save, the target is imprisoned. While imprisoned, the target doesn't need to breathe, eat, or drink, and it doesn't age. Divination spells can't locate or perceive the imprisoned target, and the target can't teleport. Until the spell ends, the target is also affected by one of the following effects of your choice: **Burial.** The target is entombed beneath the earth in a hollow globe of magical force that is just large enough to contain the target. Nothing can pass into or out of the globe. **Chaining.** Chains firmly rooted in the ground hold the target in place. The target has the Restrained condition and can't be moved by any means. **Hedged Prison.** The target is trapped in a demiplane that is warded against teleportation and planar travel. The demiplane is your choice of a labyrinth, a cage, a tower, or the like. **Minimus Containment.** The target becomes 1 inch tall and is trapped inside an indestructible gemstone or a similar object. Light can pass through the gemstone (allowing the target to see out and other creatures to see in), but nothing else can pass through by any means. **Slumber.** The target has the Unconscious condition and can't be awoken. **Ending the Spell.** When you cast the spell, specify a trigger that will end it. The trigger can be as simple or as elaborate as you choose, but the DM must agree that it has a high likelihood of happening within the next decade. The trigger must be an observable action, such as someone making a particular offering at the temple of your god, saving your true love, or defeating a specific monster. A Dispel Magic spell can end the spell only if it is cast with a level 9 spell slot, targeting either the prison or the component used to create it."
            },
            {
                "name": "Power Word Kill",
                "school": "Enchantment",
                "time": "Action",
                "range": "60 feet",
                "comp": "V",
                "duration": "Instantaneous",
                "desc": "You compel one creature you can see within range to die. If the target has 100 Hit Points or fewer, it dies. Otherwise, it takes 12d12 Psychic damage."
            },
            {
                "name": "True Polymorph",
                "school": "Transmutation",
                "time": "Action",
                "range": "30 feet",
                "comp": "V, S, M (a drop of mercury, a dollop of gum arabic, and a wisp of smoke)",
                "duration": "Concentration, up to 1 hour",
                "desc": "Choose one creature or nonmagical object that you can see within range. The creature shape-shifts into a different creature or a nonmagical object, or the object shape-shifts into a creature (the object must be neither worn nor carried). The transformation lasts for the duration or until the target dies or is destroyed, but if you maintain Concentration on this spell for the full duration, the spell lasts until dispelled. An unwilling creature can make a Wisdom saving throw, and if it succeeds, it isn't affected by this spell. **Creature into Creature.** If you turn a creature into another kind of creature, the new form can be any kind you choose that has a Challenge Rating equal to or less than the target\u2019s Challenge Rating or level. The target's game statistics are replaced by the stat block of the new form, but it retains its Hit Points, Hit Point Dice, alignment, and personality. The target gains a number of Temporary Hit Points equal to the Hit Points of the new form. These Temporary Hit Points vanish if any remain when the spell ends. The target is limited in the actions it can perform by the anatomy of its new form, and it can't speak or cast spells. The target's gear melds into the new form. The creature can't use or otherwise benefit from any of that equipment. **Object into Creature.** You can turn an object into any kind of creature, as long as the creature's size is no larger than the object's size and the creature has a Challenge Rating of 9 or lower. The creature is Friendly to you and your allies. In combat, it takes its turns immediately after yours, and it obeys your commands. If the spell lasts more than an hour, you no longer control the creature. It might remain Friendly to you, depending on how you have treated it. **Creature into Object.** If you turn a creature into an object, it transforms along with whatever it is wearing and carrying into that form, as long as the object's size is no larger than the creature's size. The creature's statistics become those of the object, and the creature has no memory of time spent in this form after the spell ends and it returns to normal."
            },
            {
                "name": "Vision of Elapsing Eons",
                "school": "Illusion",
                "time": "Action",
                "range": "120 feet",
                "comp": "V, S",
                "duration": "1 minute",
                "desc": "You trick a creature you can see within range into believing it is watching itself and its surroundings crumble away, as if eons were passing in moments. The target must succeed on an Intelligence saving throw or take 10d12 Psychic damage and have the Paralyzed condition for the duration."
            },
            {
                "name": "Wail of the Banshee",
                "school": "Necromancy",
                "time": "Action",
                "range": "60 feet",
                "comp": "V",
                "duration": "Instantaneous",
                "desc": "You emit a terrible scream that can kill those who hear it. Choose up to ten creatures within range. Each target with 50 Hit Points or fewer dies. Targets with more than 50 Hit Points make a Constitution saving throw. On a failed save, a target takes 12d10 Psychic damage and has the Deafened condition for 1 hour. On a successful save, a target takes half as much damage only. A target is unaffected by the spell if it can\u2019t hear you."
            },
            {
                "name": "Weird",
                "school": "Illusion",
                "time": "Action",
                "range": "120 feet",
                "comp": "V, S",
                "duration": "Concentration, up to 1 minute",
                "desc": "You try to create illusory terrors in others' minds. Each creature of your choice in a 30-foot-radius Sphere centered on a point within range makes a Wisdom saving throw. On a failed save, a target takes 10d10 Psychic damage and has the Frightened condition for the duration. On a successful save, a target takes half as much damage only. A Frightened target makes a Wisdom saving throw at the end of each of its turns. On a failed save, it takes 5d10 Psychic damage. On a successful save, the spell ends on that target."
            }
        ]
    }
}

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
            "desc": "Use features like **Bardic Inspiration** or **Hex**."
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
            "desc": "Cast a spell with a reaction time (e.g., **Hellish Rebuke**, **Silvery Barbs**)."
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
