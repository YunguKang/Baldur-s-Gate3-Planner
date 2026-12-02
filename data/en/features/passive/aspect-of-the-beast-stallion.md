---
id: aspect-of-the-beast-stallion
title_en: 'Aspect of the Beast: Stallion'
section: features/passive
source_url: https://bg3.wiki/wiki/Aspect_of_the_Beast:_Stallion
source_revision: 432089
source_lastmod: '2026-11-28T13:22:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Class features
- Passive features
uids:
- AspectOfTheBeast_Stallion
---

# Aspect of the Beast: Stallion

**Aspect of the Beast: Stallion** is a [Wildheart](https://bg3.wiki/wiki/Wildheart) Barbarian passive feature that infuses you with the steadfastness of a horse.

## Description

The Aspect of the Stallion creates safety in movement.

[Dashing](https://bg3.wiki/wiki/Dash) grants you [temporary hit points](https://bg3.wiki/wiki/Temporary_Hit_Points) equal to twice your Barbarian level.

Can only have temporary hit points from one source.

## Technical details

UID

`AspectOfTheBeast_Stallion`

Property flags: Highlighted

Stats functor context: `OnStatusApplied`

## Condition: Aspect of the Stallion

**[Aspect of the Stallion](https://bg3.wiki/wiki/Aspect_of_the_Stallion)**

- Gained `Barbarian Level` * 2 [temporary hit points](https://bg3.wiki/wiki/Temporary_Hit_Points).

## How to learn

Classes:

- Class level 6: [Wildheart](https://bg3.wiki/wiki/Wildheart)

## Notes

- You can not gain these [temporary hit points](https://bg3.wiki/wiki/Temporary_hit_points) through [Boots of Speed](https://bg3.wiki/wiki/Boots_of_Speed).

## Bugs

- If you have any remaining temporary hit points from a previous activation of this feature, Dashing will not replenish them back to twice your Barbarian level. You can only gain the temporary hit points again once you've lost *all* of them.
- Despite the tooltip warning, the condition which grants the temporary hit points does not use the "TEMPORARY_HP" `StackId` and thus may be active on a character in addition to other sources of temporary hit points. In this case, the character will receive the temporary hit points from the highest source, while any lower sources will be used to replenish any lost temporary hit points from the highest source.
