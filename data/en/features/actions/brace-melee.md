---
id: brace-melee
title_en: Brace (Melee)
section: features/actions
source_url: https://bg3.wiki/wiki/Brace_(Melee)
source_revision: 441529
source_lastmod: '2026-11-28T13:23:43Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Movement-expending actions
- Bugs
uids:
- Shout_Steady
properties:
  Cost: 6 m (20 ft) Movement Speed
  Details:
  - 'Recharge: Short rest'
  - 'Duration: 1 turn'
---

# Brace (Melee)

> See also: [Brace (Ranged)](brace-ranged.md)

**Brace (Melee)** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) available to characters [proficient](../../core-rules/proficiency.md) in and wielding a [glaive](../../equipment/other/glaives.md) or [pike](../../equipment/other/pikes.md) in their main hand.

## Description

Spend 6 m (20 ft) of your [movement](../../core-rules/resources.md). For the rest of your turn, roll melee damage twice and use the highest result.

## Properties

- **Cost**: 6 m (20 ft) [Movement Speed](../../core-rules/resources.md)
- **Details**
  - Recharge: [Short rest](../../core-rules/resting.md)
  - Duration: 1 turn

## Technical details

UID

`Shout_Steady`

Spell flags

IsDefaultWeaponAction

## Condition: Braced

**[Braced](https://bg3.wiki/wiki/Braced)**

Duration: 1 turn

- On damage rolls, roll twice and use the higher result.

## How to learn

Granted by wielding the following weapon types with [proficiency](../../core-rules/proficiency.md):

- [Glaives](../../equipment/other/glaives.md)
- [Pikes](../../equipment/other/pikes.md)

## Notes

- The effect of Brace is equivalent the [Savage Attacker](../passive/savage-attacker.md) feat and stacks with it. With both, each damage die is rolled 3 times and the highest value is taken.
- The effect works when used before [Wild Shape](wild-shape.md) but only Myrmydon attacks with weapons make use of this bonus.
- When used with [Savage Attacker](../passive/savage-attacker.md) and [Great Weapon Fighting](../passive/great-weapon-fighting.md), Brace will do a first roll and reroll if it is a 1 or 2, and then roll 2 more times and use the highest result. When used in this way, the effects of Savage Attacker and Great Weapon Fighting still function together, but with diminishing returns (see tables).
- Brace breaks [Hiding](../../conditions/hiding.md) and [Invisible](../../conditions/invisible.md).

## Bugs

- When combined with other dice rerolling features, the combat log may show an incorrect number of rerolls.

## Math

### Average bonus damage of Brace

| Damage die | Average bonus damage | Average damage roll |
|---|---|---|
| 1d4 | 0.63 | 3.13 |
| 1d6 | 0.97 | 4.47 |
| 1d8 | 1.31 | 5.81 |
| 1d10 | 1.65 | 7.15 |
| 1d12 | 1.99 | 8.49 |
| 2d6 | 1.94 | 8.94 |

### Average bonus damage of Brace and Savage Attacker

| Damage die | Average bonus damage | Average damage roll | Avg bonus damage added by Savage Attacker (or Brace) |
|---|---|---|---|
| 1d4 | 0.94 | 3.44 | 0.32 |
| 1d6 | 1.46 | 4.96 | 0.49 |
| 1d8 | 1.97 | 6.47 | 0.66 |
| 1d10 | 2.47 | 7.97 | 0.82 |
| 1d12 | 2.98 | 9.48 | 0.99 |
| 2d6 | 2.92 | 9.92 | 0.98 |

### Average bonus damage of Brace and Savage Attacker and Great Weapon Fighting

| Damage die | Average bonus damage | Average damage roll | Avg bonus damage added by Great Weapon Fighting | Avg bonus damage added by Savage Attacker |
|---|---|---|---|---|
| 1d4 | 1.08 | 3.58 | 0.14 | 0.21 |
| 1d6 | 1.62 | 5.12 | 0.16 | 0.35 |
| 1d8 | 2.13 | 6.63 | 0.16 | 0.51 |
| 1d10 | 2.64 | 8.14 | 0.17 | 0.67 |
| 1d12 | 3.14 | 9.64 | 0.16 | 0.83 |
| 2d6 | 3.24 | 10.24 | 0.32 | 0.70 |
