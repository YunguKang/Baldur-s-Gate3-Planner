---
id: force-absorption
title_en: Force Absorption
section: features/passive
source_url: https://bg3.wiki/wiki/Force_Absorption
source_revision: 432577
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Passive item features
- Passive features
uids:
- MAG_ZOC_ForceConduit_HeavyArmor_Passive
---

# Force Absorption

**Force Absorption** is a passive feature that increases your defenses as you get hit.

## Description

Gain **2** turns of [Force Conduit](../../conditions/force-conduit.md) when taking [Slashing](../../core-rules/damage-types/slashing.md), [Piercing](../../core-rules/damage-types/piercing.md), or [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage.

## Technical details

UID

`MAG_ZOC_ForceConduit_HeavyArmor_Passive`

Stats functor context: `OnDamaged`

## Condition: Force Conduit

**[Force Conduit](../../conditions/force-conduit.md)**

Duration: 2 turns

- [Bludgeoning](../../core-rules/damage-types/bludgeoning.md), [Piercing](../../core-rules/damage-types/piercing.md), and [Slashing](../../core-rules/damage-types/slashing.md) damage against the affected entity is reduced by 1 per turn remaining.
- If the entity takes damage while it has 5 or more turns remaining, it deals 1d4 [Force](../../core-rules/damage-types/force.md)[DRS](../../core-rules/damage-mechanics.md) damage in a 6 m (20 ft) radius.
- Maximum Duration: 7 turns.

## How to learn

Granted by the equipment:

- [Rippling Force Mail](../../equipment/armour/rippling-force-mail.md)

## Notes

- **Force Absorption** adds 2 turns of [Force Conduit](../../conditions/force-conduit.md) when the character takes at least 1 point of [Slashing](../../core-rules/damage-types/slashing.md), [Piercing](../../core-rules/damage-types/piercing.md), or [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage, including damage from falling, [Warding Bond](../../spells/level-2/warding-bond.md) redirected damage, or self-damage effects (such as [Blood Sacrifice](../actions/blood-sacrifice.md) and [The Scourge Mistress' Bane](the-scourge-mistress-bane.md)).
- If the incoming damage is reduced to zero by a damage reduction effect, such as [Force Conduit](../../conditions/force-conduit.md) or [Heavy Armour Master](heavy-armour-master.md), no turns are added.
- When [Force Conduit](../../conditions/force-conduit.md) triggers its 1d4 [Force](../../core-rules/damage-types/force.md) area damage, it normally reduces its own stacks to zero. With **Force Absorption**, however, the character immediately regains 2 stacks, keeping some damage reduction.
