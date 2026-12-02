---
id: time-thoroughly-bided
title_en: Time Thoroughly Bided
section: features/passive
source_url: https://bg3.wiki/wiki/Time_Thoroughly_Bided
source_revision: 433355
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- MAG_CQCaster_GainArcaneChargeOnDamaged_Robe_Passive
---

# Time Thoroughly Bided

**Time Thoroughly Bided** is a passive feature that enhances the user's damage.

## Description

The wearer gains [Arcane Charge](../../conditions/arcane-charge.md) whenever they are hit by a melee attack.

## Technical details

UID

`MAG_CQCaster_GainArcaneChargeOnDamaged_Robe_Passive`

Stats functor context: `OnAttacked`

## Condition: Arcane Charge

**[Arcane Charge](../../conditions/arcane-charge.md)**

Duration: 2 turns

- While damaging [Threatened](../../conditions/threatened.md) entities, deal +2 bonus damage with spells.*[[See: Bugs](../../conditions/arcane-charge.md)]*

## How to learn

Granted by the equipment:

- [Bided Time](../../equipment/armour/bided-time.md)

## Notes

- The tooltip for Time Thoroughly Bided does not mention that the wearer receives 2 turns of [Arcane Charge](../../conditions/arcane-charge.md), and any following hits merely reset its duration back to 2 turns.
- [Blood Sacrifice](../actions/blood-sacrifice.md) or an attack made by a party member does not trigger Arcane Charge.
