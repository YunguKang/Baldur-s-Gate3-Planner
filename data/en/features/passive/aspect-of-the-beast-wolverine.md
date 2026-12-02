---
id: aspect-of-the-beast-wolverine
title_en: 'Aspect of the Beast: Wolverine'
section: features/passive
source_url: https://bg3.wiki/wiki/Aspect_of_the_Beast:_Wolverine
source_revision: 432092
source_lastmod: '2026-11-28T13:22:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Class features
- Passive features
uids:
- AspectOfTheBeast_Wolverine
---

# Aspect of the Beast: Wolverine

**Aspect of the Beast: Wolverine** is a [Wildheart](../../classes/subclasses/wildheart.md) Barbarian passive feature that infuses you with the relentlessness of a wolverine.

## Description

The Aspect of the Wolverine grants you the tools to relentlessly pursue your prey.

When you attack a [Bleeding](../../conditions/bleeding.md) or [Poisoned](../../conditions/poisoned.md) target, you also [Maim](../../conditions/maimed.md) it for 1 turn

## Technical details

UID

`AspectOfTheBeast_Wolverine`

Property flags: Highlighted

Stats functor context: `OnAttack`

## Condition: Maimed

**[Maimed](../../conditions/maimed.md)**

Duration: 1 turn

- The affected creature's [Movement Speed](../../core-rules/resources.md) is reduced to 0.
- The affected creature has [Disadvantage](../../core-rules/advantage.md) on Dexterity [Saving Throws](../../core-rules/saving-throws.md).
- The condition is removed by healing.

## How to learn

Classes:

- Class level 6: [Wildheart](../../classes/subclasses/wildheart.md)

Used by creatures:

- [Shiv Dahlia](https://bg3.wiki/wiki/Shiv_Dahlia)

## Notes

- Maimed is still applied even on a miss.

## Bugs

- This passive lacks the conditional check that would limit its function to actual [attacks](../../core-rules/attacks.md) (e.g. actions that use an attack roll). As such, it will trigger on *any* action or effect that targets a creature. If the Barbarian themselves is [Bleeding](../../conditions/bleeding.md) or [Poisoned](../../conditions/poisoned.md), self-affecting actions such as [Dash](../actions/dash.md) and [Aspect of the Beast: Honey Badger](aspect-of-the-beast-honey-badger.md) will apply the [Maimed](../../conditions/maimed.md) condition to them.
