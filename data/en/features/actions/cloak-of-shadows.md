---
id: cloak-of-shadows
title_en: Cloak of Shadows
section: features/actions
source_url: https://bg3.wiki/wiki/Cloak_of_Shadows
source_revision: 447520
source_lastmod: '2026-11-28T13:25:20Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Bugs
uids:
- Shout_CloakOfShadows_Monk
properties:
  Cost: Action
  Details: 'Range: Self'
---

# Cloak of Shadows

> For the similiar [Trickery Domain](https://bg3.wiki/wiki/Trickery_Domain) cleric action, see [Channel Divinity: Cloak of Shadows](https://bg3.wiki/wiki/Channel_Divinity:_Cloak_of_Shadows).

**Cloak of Shadows** is a [Way of Shadow](https://bg3.wiki/wiki/Way_of_Shadow) monk class action. It allows a monk to enter the shadows and disappear from sight.

## Description

Wrap yourself in shadows to become [Invisible](https://bg3.wiki/wiki/Cloak_of_Shadows_(condition)) if you are [obscured](https://bg3.wiki/wiki/Obscurity).

Area must be Lightly or Heavily Obscured.<br>Invisibility ends early if you attack, cast another spell, take an action, or take damage.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Details**: Range: Self

## Technical details

UID

`Shout_CloakOfShadows_Monk`

Spell flags

[Invisible](https://bg3.wiki/wiki/Invisible_(spell_flag)), [Stealth](https://bg3.wiki/wiki/Stealth_(spell_flag))

## Condition: Cloak of Shadows

**[Cloak of Shadows](https://bg3.wiki/wiki/Cloak_of_Shadows_(condition))**

Duration: 10 turns

- Has [Advantage](https://bg3.wiki/wiki/Advantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) and imposes [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on enemy Attack Rolls.
- Attacking, casting spells, or entering a brightly lit area ends this condition.

## How to learn

Classes:

- Class level 5: [Way of Shadow](https://bg3.wiki/wiki/Way_of_Shadow)

## Notes

- The effect is lost when entering a [Clear Area](https://bg3.wiki/wiki/Clear_Area).

## Bugs

- Due to a poorly coded `RemoveConditions` field, Cloak of Shadows is lost when transitioning from a Lightly [Obscured](https://bg3.wiki/wiki/Obscurity) area to a Heavily Obscured area, and vice versa.
