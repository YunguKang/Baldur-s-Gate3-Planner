---
id: blade-barrier
title_en: Blade Barrier
section: spells/level-6
source_url: https://bg3.wiki/wiki/Blade_Barrier
source_revision: 328421
source_lastmod: '2026-11-28T13:23:58Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 6 Spells
- Evocation spells
- Dexterity saving throws
- Actions
- Sources of Slashing damage
- Bugs
uids:
- Wall_BladeBarrier
properties:
  Cost: Action + Level 6 Spell Slot
  'Damage: 6~60': 6d10 Slashing
  Details:
  - DEX Save
  - 'Range: 18 m (60 ft)'
  - 'Creates Area: Blade Barrier'
  - Concentration
---

# Blade Barrier

**Blade Barrier** is a [level 6 evocation spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to summon a wall of cutting blades.

## Description

Summons a wall of razor-sharp blades that turns the area into [Difficult Terrain](https://bg3.wiki/wiki/Difficult_Terrain) and damages anyone foolish enough to come close.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 6 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Damage: 6~60**: 6d10 [Slashing](https://bg3.wiki/wiki/Slashing)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws)
  - Range: 18 m (60 ft)
  - Creates Area: Blade Barrier
  - [Concentration](https://bg3.wiki/wiki/Concentration)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Wall_BladeBarrier`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Area: Blade Barrier

**[Blade Barrier](https://bg3.wiki/wiki/Blade_Barrier_(area))**Duration: 60 turnsAoE: 36 m (120 ft) Line Type: [Summoned](https://bg3.wiki/wiki/Area#Summoned) Condition: Blade Barrier **[Blade Barrier](https://bg3.wiki/wiki/Blade_Barrier_(condition))**[DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) • Creatures that approach the barrier are slit and sliced and cut and carved like so much meat on a blood-grouted block.<br>• Affected entities take 6d10 [Slashing](https://bg3.wiki/wiki/Slashing) damage per turn.

## How to learn

Classes:

- Class level 11: [Cleric](https://bg3.wiki/wiki/Cleric)

## Bugs

- The DC for this spell save does not function properly:
  - The initial spell save DC for damage caused by casting and entering the wall is fixed at 15.
  - The DC for starting a turn inside the wall is fixed at 3.
  - The DC for starting a turn near the wall is fixed at 10.
