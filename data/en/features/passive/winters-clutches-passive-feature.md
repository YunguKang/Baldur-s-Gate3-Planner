---
id: winters-clutches-passive-feature
title_en: Winter's Clutches (passive feature)
section: features/passive
source_url: https://bg3.wiki/wiki/Winter's_Clutches_(passive_feature)
source_revision: 433453
source_lastmod: '2026-11-28T13:26:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Passive item features
- Passive features
uids:
- MAG_Frost_GenerateFrostOnDamage_Gloves_Passive
---

# Winter's Clutches (passive feature)

> For the gloves of the same name, see [Winter's Clutches](../../equipment/handwear/winters-clutches.md).

**Winter's Clutches** is a passive feature that encrusts targets in frost whenever the user attacks and deals cold damage.

## Description

When the wearer deals [Cold](../../core-rules/damage-types/cold.md) damage, inflict 2 turns of [Encrusted with Frost](../../conditions/encrusted-with-frost.md) upon the target(s).

## Technical details

UID

`MAG_Frost_GenerateFrostOnDamage_Gloves_Passive`

Stats functor context: `OnDamage`

## Condition: Encrusted with Frost

**[Encrusted with Frost](../../conditions/encrusted-with-frost.md)**

Duration: 2 turns

- Affected entity has [Disadvantage](../../core-rules/advantage.md) on [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- When there are 7 or more turns remaining, the entity must succeed a [DC](../../core-rules/dice-rolls.md) 12 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) or take 1d4 [Cold](../../core-rules/damage-types/cold.md)[DRS](../../core-rules/damage-mechanics.md) and become [Frozen](../../conditions/frozen.md). On a successful save, it only takes half damage. Afterward, the frost sloughs away.
- Removed by [Burning](../../conditions/burning.md).

## How to learn

Granted by the equipment:

- [Winter's Clutches](../../equipment/handwear/winters-clutches.md)
