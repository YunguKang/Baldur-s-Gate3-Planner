---
id: mortal-reminder
title_en: Mortal Reminder
section: features/passive
source_url: https://bg3.wiki/wiki/Mortal_Reminder
source_revision: 444720
source_lastmod: '2026-11-28T13:22:33Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Class features
- Passive features
uids:
- ClarifiedMortality
---

# Mortal Reminder

**Mortal Reminder** is a passive feature unique to [The Great Old One](https://bg3.wiki/wiki/The_Great_Old_One) Warlock subclass that [Frightens](https://bg3.wiki/wiki/Frightened) creatures upon a critical hit.

## Description

When you land a [Critical Hit](https://bg3.wiki/wiki/Critical_Hit) against a creature,*[See: Bugs]* that creature and any nearby enemies must succeed a [Wisdom](https://bg3.wiki/wiki/Wisdom) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) or become [Frightened](https://bg3.wiki/wiki/Frightened) until the end of their next turn.

## Technical details

UID

`ClarifiedMortality`

Property flags: Highlighted

Stats functor context: `OnAttack`

## Condition: Frightened (Mortal Reminder)

**[Frightened](https://bg3.wiki/wiki/Frightened_(Mortal_Reminder))**

Duration: 1 turn

[WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws)

- Cannot move. Frightened entities also have [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Ability Checks](https://bg3.wiki/wiki/Ability_Check) and [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll).

## How to learn

Classes:

- Class level 1: [The Great Old One](https://bg3.wiki/wiki/The_Great_Old_One)

Used by creatures:

- [Cursed Imp](https://bg3.wiki/wiki/Cursed_Imp), [Kree Derryck](https://bg3.wiki/wiki/Kree_Derryck)

## Notes

- The Wisdom save DC uses the [spellcasting ability modifier](https://bg3.wiki/wiki/Item_spellcasting_ability) of the last class the attacker took a first level in. This may not be Charisma if they multiclassed from warlock to another class.
- The Wisdom saving throw for Mortal Reminder applies to all enemies within a 3 m (10 ft) radius of the critically hit target.
- This passive is also triggered from some unexpected critical hit sources:
  - Actions and consumables with hidden attack rolls against enemies in the effect radius can trigger it. Namely, [Horde Breaker](https://bg3.wiki/wiki/Horde_Breaker), [Ice Knife](https://bg3.wiki/wiki/Ice_Knife), and the elemental [arrows](https://bg3.wiki/wiki/Arrows) ([Acid](https://bg3.wiki/wiki/Arrow_of_Acid), [Fire](https://bg3.wiki/wiki/Arrow_of_Fire), [Ice](https://bg3.wiki/wiki/Arrow_of_Ice), [Lightning](https://bg3.wiki/wiki/Arrow_of_Lightning), and [Roaring Thunder](https://bg3.wiki/wiki/Arrow_of_Roaring_Thunder)). A single use of them can potentially trigger Mortal Reminder multiple times if there are multiple hidden critical hits rolled.

## Bugs

- Contrary to the description from the in-game tooltip, there is no requirement that a *creature* be the target of a critical hit. For example, when an object is struck on the ground, the [Diamondsbane](https://bg3.wiki/wiki/Diamondsbane) passive from an [adamantine](https://bg3.wiki/wiki/Adamantine) weapon triggers Mortal Reminder.
  - As Mortal Reminder triggers on each critical hit, and destructable objects can be dropped without using [action resources](https://bg3.wiki/wiki/Actions#Resources), this bug can be used to great effect by a character with [Extra Attack](https://bg3.wiki/wiki/Extra_Attack) and [items](https://bg3.wiki/wiki/List_of_sources_that_affect_Spell_Save_DC) which give bonuses to [Spell Save DC](https://bg3.wiki/wiki/Spell_Save_DC).
  - As [Battle Acuity](https://bg3.wiki/wiki/Battle_Acuity) also triggers on dealing weapon damage to objects, the [Helmet of Arcane Acuity](https://bg3.wiki/wiki/Helmet_of_Arcane_Acuity) pairs well with this feature.
- This feature ignores effects that grant either [Advantage](https://bg3.wiki/wiki/Advantage) or [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [saving throws](https://bg3.wiki/wiki/Saving_throws) against being [Frightened](https://bg3.wiki/wiki/Frightened), such as [Countercharm](https://bg3.wiki/wiki/Countercharm) or the [Shield of the Undevout](https://bg3.wiki/wiki/Shield_of_the_Undevout).
