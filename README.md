# Gaius Tracker

A Streamlit-based D&D 5e character sheet and campaign tracker built for a multiclass Bard / Warlock character.

## Features

- **Vitals & Rest Management:** Track HP, temporary HP, AC, hit dice, and short/long rest resource recovery.
- **Spellbook & Slots:** Manage Bard and Pact Magic spell slots, known cantrips, and prepared/known spells.
- **Skills, Saves & Inventory:** Automatic proficiency bonus, ability modifiers, expertise, and carrying weight calculation.
- **Roleplay & Notes:** Track character bio, persona traits, riff library, and location-based spirit/ward notes.

## Setup

1. **Clone the repository and create a virtual environment:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

2. **Configure character & spell data (optional):**
   - On first run, if `data/gaius_data.json` does not exist, the app automatically copies `data/example_data.json` to `data/gaius_data.json`.
   - To add your own spell library, copy `data/spells.example.json` to `data/spells.json` and populate it with your spells.
   - Both `data/gaius_data.json` and `data/spells.json` are ignored by Git so your personal character and campaign data stay private.

3. **Run the app:**
   ```bash
   streamlit run src/app.py
   ```

## License

MIT License — see [LICENSE](LICENSE).
