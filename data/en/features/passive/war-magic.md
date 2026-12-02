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

> For the passive feature only available to [githyanki](https://bg3.wiki/wiki/Githyanki) NPCs, see [Githyanki War Magic](https://bg3.wiki/wiki/Githyanki_War_Magic).

**War Magic** is an [Eldritch Knight](https://bg3.wiki/wiki/Eldritch_Knight) Fighter passive feature. This allows the Fighter to make an attack after using a [Cantrip](https://bg3.wiki/wiki/Cantrip) by using a [Bonus Action](https://bg3.wiki/wiki/Bonus_Action).

## Description

You have honed your body and magic for war. After you cast a cantrip, you can make a weapon attack using a [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action).

## Technical details

UID

`WarMagic`

Property flags: Highlighted

Stats functor context: `OnCast`, `OnStatusRemoved`

## How to learn

Classes:

- Class level 7: [Eldritch Knight](https://bg3.wiki/wiki/Eldritch_Knight)

## Notes

- War Magic activates only once per round. However, each time it activates, it allows a character up to two [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) attacks if they have [multiple bonus actions](https://bg3.wiki/wiki/List_of_sources_of_additional_resources#Bonus_actions) (e.g., [Fast Hands](https://bg3.wiki/wiki/Fast_Hands) or [Helmet of Grit](https://bg3.wiki/wiki/Helmet_of_Grit)). *Even if a character has three or more bonus actions, War Magic only allows for two attacks to be made.*
- The bonus action attack can be any attack that normally works with [Extra Attack](https://bg3.wiki/wiki/Extra_Attack), such as a [Throw](https://bg3.wiki/wiki/Throw) or [Booming Blade](https://bg3.wiki/wiki/Booming_Blade).
- The bonus action attack does not activate Extra Attack.
- War Magic only triggers when casting a cantrip which costs an [Action](https://bg3.wiki/wiki/Resources#Action).
  - It does not trigger on [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) cantrips like [Shillelagh](https://bg3.wiki/wiki/Shillelagh) or [Sorrowful Lash](https://bg3.wiki/wiki/Sorrowful_Lash).
  - It does trigger when casting Booming Blade, but only if it is an initial attack; if Booming Blade is cast with Extra Attack, War Magic does not trigger.
  - It triggers on certain weapon actions classified as cantrips, namely [Hellflame Cleave](https://bg3.wiki/wiki/Hellflame_Cleave) and [Moonmote](https://bg3.wiki/wiki/Moonmote).
