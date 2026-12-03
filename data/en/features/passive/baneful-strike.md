---
id: baneful-strike
title_en: Baneful Strike
section: features/passive
source_url: https://bg3.wiki/wiki/Baneful_Strike
source_revision: 439122
source_lastmod: '2026-11-28T13:26:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_ElementalGish_BaneOnElementalWeaponDamage_Gloves_Passive
---

# Baneful Strike

**Baneful Strike** is a passive feature that applies a penalty to the user's targets when damaged by the user.

## Description

Whenever you deal damage with a weapon attack, the target receives a -1d4 penalty to its [Saving Throw](../../core-rules/saving-throws.md) against your next spell.*[See: Bugs]*

## Technical details

UID

`MAG_ElementalGish_BaneOnElementalWeaponDamage_Gloves_Passive`

Stats functor context: `OnDamage`

## Condition: Baneful Strike

**[Baneful Strike](../../conditions/baneful-strike-condition.md)**

Duration: 2 turns

- Affected entity has a -1d4 penalty to [Saving Throws](../../core-rules/saving-throws.md) against its attacker's next spell.*[[See: Bugs](../../conditions/baneful-strike-condition.md)]*

## How to learn

Granted by the equipment:

- [Gloves of Baneful Striking](../../equipment/handwear/gloves-of-baneful-striking.md)

## Bugs

- Baneful Strike applies a 1d4 penalty to *all* saving throws for its duration, not just the wearer's next spell.
