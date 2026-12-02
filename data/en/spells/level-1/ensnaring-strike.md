---
id: ensnaring-strike
title_en: Ensnaring Strike
section: spells/level-1
source_url: https://bg3.wiki/wiki/Ensnaring_Strike
source_revision: 437999
source_lastmod: '2026-11-28T13:23:48Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Level 1 Spells
- Conjuration spells
- Spells that gain benefits at higher levels
- Strength saving throws
- Actions
- Bonus actions
- Sources of Piercing damage
uids:
- Projectile_EnsnaringStrike_Container
properties:
  Cost: Action
  Cost on hit: Bonus Action + Level 1 Spell Slot
  'Damage: 1~6': Normal weapon damage + 1d6 Piercing (Per turn)
  Details:
  - Attack Roll
  - STR Save (Spell save DC)
  - Concentration
---

# Ensnaring Strike

**Ensnaring Strike** is a [level 1 conjuration spell](../spells.md). This spell allows spellcasters to use weapon attacks to ensnare enemies with thorny vines and deal [Piercing](../../core-rules/damage-types/piercing.md) damage to them each turn.

## Description

Your attack summons thorny vines that possibly [Ensnare](../../conditions/ensnared-ensnaring-strike.md) your target.

Ensnared creatures cannot move and take 1d6 [Piercing](../../core-rules/damage-types/piercing.md) damage at the start of each turn. An ally can use their [Help](../../features/actions/help.md) action to try and tear away the vines.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Cost on hit**: [Bonus Action](../../core-rules/resources.md) + [Level 1 Spell Slot](../spells.md)
- **Damage: 1~6**: Normal weapon damage+ 1d6 [Piercing](../../core-rules/damage-types/piercing.md) (Per turn)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

[Upcasting](../../core-rules/upcasting.md): [Ensnared](../../conditions/ensnared-ensnaring-strike.md) condition deals an extra 1d6 [Piercing](../../core-rules/damage-types/piercing.md) damage per level.

## Technical details

UID

`Projectile_EnsnaringStrike_Container`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Variants

- [Ensnaring Strike (Ranged)](ensnaring-strike-ranged.md)
- [Ensnaring Strike (Melee)](ensnaring-strike-melee.md)

## Condition: Ensnared (Ensnaring Strike)

**[Ensnared](../../conditions/ensnared-ensnaring-strike.md)**

Duration: 10 turns

- Cannot move and takes 1d6 [Piercing](../../core-rules/damage-types/piercing.md) damage per turn.
- [Attack Rolls](../../core-rules/attacks.md) against the creature have [Advantage](../../core-rules/advantage.md), while the creature's Attack Rolls and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md) have [Disadvantage](../../core-rules/advantage.md).
- Remove when [Helped](../../features/actions/help.md).

## How to learn

Classes:

- Class level 2: [Ranger](../../classes/ranger.md)
- Class level 3: [Oath of the Ancients](../../classes/subclasses/oath-of-the-ancients.md) (Oath Spell)

## Notes

- Ensnaring Strike triggers [Extra Attack](../../features/passive/extra-attack.md).
- Ensnaring Strike pairs well with [Bounty Hunter](../../features/passive/bounty-hunter.md) or [Sharpened Snare Cuirass](../../equipment/armour/sharpened-snare-cuirass.md).
