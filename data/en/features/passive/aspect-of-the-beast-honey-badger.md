---
id: aspect-of-the-beast-honey-badger
title_en: 'Aspect of the Beast: Honey Badger'
section: features/passive
source_url: https://bg3.wiki/wiki/Aspect_of_the_Beast:_Honey_Badger
source_revision: 432088
source_lastmod: '2026-11-28T13:22:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Class features
- Passive features
- Toggleable passive features
uids:
- AspectOfTheBeast_HoneyBadger
properties:
  _: Toggleable
---

# Aspect of the Beast: Honey Badger

**Aspect of the Beast: Honey Badger** is a [Wildheart](../../classes/subclasses/wildheart.md) Barbarian toggleable passive feature that infuses you with the resilience of a honey badger.

## Description

If you're [Poisoned](../../conditions/poisoned.md), [Frightened](../../conditions/frightened.md), or [Charmed](../../conditions/charmed.md) at the start of your turn, you have a 50% chance to begin [Raging](../actions/rage.md) without expending a Rage Charge.

## Properties

- **Details**

- Toggleable

## Technical details

UID

`AspectOfTheBeast_HoneyBadger`

Property flags: Highlighted, IsToggled, ToggledDefaultAddToHotbar, ToggledDefaultOn

Stats functor context: `OnTurn`

## How to learn

Classes:

- Class level 6: [Wildheart](../../classes/subclasses/wildheart.md)

## Notes

- This passive only works with the conditions [Poisoned](../../conditions/poisoned.md), [Frightened](../../conditions/frightened.md), or [Charmed](../../conditions/charmed.md) rather than the corresponding condition classes of the same names: [Poisoned](../../conditions/technical/poisoned-status-group.md), [Frightened](../../conditions/technical/frightened-status-group.md), and [Charmed](../../conditions/technical/charmed-status-group.md). This means this passive is more restrictive than it might appear since it does not work with many similar effects in those condition classes such as [Simple Toxin](https://bg3.wiki/wiki/Simple_Toxin_(condition)), [Fearful](../../conditions/fearful.md), or [Hypnotised](https://bg3.wiki/wiki/Hypnotised).
- Having several of these status effects will not result in additional rolls to activate Rage. Only one roll can be made per turn, regardless of the number of applicable conditions currently active.
- The player can intentionally acquire these conditions to trigger a free [Rage](../../conditions/rage-condition.md). Easiest way is by eating rotten food, like the abudants [Rotten Mushroom](https://bg3.wiki/wiki/Rotten_Mushroom) and [Rotten Chicken Eggs](https://bg3.wiki/wiki/Rotten_Chicken_Eggs), followed by an [Antidote](../../items/consumables/antidote.md) right after.

## Bugs

- This passive has a 55% chance to trigger, not a 50% chance as stated.
- This passive does not check if the player is in combat, so it can activate [Rage](../../conditions/rage-condition.md) if the player explicitly activates turn-based mode outside combat.
