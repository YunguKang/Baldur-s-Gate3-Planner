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

**Mortal Reminder** is a passive feature unique to [The Great Old One](../../classes/subclasses/the-great-old-one.md) Warlock subclass that [Frightens](../../conditions/frightened.md) creatures upon a critical hit.

## Description

When you land a [Critical Hit](../../core-rules/critical-hit.md) against a creature,*[See: Bugs]* that creature and any nearby enemies must succeed a [Wisdom](../../core-rules/abilities/wisdom.md) [Saving Throw](../../core-rules/saving-throws.md) or become [Frightened](../../conditions/frightened.md) until the end of their next turn.

## Technical details

UID

`ClarifiedMortality`

Property flags: Highlighted

Stats functor context: `OnAttack`

## Condition: Frightened (Mortal Reminder)

**[Frightened](../../conditions/frightened-mortal-reminder.md)**

Duration: 1 turn

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md)

- Cannot move. Frightened entities also have [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md).

## How to learn

Classes:

- Class level 1: [The Great Old One](../../classes/subclasses/the-great-old-one.md)

Used by creatures:

- [Cursed Imp](../../creatures/cursed-imp.md), [Kree Derryck](../../creatures/kree-derryck.md)

## Notes

- The Wisdom save DC uses the [spellcasting ability modifier](https://bg3.wiki/wiki/Item_spellcasting_ability) of the last class the attacker took a first level in. This may not be Charisma if they multiclassed from warlock to another class.
- The Wisdom saving throw for Mortal Reminder applies to all enemies within a 3 m (10 ft) radius of the critically hit target.
- This passive is also triggered from some unexpected critical hit sources:
  - Actions and consumables with hidden attack rolls against enemies in the effect radius can trigger it. Namely, [Horde Breaker](horde-breaker.md), [Ice Knife](../../spells/level-1/ice-knife.md), and the elemental [arrows](../../items/consumables/arrows.md) ([Acid](../../items/consumables/arrow-of-acid.md), [Fire](../../items/consumables/arrow-of-fire.md), [Ice](../../items/consumables/arrow-of-ice.md), [Lightning](../../items/consumables/arrow-of-lightning.md), and [Roaring Thunder](../../items/consumables/arrow-of-roaring-thunder.md)). A single use of them can potentially trigger Mortal Reminder multiple times if there are multiple hidden critical hits rolled.

## Bugs

- Contrary to the description from the in-game tooltip, there is no requirement that a *creature* be the target of a critical hit. For example, when an object is struck on the ground, the [Diamondsbane](diamondsbane.md) passive from an [adamantine](../../disambiguation/adamantine.md) weapon triggers Mortal Reminder.
  - As Mortal Reminder triggers on each critical hit, and destructable objects can be dropped without using [action resources](../../core-rules/actions.md), this bug can be used to great effect by a character with [Extra Attack](extra-attack.md) and [items](../../lists/list-of-sources-that-affect-spell-save-dc.md) which give bonuses to [Spell Save DC](../../core-rules/dice-rolls.md).
  - As [Battle Acuity](battle-acuity.md) also triggers on dealing weapon damage to objects, the [Helmet of Arcane Acuity](../../equipment/headwear/helmet-of-arcane-acuity.md) pairs well with this feature.
- This feature ignores effects that grant either [Advantage](../../core-rules/advantage.md) or [Disadvantage](../../core-rules/advantage.md) on [saving throws](../../core-rules/saving-throws.md) against being [Frightened](../../conditions/frightened.md), such as [Countercharm](../actions/countercharm.md) or the [Shield of the Undevout](../../equipment/shields/shield-of-the-undevout.md).
