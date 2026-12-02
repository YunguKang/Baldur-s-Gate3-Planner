---
id: dazing-echo
title_en: Dazing Echo
section: features/passive
source_url: https://bg3.wiki/wiki/Dazing_Echo
source_revision: 432239
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- MAG_Thunder_InflictDazeOnReverberatedCreature_Cloak_Passive
---

# Dazing Echo

**Dazing Echo** is a passive feature that dazes enemies if a creature with Reverberation attacks the wearer.

## Description

When a creature with [Reverberation](../../conditions/reverberation.md) deals damage to the wearer, the creature needs to make a [DC](../../core-rules/dice-rolls.md) 13 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) or become [Dazed](../../conditions/dazed.md).

## Technical details

UID

`MAG_Thunder_InflictDazeOnReverberatedCreature_Cloak_Passive`

Stats functor context: `OnDamaged`

## Condition: Dazed

**[Dazed](../../conditions/dazed.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 13)

- Has [Disadvantage](../../core-rules/advantage.md) on [Wisdom](../../core-rules/abilities/wisdom.md) [Saving Throws](../../core-rules/saving-throws.md), can't take [Reactions](../../core-rules/resources.md), and loses the [Dexterity](../../core-rules/abilities/dexterity.md) bonus to their [Armour Class](../../core-rules/armour-class.md).
- Removed if an ally [Helps](../actions/help.md) this creature.

## How to learn

Granted by the equipment:

- [Thunderskin Cloak](../../equipment/cloaks/thunderskin-cloak.md)

## Notes

- **Dazing Echo** may be activated by intentionally triggering an opponent's [Opportunity Attack](opportunity-attack.md).
