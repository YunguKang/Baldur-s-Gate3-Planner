---
id: shocking-sting
title_en: Shocking Sting
section: features/passive
source_url: https://bg3.wiki/wiki/Shocking_Sting
source_revision: 433135
source_lastmod: '2026-11-28T13:23:45Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Kuotoa_Lightning_Spear_Passive
---

# Shocking Sting

**Shocking Sting** is a passive feature that lets the weapon shock your target.

## Description

On a hit, possibly [Shock](../../conditions/shocking-grasp-condition.md)*[See: Bugs]* your target.

## Technical details

UID

`MAG_Kuotoa_Lightning_Spear_Passive`

Stats functor context: `OnDamage`

## Condition: Shocking Grasp

**[Shocking Grasp](../../conditions/shocking-grasp-condition.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 13)

- Cannot take [Reactions](../../core-rules/reactions.md).

## How to learn

Granted by the weapons:

- [Lightning Jabber](../../equipment/weapons/lightning-jabber.md)

Used by creatures:

- [Cursed Kuo-Toa Chief](https://bg3.wiki/wiki/Cursed_Kuo-Toa_Chief)

## Bugs

- The in-game tooltip for Shocking Sting says it has chance to apply [Shocked](../../conditions/shocked.md), but the condition actually applied is the similar but less potent [Shocking Grasp](../../conditions/shocking-grasp-condition.md).
- There is a saving throw for the Shocking Grasp condition, but the combat log does not show it.

## Brief preview

Applies [Shocking Grasp](../../conditions/shocking-grasp-condition.md) on a hit.
