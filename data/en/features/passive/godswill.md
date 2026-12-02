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

You gain an additional use of [Channel Divinity Charge](../other/channel-divinity-charge.md). Once used, it is restored upon taking a [Long Rest](../../core-rules/resting.md).*[See: Bugs]*

## Technical details

UID

`MAG_OfTheDevout_Amulet_Passive`

Stats functor context: `AOnAttack`, `OnCast`

## How to learn

Granted by the equipment:

- [Amulet of the Devout](../../equipment/amulets/amulet-of-the-devout.md)

## Bugs

- Contrary to the in-game description, the additional [Channel Divinity Charge](../other/channel-divinity-charge.md) granted by Godswill restores on a [short rest](../../core-rules/resting.md). However if the extra charge is expended and the amulet is unequipped, the extra charge does not reappear if re-equipped before a [long rest](../../core-rules/resting.md); at this point it cannot be restored with a short rest.
- The additional Channel Divinity Charge does not incur the amulet's once-per-rest cooldown if spent on [Destructive Wrath](destructive-wrath.md), [Guided Strike](../actions/guided-strike.md), [Touch of Death](https://bg3.wiki/wiki/Touch_of_Death), or [War God's Blessing](https://bg3.wiki/wiki/War_God's_Blessing). If spent in this manner, simply unequipping and reequipping the amulet restores the Channel Divinity Charge.
