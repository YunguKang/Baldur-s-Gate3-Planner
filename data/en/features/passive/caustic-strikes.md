---
id: caustic-strikes
title_en: Caustic Strikes
section: features/passive
source_url: https://bg3.wiki/wiki/Caustic_Strikes
source_revision: 432157
source_lastmod: '2026-11-28T13:23:09Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Passive features
uids:
- HAV_Phasm_ParalizingAttacks
---

# Caustic Strikes

**Caustic Strikes** is a feature available to the [Strange Ox](https://bg3.wiki/wiki/Strange_Ox) in [Tactician](https://bg3.wiki/wiki/Tactician) difficulty and above. It significantly increases the power of its melee attacks.

## Description

This creature's attack deals additional 4d8 [Acid](https://bg3.wiki/wiki/Acid) damage and may inflict [Paralysed](https://bg3.wiki/wiki/Paralysed).

## Technical details

UID

`HAV_Phasm_ParalizingAttacks`

Property flags: Highlighted

Stats functor context: `OnAttack`

## Condition: Paralysed

**[Paralysed](https://bg3.wiki/wiki/Paralysed)**

Duration: 1 turn

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 15)

- Affected entity can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction).
- Attacks against the entity are always [critical hits](https://bg3.wiki/wiki/Critical_hit) if the attacker is within 3 m (10 ft).
- Attack rolls against the entity have [Advantage](https://bg3.wiki/wiki/Advantage).
- Affected entity automatically fails all [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).

## How to learn

Used by creatures:

- [Strange Ox](https://bg3.wiki/wiki/Strange_Ox)

## Notes

- This feature still applies when the Strange Ox is one of its alternate forms such as [Alternate Form: Dire Wolf](https://bg3.wiki/wiki/Alternate_Form:_Dire_Wolf).

## Bugs

- This feature triggers even on a miss, dealing damage and potentially [Paralysing](https://bg3.wiki/wiki/Paralysed) the target.
