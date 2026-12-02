---
id: helms-protection
title_en: Helm's Protection
section: features/passive
source_url: https://bg3.wiki/wiki/Helm's_Protection
source_revision: 432641
source_lastmod: '2026-11-28T13:26:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- DEN_HellridersPride_Passive
---

# Helm's Protection

**Helm's Protection** is a passive feature that protects the user's targets after healing them.

## Description

When you heal another creature, it gains [Resistance](https://bg3.wiki/wiki/Resistance) to [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning), [Piercing](https://bg3.wiki/wiki/Piercing), and [Slashing](https://bg3.wiki/wiki/Slashing) damage dealt by weapon attacks *[See: Bugs]* for 2 turns.

## Technical details

UID

`DEN_HellridersPride_Passive`

Stats functor context: `OnHeal`

## Condition: Blade Ward

**[Blade Ward](https://bg3.wiki/wiki/Blade_Ward_(condition))**

Duration: 2 turns

- Has [Resistance](https://bg3.wiki/wiki/Damage_Types#Resistance) against [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning), [Piercing](https://bg3.wiki/wiki/Piercing), and [Slashing](https://bg3.wiki/wiki/Slashing) damage.

## How to learn

Granted by the equipment:

- [Hellrider's Pride](https://bg3.wiki/wiki/Hellrider%27s_Pride)

## Notes

- Helm's Protection applies [Blade Ward](https://bg3.wiki/wiki/Blade_Ward) to anyone the wearer heals (except themselves) for 2 turns. It does not stack with or extend the duration of any pre-existing Blade Ward (including its own effect).

## Bugs

- Despite what the in-game description says, the [resistance](https://bg3.wiki/wiki/Resistance) applied by Helm's Protection comes from a normal [Blade Ward](https://bg3.wiki/wiki/Blade_Ward), and applies to any source of [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning), [Piercing](https://bg3.wiki/wiki/Piercing), and [Slashing](https://bg3.wiki/wiki/Slashing) damage, not just damage from weapons.
