---
id: impulse-blast
title_en: Impulse Blast
section: features/passive
source_url: https://bg3.wiki/wiki/Impulse_Blast
source_revision: 432685
source_lastmod: '2026-11-28T13:23:45Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- UND_DuergarRaft_Hammer_Passive
---

# Impulse Blast

**Impulse Blast** is a passive feature that sends a shockwave when its wielder kills a creature or lands a critical hit.

## Description

Knocks nearby creatures [Prone](../../conditions/prone.md) after killing a target or landing a [Critical Hit](../../core-rules/critical-hit.md).

## Technical details

UID

`UND_DuergarRaft_Hammer_Passive`

Stats functor context: `OnDamage`

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 2 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14)

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Granted by the weapons:

- [Intransigent Warhammer](../../equipment/weapons/intransigent-warhammer.md)

## Notes

- Impulse Blast only activates on attacks made with the [Intransigent Warhammer](../../equipment/weapons/intransigent-warhammer.md).
- Only enemies are affected by the blast.

## Bugs

- Despite suggesting it automatically knocks nearby enemies prone, Impulse Blast has a hidden [DC](../../core-rules/dice-rolls.md) 14 [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throw](../../core-rules/saving-throws.md).
