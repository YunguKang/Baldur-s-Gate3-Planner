---
id: godswill
title_en: Godswill
section: features/passive
source_url: https://bg3.wiki/wiki/Godswill
source_revision: 432602
source_lastmod: '2026-11-28T23:47:42Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_OfTheDevout_Amulet_Passive
---

# Godswill

**Godswill** is a passive feature that boots the user's ability to channel their god's power.

## Description

You gain an additional use of [Channel Divinity Charge](https://bg3.wiki/wiki/Channel_Divinity_Charge). Once used, it is restored upon taking a [Long Rest](https://bg3.wiki/wiki/Long_Rest).*[See: Bugs]*

## Technical details

UID

`MAG_OfTheDevout_Amulet_Passive`

Stats functor context: `AOnAttack`, `OnCast`

## How to learn

Granted by the equipment:

- [Amulet of the Devout](https://bg3.wiki/wiki/Amulet_of_the_Devout)

## Bugs

- Contrary to the in-game description, the additional [Channel Divinity Charge](https://bg3.wiki/wiki/Channel_Divinity_Charge) granted by Godswill restores on a [short rest](https://bg3.wiki/wiki/Short_rest). However if the extra charge is expended and the amulet is unequipped, the extra charge does not reappear if re-equipped before a [long rest](https://bg3.wiki/wiki/Long_rest); at this point it cannot be restored with a short rest.
- The additional Channel Divinity Charge does not incur the amulet's once-per-rest cooldown if spent on [Destructive Wrath](https://bg3.wiki/wiki/Destructive_Wrath), [Guided Strike](https://bg3.wiki/wiki/Guided_Strike), [Touch of Death](https://bg3.wiki/wiki/Touch_of_Death), or [War God's Blessing](https://bg3.wiki/wiki/War_God%27s_Blessing). If spent in this manner, simply unequipping and reequipping the amulet restores the Channel Divinity Charge.
