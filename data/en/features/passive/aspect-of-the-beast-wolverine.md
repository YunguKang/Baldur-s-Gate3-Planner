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

**Aspect of the Beast: Wolverine** is a [Wildheart](https://bg3.wiki/wiki/Wildheart) Barbarian passive feature that infuses you with the relentlessness of a wolverine.

## Description

The Aspect of the Wolverine grants you the tools to relentlessly pursue your prey.

When you attack a [Bleeding](https://bg3.wiki/wiki/Bleeding) or [Poisoned](https://bg3.wiki/wiki/Poisoned) target, you also [Maim](https://bg3.wiki/wiki/Maimed) it for 1 turn

## Technical details

UID

`AspectOfTheBeast_Wolverine`

Property flags: Highlighted

Stats functor context: `OnAttack`

## Condition: Maimed

**[Maimed](https://bg3.wiki/wiki/Maimed)**

Duration: 1 turn

- The affected creature's [Movement Speed](https://bg3.wiki/wiki/Movement_Speed) is reduced to 0.
- The affected creature has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on Dexterity [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- The condition is removed by healing.

## How to learn

Classes:

- Class level 6: [Wildheart](https://bg3.wiki/wiki/Wildheart)

Used by creatures:

- [Shiv Dahlia](https://bg3.wiki/wiki/Shiv_Dahlia)

## Notes

- Maimed is still applied even on a miss.

## Bugs

- This passive lacks the conditional check that would limit its function to actual [attacks](https://bg3.wiki/wiki/Attacks) (e.g. actions that use an attack roll). As such, it will trigger on *any* action or effect that targets a creature. If the Barbarian themselves is [Bleeding](https://bg3.wiki/wiki/Bleeding) or [Poisoned](https://bg3.wiki/wiki/Poisoned), self-affecting actions such as [Dash](https://bg3.wiki/wiki/Dash) and [Aspect of the Beast: Honey Badger](https://bg3.wiki/wiki/Aspect_of_the_Beast:_Honey_Badger) will apply the [Maimed](https://bg3.wiki/wiki/Maimed) condition to them.
