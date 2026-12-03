---
id: skittish
title_en: Skittish
section: features/passive
source_url: https://bg3.wiki/wiki/Skittish
source_revision: 433144
source_lastmod: '2026-11-28T13:22:46Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive features
uids:
- FOR_OwlBearCubs_EasilyFrighten_Passive
---

# Skittish

**Skittish** is a passive feature of [Owlbear Cubs](../../creatures/owlbear-cub.md) that lets them flee for 2 turns when badly injured

## Description

Will flee for 2 turns when badly hurt.

## Technical details

UID

`FOR_OwlBearCubs_EasilyFrighten_Passive`

Stats functor context: `OnDamaged`

## Condition: Frightened

**[Frightened](../../conditions/frightened.md)**

Duration: 2 turns

- Cannot move. Frightened entities also have [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md).

## How to learn

Used by creatures:

- [Armoured Owlbear](../../creatures/armoured-owlbear.md), [Owlbear Cub](../../creatures/owlbear-cub.md)

## Notes

- This effect will trigger when the Owlbear Cub has less than 13 hit points.
