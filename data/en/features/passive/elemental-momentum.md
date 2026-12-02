---
id: elemental-momentum
title_en: Elemental Momentum
section: features/passive
source_url: https://bg3.wiki/wiki/Elemental_Momentum
source_revision: 432498
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- MAG_ElementalGish_MomentumOnElementalDamage_Boots_Passive
---

# Elemental Momentum

**Elemental Momentum** is a passive feature that temporarily increases the wearer's speed after casting an elemental spell.

## Description

Whenever the wearer deals [Acid](../../core-rules/damage-types/acid.md), [Cold](../../core-rules/damage-types/cold.md), [Fire](../../core-rules/damage-types/fire.md), [Lightning](../../core-rules/damage-types/lightning.md) or [Thunder](../../core-rules/damage-types/thunder.md) damage with [Spells](../../spells/spells.md) or [Cantrip](../../spells/lists/list-of-cantrips.md), they gain [Momentum](../../conditions/momentum.md) for 2 turns.

## Technical details

UID

`MAG_ElementalGish_MomentumOnElementalDamage_Boots_Passive`

Stats functor context: `OnDamage`

## Condition: Momentum

**[Momentum](../../conditions/momentum.md)**

Duration: 2 turns

- Spurred on by a sense of urgency. [Movement Speed](../../core-rules/resources.md) increased by 1.5 m (5 ft) per remaining duration of this effect.
- Removed when [Restrained](../../conditions/restrained.md), [Incapacitated](../../conditions/technical/incapacitated-status-group.md), [Prone](../../conditions/technical/prone-status-group.md), or slowed down.
- **Momentum** has a maximum Duration: 5 turns.

## How to learn

Granted by the equipment:

- [Boots of Elemental Momentum](../../equipment/footwear/boots-of-elemental-momentum.md)

## Notes

- Elemental Momentum does not require spell damage be dealt specifically to creatures; it is also triggered by damaging world items.
