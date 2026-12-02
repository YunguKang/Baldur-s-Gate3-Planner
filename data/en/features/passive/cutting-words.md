---
id: cutting-words
title_en: Cutting Words
section: features/passive
source_url: https://bg3.wiki/wiki/Cutting_Words
source_revision: 432220
source_lastmod: '2026-11-28T13:26:51Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Passives that gain benefits at higher levels
- Bugs
- Class features
- Passive features
uids:
- CuttingWords
- Interrupt_CuttingWords
---

# Cutting Words

**Cutting Words** is a passive feature/reaction available to [College of Lore](https://bg3.wiki/wiki/College_of_Lore) Bards that grants a reaction to apply a penalty die to attack rolls, saving throws, and ability checks.

## Description

Use your wit to distract a creature and sap its confidence.

## At higher levels

- At bard level 5, the penalty increases to -1d8.
- At bard level 10, the penalty increases to -1d10.

## Technical details

UID

`CuttingWords`

Property flags: Highlighted

## Reaction: Cutting Words

Cutting Words (Reaction + Bardic Inspiration)

The target receives a -1d6 penalty to [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll), [Ability Checks](https://bg3.wiki/wiki/Ability_Check) or damage dealt.

- Ask
- UID `Interrupt_CuttingWords`

## How to learn

Classes:

- Class level 3: [College of Lore](https://bg3.wiki/wiki/College_of_Lore)

## Notes

- Unlike in D&D 5th Edition rules, Cutting Words cannot be applied to damage rolls. However, it can be applied to saving throws (which is normally available only to Eloquence Bards).
- In most cases using this action causes the caster to make a verbal quip or insult the target, drawing on the same pool of dialogue options as [Vicious Mockery](https://bg3.wiki/wiki/Vicious_Mockery). [These remarks](https://bg3.wiki/wiki/List_of_Vicious_Mockery_insults) are fully voice acted, including for characters who do not normally have access to the action.

## Bugs

- The visual effect and reaction spell are always directed towards the *source* of the attack, whether the attack has an attack roll or a saving throw. As a result, when Cutting Words is used to the reduce the saving throw roll of an enemy against a spell cast by a non-enemy creature, the visual effect and reaction spell are still directed towards the caster.
  - The reaction spell is flagged as a harmful spell, and if the caster is a neutral creature it may become hostile towards the bard and their party.
- Due to a bug in reaction processing, if Cutting Words forces an enemy to fail a saving throw, a few abilities with multiple requirements have those requirements ignored. This is known to happen with [Piercing Shot](https://bg3.wiki/wiki/Piercing_Shot), [Profane Scourge](https://bg3.wiki/wiki/Profane_Scourge), and [Slay](https://bg3.wiki/wiki/Slay).
- Despite being flagged with `HasVerbalComponent`, Cutting Words can be used even while silenced.
- Cutting Words does not show the potency of the bardic dice in its description when displayed in the combat log.
- Cutting Words checks for the bard level of the *source* of the attack, instead of the bard that is using Cutting Words (*observer*). As a result, unless the attacker is also a bard, the maximum difference in roll value that Cutting Words can trigger on is 6 instead of the expected 8 or 10 for bards that are level 5 or above.
