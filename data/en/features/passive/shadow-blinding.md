---
id: shadow-blinding
title_en: Shadow-Blinding
section: features/passive
source_url: https://bg3.wiki/wiki/Shadow-Blinding
source_revision: 433114
source_lastmod: '2026-11-28T13:24:00Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_ShadowBlinding_Weapon_Passive
---

# Shadow-Blinding

**Shadow-Blinding** is a passive feature that lets you blind your target.

## Description

If you attack with [Advantage](../../core-rules/advantage.md), you have a chance to [Blind](../../conditions/blinded.md) your target.*[See: Bugs]*

## Technical details

UID

`MAG_ShadowBlinding_Weapon_Passive`

Stats functor context: `OnDamage`

## Condition: Blinded

**[Blinded](../../conditions/blinded.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14)

- Has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md). Range of attacks and spells reduced to 3 m (10 ft).
- Attack Rolls against Blinded creatures have [Advantage](../../core-rules/advantage.md).

## How to learn

Granted by the weapons:

- [Justiciar's Scimitar](../../equipment/weapons/justiciars-scimitar.md)

## Notes

- Despite the tooltip not stating so, Shadow-Blinding applies *only* to attacks made with the weapon that has this feature.

## Bugs

- In [Honour mode](../../core-rules/difficulty.md), this feature is non-functional.
