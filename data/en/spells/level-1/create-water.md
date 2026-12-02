---
id: create-water
title_en: Create Water
section: spells/level-1
source_url: https://bg3.wiki/wiki/Create_Water
source_revision: 360058
source_lastmod: '2026-11-28T13:21:54Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Transmutation spells
- Spells that gain benefits at higher levels
- Actions
uids:
- Target_CreateWater
properties:
  Cost: Action + Level 1 Spell Slot
  Details:
  - 'Range: 9 m (30 ft)'
  - 'AoE: 4 m (13 ft) Radius'
  - 'Creates Area: Water'
---

# Create Water

**Create Water** is a [level 1 transmutation spell](https://bg3.wiki/wiki/Spells). This spell is a variant of [Create or Destroy Water](https://bg3.wiki/wiki/Create_or_Destroy_Water) that allows spellcasters to conjure an area of water that rain from thin air and forms a water surface. Creatures standing in the area when the spell is cast will become [Wet](https://bg3.wiki/wiki/Wet).

## Description

Call forth rain. It extinguishes exposed flames and forms a [Water](https://bg3.wiki/wiki/Water_(surface)) surface.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 1 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Details**
  - Range: 9 m (30 ft)
  - AoE: 4 m (13 ft) Radius
  - Creates Area: Water

## At higher levels

[Upcasting](https://bg3.wiki/wiki/Upcasting): When the spell is cast a 2nd Level or higher, the area that you can create water increases by 2 m (7 ft) for each spell slot level above 1st.

## Technical details

UID

`Target_CreateWater`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Condition: Wet

**[Wet](https://bg3.wiki/wiki/Wet)**

Duration: 3 turns

- [Immune](https://bg3.wiki/wiki/Immune) to [Burning](https://bg3.wiki/wiki/Burning) and [Wild Magic: Burning](https://bg3.wiki/wiki/Wild_Magic:_Burning_(condition)).
- [Resistant](https://bg3.wiki/wiki/Resistant) to [Fire](https://bg3.wiki/wiki/Fire) damage.
- [Vulnerable](https://bg3.wiki/wiki/Vulnerable) to [Lightning](https://bg3.wiki/wiki/Lightning) and [Cold](https://bg3.wiki/wiki/Cold) damage.

## Area: Water

**[Water](https://bg3.wiki/wiki/Water_(surface))**AoE: 4 m (13 ft) Radius Douses unprotected flames. Can be electrified or frozen. Type: [Surface](https://bg3.wiki/wiki/Area#Surface)

## How to learn

This spell is a variation of:<br>[Create or Destroy Water](https://bg3.wiki/wiki/Create_or_Destroy_Water)

## Notes

- Any invisible characters caught in the area of effect will be revealed, with no saving throw.
- The incantations for Create Water are *Pluo* ("Rain") and *Aqua pura* ("Pure water").
- A hidden character that is out-of-combat can cast this spell on in-combat characters without using an action. While casting the spell will unhide you and likely force you into combat, the character who Created this water will still have an action to use in the first turn of combat, as though they hadn't cast a spell.
