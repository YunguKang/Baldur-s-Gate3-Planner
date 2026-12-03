---
id: quake
title_en: Quake
section: features/actions
source_url: https://bg3.wiki/wiki/Quake
source_revision: 367314
source_lastmod: '2026-11-28T13:25:08Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Bonus actions
- Sources of Bludgeoning damage
uids:
- Shout_Stomp_AdamantineGolem
properties:
  Cost: Bonus Action
  'Damage: 3~12': 3d4 Bludgeoning
  Details:
  - STR Save (Spell save DC)
  - 'Range: Self'
  - 'AoE: 12 m (40 ft) Radius'
  - 'Targets: All other non-floating creatures in range'
---

# Quake

**Quake** is a bonus action used by [Grym](../../creatures/grym.md). It creates a shockwave which travels outward 12 m (40 ft) in every direction that damages and knocks over other creatures touching the ground. Grym unlocks this action after dropping to 70% hit points.

## Description

Stomp the ground to cause a massive shockwave and knock nearby creatures [Prone](../../conditions/prone.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 3~12**: 3d4 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: Self
  - AoE: 12 m (40 ft) Radius
  - Targets: All other non-floating creatures in range

## At higher levels

On Tactician difficulty and above, Grym receives an unlisted +2d8 bonus to all damage it deals, increasing the damage of this attack to:

**Damage: 5~28**

3d4 + 2d8 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)

## Technical details

UID

`Shout_Stomp_AdamantineGolem`

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 2 turns

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Grym](../../creatures/grym.md)

## Notes

- Floating creatures, such as the [Magma Mephits](../../creatures/magma-mephit.md) summoned during the fight, are unaffected by this attack.
