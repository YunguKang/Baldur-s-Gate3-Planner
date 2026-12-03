---
id: electrified-flail
title_en: Electrified Flail
section: features/actions
source_url: https://bg3.wiki/wiki/Electrified_Flail
source_revision: 402038
source_lastmod: '2026-11-28T13:26:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Melee weapon attacks
- Actions
- Sources of Lightning damage
uids:
- Target_LightningStrike_Myrmidon_Air
properties:
  Cost: Action
  'Damage: 1~10': Normal weapon damage + 1d10 Lightning
  Details:
  - Melee Weapon Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Electrified Flail

**Electrified Flail** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [Flail of the Vortex](../../equipment/weapons/flail-of-the-vortex.md).

## Description

Clout a foe with your lightning-suffused flail and [Stun](../../conditions/stunned.md) them.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~10**: Normal weapon damage+ 1d10 [Lightning](../../core-rules/damage-types/lightning.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_LightningStrike_Myrmidon_Air`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md), Wildshape

## Condition: Stunned

**[Stunned](../../conditions/stunned.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 13)

- Affected creatures cannot move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).
- Affected creatures automatically fail [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed by [Freedom of Movement](../../spells/level-4/freedom-of-movement.md), [Greater Restoration](../../spells/level-5/greater-restoration.md), [Unshackling Strike](unshackling-strike.md).
- Attack Rolls against affected creatures have [Advantage](../../core-rules/advantage.md).
- Breaks [Concentration](../../core-rules/concentration.md) of target when applied

## How to learn

Granted by items:

- [Flail of the Vortex](../../equipment/weapons/flail-of-the-vortex.md)

Used by creatures: [Air Myrmidon](../../creatures/air-myrmidon.md)

## Notes

- This weapon action has no recharge time or other limitations and is strictly better than the myrmidon's standard attack.
