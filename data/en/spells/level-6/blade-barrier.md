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

**Blade Barrier** is a [level 6 evocation spell](../spells.md). It allows spellcasters to summon a wall of cutting blades.

## Description

Summons a wall of razor-sharp blades that turns the area into [Difficult Terrain](../../conditions/difficult-terrain.md) and damages anyone foolish enough to come close.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 6 Spell Slot](../spells.md)
- **Damage: 6~60**: 6d10 [Slashing](../../core-rules/damage-types/slashing.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md)
  - Range: 18 m (60 ft)
  - Creates Area: Blade Barrier
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Wall_BladeBarrier`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Area: Blade Barrier

**[Blade Barrier](https://bg3.wiki/wiki/Blade_Barrier_(area))**Duration: 60 turnsAoE: 36 m (120 ft) Line Type: [Summoned](../../core-rules/areas.md) Condition: Blade Barrier **[Blade Barrier](https://bg3.wiki/wiki/Blade_Barrier_(condition))**[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) • Creatures that approach the barrier are slit and sliced and cut and carved like so much meat on a blood-grouted block.<br>• Affected entities take 6d10 [Slashing](../../core-rules/damage-types/slashing.md) damage per turn.

## How to learn

Classes:

- Class level 11: [Cleric](../../classes/cleric.md)

## Bugs

- The DC for this spell save does not function properly:
  - The initial spell save DC for damage caused by casting and entering the wall is fixed at 15.
  - The DC for starting a turn inside the wall is fixed at 3.
  - The DC for starting a turn near the wall is fixed at 10.
