---
id: skinburster-force
title_en: Skinburster Force
section: features/passive
source_url: https://bg3.wiki/wiki/Skinburster_Force
source_revision: 433143
source_lastmod: '2026-11-28T13:23:32Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Passive item features
- Bugs
- Passive features
uids:
- MAG_ZOC_ForceConduit_Halberd_Passive
---

# Skinburster Force

**Skinburster Force** is a passive feature.

## Description

When the wielder deals melee damage with this weapon, they gain 2 turns of [Force Conduit](../../conditions/force-conduit.md).

## Technical details

UID

`MAG_ZOC_ForceConduit_Halberd_Passive`

Stats functor context: `OnDamage`

## Condition: Force Conduit

**[Force Conduit](../../conditions/force-conduit.md)**

Duration: 2 turns

- [Bludgeoning](../../core-rules/damage-types/bludgeoning.md), [Piercing](../../core-rules/damage-types/piercing.md), and [Slashing](../../core-rules/damage-types/slashing.md) damage against the affected entity is reduced by 1 per turn remaining.
- If the entity takes damage while it has 5 or more turns remaining, it deals 1d4 [Force](../../core-rules/damage-types/force.md)[DRS](../../core-rules/damage-mechanics.md) damage in a 6 m (20 ft) radius.
- Maximum Duration: 7 turns.

## How to learn

Granted by the weapons:

- [The Skinburster](../../equipment/weapons/the-skinburster.md)

## Notes

- Skinburster Force can stack multiple times per attack when using [Cleave](https://bg3.wiki/wiki/Cleave_(Weapon_Action)) or similar multi-hit abilities.

## Bugs

- Skinburster Force triggers multiple times per attack with spells that are considered weapon attacks and include multiple `DealDamage` functions, such as [Booming Blade](../../spells/level-0/booming-blade.md) and the various [Smite](../../spells/other/smite.md) spells.
- After successfully dealing damage with an attack, this passive's code incorrectly checks the *target* of the attack for turns of Force Conduit instead of the *attacker*, and applies certain technical conditions to the target instead of the attacker. As a result, this passive triggers effects such as [Coldbrim Chill](coldbrim-chill.md) from [Coldbrim Hat](../../equipment/headwear/coldbrim-hat.md) against the target.
