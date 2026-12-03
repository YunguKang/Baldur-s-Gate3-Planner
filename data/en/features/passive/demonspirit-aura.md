---
id: demonspirit-aura
title_en: Demonspirit Aura
section: features/passive
source_url: https://bg3.wiki/wiki/Demonspirit_Aura
source_revision: 432261
source_lastmod: '2026-11-28T13:23:08Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
- Toggleable passive features
uids:
- MAG_Zhentarim_Demonspirit_Gloves_Passive
properties:
  _: Toggleable
---

# Demonspirit Aura

**Demonspirit Aura** is a toggleable passive feature granted by the [Abyss Beckoners](../../equipment/handwear/abyss-beckoners.md). They impart [damage resistance](../../core-rules/resistances.md) to the wearer's summons at the risk of driving them [mad](../../conditions/demonspirit-madness.md).

## Description

The wearer's summoned creatures have [resistance](../../core-rules/resistances.md) to all damage except [Psychic](../../core-rules/damage-types/psychic.md) damage.

At the start of the summoned creatures turn, it must succeed a [Wisdom](../../core-rules/abilities/wisdom.md) [Saving Throw](../../core-rules/saving-throws.md) or be driven [Mad](../../conditions/demonspirit-madness.md).

## Properties

- **Details**

- Toggleable

## Technical details

UID

`MAG_Zhentarim_Demonspirit_Gloves_Passive`

Property flags: IsToggled, Temporary, ToggledDefaultOn

Stats functor context: `OnDamaged`, `OnStatusApplied`

## Condition: Demonspirit Aura

**[Demonspirit Aura](../../conditions/demonspirit-aura-condition.md)**

- Affected entity's summoned creature has [Resistance](../../core-rules/resistances.md) to all damage except [Psychic](../../core-rules/damage-types/psychic.md).
- At the start of the summoned creature's turn, it must succeed a [Wisdom](../../core-rules/abilities/wisdom.md) [Saving Throw](../../core-rules/saving-throws.md) or be driven [Mad](../../conditions/demonspirit-madness.md).

## How to learn

Granted by the equipment:

- [Abyss Beckoners](../../equipment/handwear/abyss-beckoners.md)

## Notes

- Though not stated ingame, the aura is visible as a red circle; it emanates from the wearer with a AoE: 9 m (30 ft) Radius.
- Summoned creatures which are otherwise immune to [Charmed](../../conditions/charmed.md) (such as [Calmed](../../conditions/calmed.md) or [Aura of Devotion](../../conditions/aura-of-devotion-condition.md)) cannot go [mad](../../conditions/demonspirit-madness.md).
