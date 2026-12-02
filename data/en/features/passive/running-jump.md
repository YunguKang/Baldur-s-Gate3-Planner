---
id: running-jump
title_en: Running Jump
section: features/passive
source_url: https://bg3.wiki/wiki/Running_Jump
source_revision: 433061
source_lastmod: '2026-11-28T13:26:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Mobility_JumpOnDash_Passive
---

# Running Jump

**Running Jump** is a passive feature that lets the user jump for free after they dash.

## Description

Once per turn, after the wearer [Dashes](https://bg3.wiki/wiki/Dash) or takes a similar action, they can [Jump](https://bg3.wiki/wiki/Jump_(Running)) without using a [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action).

## Technical details

UID

`MAG_Mobility_JumpOnDash_Passive`

Stats functor context: `OnCast`

## Grants:

- [Jump (Running)](https://bg3.wiki/wiki/Jump_(Running))

## How to learn

Granted by the equipment:

- [Fleetfingers](https://bg3.wiki/wiki/Fleetfingers)

## Notes

- Running Jump requires the wearer to be in combat to activate.

## Bugs

- Due to a conditional requirement check bug, [Jump (Running)](https://bg3.wiki/wiki/Jump_(Running)) may appear to be usable on the character's hotbar (and is even selectable) on the next turn immediately following a turn on which it was used, but it cannot actually be used again until the character uses a [Dash](https://bg3.wiki/wiki/Dash) action.
