---
id: absolute-night
title_en: Absolute Night
section: features/passive
source_url: https://bg3.wiki/wiki/Absolute_Night
source_revision: 432021
source_lastmod: '2026-11-28T13:23:32Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- FOR_TrueSoul_SpearPassive
---

# Absolute Night

**Absolute Night** is a passive feature that lets the weapon blind its targets.

## Description

[Blind](../../conditions/blinded.md) targets that fail a [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throw](../../core-rules/saving-throws.md). Deals an additional 2d6 [Piercing](../../core-rules/damage-types/piercing.md) to certain creatures that sport multiple sets of eyes.

## Technical details

UID

`FOR_TrueSoul_SpearPassive`

## Condition: Blinded

**[Blinded](../../conditions/blinded.md)**

Duration: 2 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 11)

- Has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md). Range of attacks and spells reduced to 3 m (10 ft).
- Attack Rolls against Blinded creatures have [Advantage](../../core-rules/advantage.md).

## How to learn

Granted by the weapons:

- [Vision of the Absolute](../../equipment/weapons/vision-of-the-absolute.md)

## Notes

- As implied in the description of Absolute Night, the passive feature deals extra damage to spiders, spider-like enemies, spectators and other creatures with many eyes. This only works with melee attacks. Thrown weapon hits do not trigger this bonus.
  - Likewise, the ability to blind opponents does not function when a weapon with this passive is thrown.
- Although the combat log shows (if the target succeeds the roll) a breakdown of the roll indicating that Absolute Night uses the [Spell DC](../../core-rules/dice-rolls.md), the actual DC is fixed at 11.

## Bugs

- The saving throw against being [Blinded](../../conditions/blinded.md) is incorrectly attributed in the combat log against the attacker or the attack which was used, rather than against Absolute Night.
