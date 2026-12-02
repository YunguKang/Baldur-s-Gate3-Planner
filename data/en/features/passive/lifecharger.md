---
id: lifecharger
title_en: Lifecharger
section: features/passive
source_url: https://bg3.wiki/wiki/Lifecharger
source_revision: 432789
source_lastmod: '2026-11-28T13:24:35Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_ChargedLightning_TempHP_Helmet_Passive
---

# Lifecharger

**Lifecharger** is a passive feature that gives you a bit of extra durability.

## Description

When the wearer gains [Lightning Charges](https://bg3.wiki/wiki/Lightning_Charges), they also gain 3 [Temporary Hit Points](https://bg3.wiki/wiki/Temporary_Hit_Points). The temporary hit points disappear if the wearer runs out of Lightning Charges.

Can only have temporary hit points from one source.

## Technical details

UID

`MAG_ChargedLightning_TempHP_Helmet_Passive`

Stats functor context: `OnStatusApplied`, `OnStatusRemoved`

## Condition: Temporary Hit Points (3)

**[Temporary Hit Points](https://bg3.wiki/wiki/Temporary_Hit_Points_(3))**

- Kept from death's door by a brief magical boost. Gained 3 [temporary hit points](https://bg3.wiki/wiki/Temporary_Hit_Points).

## How to learn

Granted by the equipment:

- [The Lifebringer](https://bg3.wiki/wiki/The_Lifebringer)

## Bugs

- Despite the tooltip warning, the condition which grants the temporary hit points does not use the "TEMPORARY_HP" `StackId` and thus may be active on a character in addition to other sources of temporary hit points. In this case, the character will receive the temporary hit points from the highest source, while any lower sources will be used to replenish any lost temporary hit points from the highest source.
