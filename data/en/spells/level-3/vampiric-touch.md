---
id: vampiric-touch
title_en: Vampiric Touch
section: spells/level-3
source_url: https://bg3.wiki/wiki/Vampiric_Touch
source_revision: 379776
source_lastmod: '2026-11-28T13:23:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Necromancy spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Melee spell attacks
- Actions
- Sources of Necrotic damage
- Bugs
- Recastable spells
- Sources of healing
uids:
- Target_VampiricTouch
properties:
  Cost: Action + Level 3 Spell Slot
  'Damage: 3~18': 3d6 Necrotic
  Details:
  - Melee Spell Attack Roll
  - 'Melee: 1.5 m (5 ft)'
  - Concentration
---

# Vampiric Touch

**Vampiric Touch** is a [level 3 necromancy spell](https://bg3.wiki/wiki/Spells). It allows spellcasters at melee range to siphon the life force of their target.

## Description

Touch an enemy to siphon their life force and regain half as many [Hit Points](https://bg3.wiki/wiki/Hit_Points).

For 10 turns, you can use **Vampiric Touch** again without expending an additional [Spell Slot](https://bg3.wiki/wiki/Spells#Spell_Slots).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 3 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Damage: 3~18**: 3d6 [Necrotic](https://bg3.wiki/wiki/Necrotic)
- **Details**
  - Melee Spell [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Melee: 1.5 m (5 ft)
  - [Concentration](https://bg3.wiki/wiki/Concentration)

## At higher levels

[Upcasting](https://bg3.wiki/wiki/Upcasting): Casting this spell at a higher level deals an extra 1d6 [Necrotic](https://bg3.wiki/wiki/Necrotic) damage for each spell slot level above 3rd.

## Technical details

UID

`Target_VampiricTouch`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Vampiric Touch

**[Vampiric Touch](https://bg3.wiki/wiki/Vampiric_Touch_(condition))**

Duration: 10 turns

- Each turn, using an [Action](https://bg3.wiki/wiki/Action), can recast Vampiric Touch without expending a [Spell Slot](https://bg3.wiki/wiki/Spells#Spell_Slots).

## How to learn

Classes:

- Class level 5: [Warlock](https://bg3.wiki/wiki/Warlock), [Wizard](https://bg3.wiki/wiki/Wizard), [Circle of the Land](https://bg3.wiki/wiki/Circle_of_the_Land) (Swamp), and [Death Domain](https://bg3.wiki/wiki/Death_Domain) (Domain Spell)
- Class level 6: [College of Lore](https://bg3.wiki/wiki/College_of_Lore) (via [Magical Secrets](https://bg3.wiki/wiki/Magical_Secrets))
- Class level 10: [Bard](https://bg3.wiki/wiki/Bard) (via [Magical Secrets](https://bg3.wiki/wiki/Magical_Secrets))

Other ways to learn:

- [Wizards](https://bg3.wiki/wiki/Wizard) with a [Level 3 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots) can [transcribe](https://bg3.wiki/wiki/Transcribing_scrolls) a [Scroll of Vampiric Touch](https://bg3.wiki/wiki/Scroll_of_Vampiric_Touch) to their spellbooks.

## Notes

- While active, [Vampiric Touch](https://bg3.wiki/wiki/Vampiric_Touch_(condition)) provides the caster with a *Granted* Vampiric Touch spell of the same level. *Granted spells* are issued to the caster after using the original, and can be recast without spending another spell slot as long as [Concentration](https://bg3.wiki/wiki/Concentration) is not broken. Granted spells are not directly tied to the casters' repertoire of known spells (i.e., their spellbook icon in the game). Therefore, if a granted spell is used when multiclassing, subsequent re-uses use the spellcasting modifier of the most recently acquired spellcasting class rather than the spellcasting modifier that was used for the initial casting of Vampiric Touch. In this case, it may result in an unexpectedly low spell save DC.

## Bugs

- The [Level 4 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots), [Level 5 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots), and [Level 6 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots) versions of the recastable spell lack `PowerLevel` entries which leads to these spell versions appearing on the UI to be the [Level 3 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots) version, most notably when using a controller. However, these spell versions *do* cast at the correct level.
