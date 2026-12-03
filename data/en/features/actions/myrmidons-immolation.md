---
id: myrmidons-immolation
title_en: Myrmidon's Immolation
section: features/actions
source_url: https://bg3.wiki/wiki/Myrmidon's_Immolation
source_revision: 449217
source_lastmod: '2026-11-28T13:26:03Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
uids:
- Shout_BurningRage_Myrmidon_Fire
properties:
  Cost: Action
  Details:
  - 'Range: Self'
  - Concentration
  - 'Duration: 3 turns'
---

# Myrmidon's Immolation

**Myrmidon's Immolation** is an action available to [Fire Myrmidons](../../creatures/fire-myrmidon.md), including in [Wild Shape: Fire Myrmidon](wild-shape-fire-myrmidon.md) form. It briefly [Hastens](../../spells/level-3/haste.md) the myrmidon, granting an extra [Action](../../core-rules/resources.md).

## Description

Ignite with incandescent, primordial flames that [Hasten](../../conditions/hastened-condition.md) you.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Range: Self
  - [Concentration](../../core-rules/concentration.md)
  - Duration: 3 turns

## Technical details

UID

`Shout_BurningRage_Myrmidon_Fire`

Spell flags

[IsConcentration](../../spells/technical/isconcentration-spell-flag.md), Wildshape

## Condition: Hastened

**[Hastened](../../conditions/hastened-condition.md)**

Duration: 3 turns

- Creature has a +2 bonus to [Armour Class](../../core-rules/armour-class.md), [Advantage](../../core-rules/advantage.md) on [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md), its [Movement Speed](../../core-rules/resources.md) increases by 9 m (30 ft),*[[See: Bugs](../../conditions/hastened-condition.md)]* and it can take one additional [Action](../../core-rules/resources.md) per turn.
- When the condition ends, the creature becomes [Lethargic](../../conditions/lethargic.md).

## How to learn

Used by creatures: [Fire Myrmidon](../../creatures/fire-myrmidon.md)

## Notes

- The extra action granted by this ability works with [Wild Strike](../passive/wild-strike.md) and [Improved Wild Strike](../passive/improved-wild-strike.md) in [Honour mode](../../core-rules/difficulty.md). This is unique because no other source of extra actions works with any form of [Extra Attack](../passive/extra-attack.md) in Honour mode (other than [Action Surge](action-surge.md)).
- While the condition is technically distinct from the normal [Hastened](../../conditions/hastened-condition.md) condition, it shares a stack ID and hence does not stack.
