---
id: blessed-mercy
title_en: Blessed Mercy
section: features/passive
source_url: https://bg3.wiki/wiki/Blessed_Mercy
source_revision: 432121
source_lastmod: '2026-11-28T13:25:11Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- UNI_MassHealRing_Passive
---

# Blessed Mercy

**Blessed Mercy** is a passive feature that adds attack bonuses and saving throw bonuses when the wearer heals them.

## Description

When you heal a creature, it gains a **+1d4** bonus to [Attack Rolls](../../core-rules/attacks.md) and [Saving Throws](../../core-rules/saving-throws.md) for 2 turns.

## Technical details

UID

`UNI_MassHealRing_Passive`

Stats functor context: `OnHeal`

## Condition: Bless

**[Bless](../../conditions/bless-condition.md)**

Duration: 2 turns

- Gains a **+1d4** bonus to [Attack Rolls](../../core-rules/attacks.md) and [Saving Throws](../../core-rules/saving-throws.md).

## How to learn

Granted by the equipment:

- [The Whispering Promise](../../equipment/rings/the-whispering-promise.md)

## Notes

- Applies the same condition as the standard [Bless](../../spells/level-1/bless.md) spell, and therefore cannot stack with it.
  - Despite also being called [Bless](../../spells/level-1/bless.md), this buff is not enhanced by the [Staff of Arcane Blessing](../../equipment/weapons/staff-of-arcane-blessing.md).
- Multi-target healing abilities, such as [Mass Healing Word](../../spells/level-3/mass-healing-word.md) or a thrown [Potion of Healing](../../items/consumables/potion-of-healing.md), bless all affected creatures (potentially including the caster).
- Drinking a [Potion of Healing](../../items/consumables/potion-of-healing.md) counts as healing oneself and triggers the effect of the ring as well.
- The Bless effect is applied even if the target being healed is already at full health.
- Healing effects from the [Ring of Regeneration](../../equipment/rings/ring-of-regeneration.md), [Helm of Balduran](../../equipment/headwear/helm-of-balduran.md), or taking a [Short Rest](../../core-rules/resting.md) all count as healing oneself and trigger the effect of the ring as well.
- The self-healing from [Life Domain](../../classes/subclasses/life-domain.md) Cleric's [Blessed Healer](blessed-healer.md) does not trigger the effect.
- Gaining [temporary hit points](https://bg3.wiki/wiki/Temporary_hit_points) does not count as healing and therefore does not trigger the effect.
