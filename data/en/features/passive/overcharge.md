---
id: overcharge
title_en: Overcharge
section: features/passive
source_url: https://bg3.wiki/wiki/Overcharge
source_revision: 432936
source_lastmod: '2026-11-28T13:23:45Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- UND_Tower_AutomatonHalberd_Passive
---

# Overcharge

**Overcharge** is a passive feature intended to be used by a construct.

## Description

Chance to [Stun](../../conditions/stunned.md) the wielder, unless it is a [Construct](../../creatures/construct.md).

## Technical details

UID

`UND_Tower_AutomatonHalberd_Passive`

Stats functor context: `OnAttack`

## Condition: Stunned

**[Stunned](../../conditions/stunned.md)**

Duration: 1 turn

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 10)

- Affected creatures cannot move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).
- Affected creatures automatically fail [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed by [Freedom of Movement](../../spells/level-4/freedom-of-movement.md), [Greater Restoration](../../spells/level-5/greater-restoration.md), [Unshackling Strike](../actions/unshackling-strike.md).
- Attack Rolls against affected creatures have [Advantage](../../core-rules/advantage.md).
- Breaks [Concentration](../../core-rules/concentration.md) of target when applied

## How to learn

Granted by the weapons:

- [Light of Creation](../../equipment/weapons/light-of-creation.md)

Used by creatures:

- [Bernard](https://bg3.wiki/wiki/Bernard)

## Notes

- This chance to stun the wielder is hidden from combat log, after every attack with this passive feature.
- [Helm of Balduran](../../equipment/headwear/helm-of-balduran.md) grants immunity to Overcharged passive.
