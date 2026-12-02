---
id: contagion
title_en: Contagion
section: spells/level-5
source_url: https://bg3.wiki/wiki/Contagion
source_revision: 442467
source_lastmod: '2026-11-28T13:24:19Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 5 Spells
- Necromancy spells
- Melee spell attacks
- Actions
uids:
- Target_Contagion
properties:
  Cost: Action + Level 5 Spell Slot
  Details:
  - Melee Spell Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Contagion

**Contagion** is a [level 5 necromancy spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to infect their target with an affliction of their choosing, potentially resulting in the target contracting a disease.

## Description

Poison a target and possibly afflict them with a disease of your choice.

Once infected, the target will roll a [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) each turn. If it accumulates 3 successes, it recovers. If it accumulates 3 failures, it contracts the disease chosen by the spellcaster.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 5 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Details**
  - Melee Spell [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Melee: 1.5 m (5 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_Contagion`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Variants

- [Contagion: Filth Fever](https://bg3.wiki/wiki/Contagion:_Filth_Fever)
- [Contagion: Flesh Rot](https://bg3.wiki/wiki/Contagion:_Flesh_Rot)
- [Contagion: Slimy Doom](https://bg3.wiki/wiki/Contagion:_Slimy_Doom)
- [Contagion: Seizure](https://bg3.wiki/wiki/Contagion:_Seizure)
- [Contagion: Mindfire](https://bg3.wiki/wiki/Contagion:_Mindfire)
- [Contagion: Blinding Sickness](https://bg3.wiki/wiki/Contagion:_Blinding_Sickness)

## How to learn

Classes:

- Class level 9: [Cleric](https://bg3.wiki/wiki/Cleric), [Druid](https://bg3.wiki/wiki/Druid), [Circle of the Spores](https://bg3.wiki/wiki/Circle_of_the_Spores) (Circle Spell), [Circle of the Land](https://bg3.wiki/wiki/Circle_of_the_Land) (Arctic/Forest/Underdark), and [Death Domain](https://bg3.wiki/wiki/Death_Domain) (Domain Spell)
- Class level 10: [Bard](https://bg3.wiki/wiki/Bard) (via [Magical Secrets](https://bg3.wiki/wiki/Magical_Secrets))

## Notes

- After this spell hits, the target is only affected by the less potent Contagion Poisoned condition until it fails 3 saving throws. Then the selected variant of disease sets in and persists after a long rest, essentially forever. To remove this, heal the target with [Lesser Restoration](https://bg3.wiki/wiki/Lesser_Restoration) or a [similar effect](https://bg3.wiki/wiki/Diseased_(status_group)#Removal).
- Casting Contagion outside of battle on any NPC is not considered an aggressive action.
  - However, missing the attack roll when casting the spell *is* considered aggressive and might turn NPCs hostile.
  - After contracting [Contagion: Mindfire](https://bg3.wiki/wiki/Contagion:_Mindfire), NPCs turn [Hostile](https://bg3.wiki/wiki/Hostile) to everyone permanently which may be undesirable for key quest NPCs.
- The conditions inflicted by the different variants of the spell do not share [stack IDs](https://bg3.wiki/wiki/Stack_ID). This means a target can be affected by multiple distinct contagions at the same time.
