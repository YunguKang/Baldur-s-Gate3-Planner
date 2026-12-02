---
id: war-magic
title_en: War Magic
section: features/passive
source_url: https://bg3.wiki/wiki/War_Magic
source_revision: 433429
source_lastmod: '2026-11-28T13:22:32Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class features
- Passive features
uids:
- WarMagic
---

# War Magic

> For the passive feature only available to [githyanki](../../races/githyanki.md) NPCs, see [Githyanki War Magic](https://bg3.wiki/wiki/Githyanki_War_Magic).

**War Magic** is an [Eldritch Knight](../../classes/subclasses/eldritch-knight.md) Fighter passive feature. This allows the Fighter to make an attack after using a [Cantrip](../../spells/lists/list-of-cantrips.md) by using a [Bonus Action](../../core-rules/resources.md).

## Description

You have honed your body and magic for war. After you cast a cantrip, you can make a weapon attack using a [Bonus Action](../../core-rules/resources.md).

## Technical details

UID

`WarMagic`

Property flags: Highlighted

Stats functor context: `OnCast`, `OnStatusRemoved`

## How to learn

Classes:

- Class level 7: [Eldritch Knight](../../classes/subclasses/eldritch-knight.md)

## Notes

- War Magic activates only once per round. However, each time it activates, it allows a character up to two [Bonus Action](../../core-rules/resources.md) attacks if they have [multiple bonus actions](../../lists/list-of-sources-of-additional-resources.md) (e.g., [Fast Hands](fast-hands.md) or [Helmet of Grit](../../equipment/headwear/helmet-of-grit.md)). *Even if a character has three or more bonus actions, War Magic only allows for two attacks to be made.*
- The bonus action attack can be any attack that normally works with [Extra Attack](extra-attack.md), such as a [Throw](../actions/throw.md) or [Booming Blade](../../spells/level-0/booming-blade.md).
- The bonus action attack does not activate Extra Attack.
- War Magic only triggers when casting a cantrip which costs an [Action](../../core-rules/resources.md).
  - It does not trigger on [Bonus Action](../../core-rules/resources.md) cantrips like [Shillelagh](../../spells/level-0/shillelagh.md) or [Sorrowful Lash](../../spells/level-0/sorrowful-lash.md).
  - It does trigger when casting Booming Blade, but only if it is an initial attack; if Booming Blade is cast with Extra Attack, War Magic does not trigger.
  - It triggers on certain weapon actions classified as cantrips, namely [Hellflame Cleave](../../spells/level-0/hellflame-cleave.md) and [Moonmote](../../spells/level-0/moonmote.md).
