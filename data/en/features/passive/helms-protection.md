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

When you heal another creature, it gains [Resistance](../../core-rules/resistances.md) to [Bludgeoning](../../core-rules/damage-types/bludgeoning.md), [Piercing](../../core-rules/damage-types/piercing.md), and [Slashing](../../core-rules/damage-types/slashing.md) damage dealt by weapon attacks *[See: Bugs]* for 2 turns.

## Technical details

UID

`DEN_HellridersPride_Passive`

Stats functor context: `OnHeal`

## Condition: Blade Ward

**[Blade Ward](../../conditions/blade-ward-condition.md)**

Duration: 2 turns

- Has [Resistance](../../core-rules/damage.md) against [Bludgeoning](../../core-rules/damage-types/bludgeoning.md), [Piercing](../../core-rules/damage-types/piercing.md), and [Slashing](../../core-rules/damage-types/slashing.md) damage.

## How to learn

Granted by the equipment:

- [Hellrider's Pride](../../equipment/handwear/hellriders-pride.md)

## Notes

- Helm's Protection applies [Blade Ward](../../spells/level-0/blade-ward.md) to anyone the wearer heals (except themselves) for 2 turns. It does not stack with or extend the duration of any pre-existing Blade Ward (including its own effect).

## Bugs

- Despite what the in-game description says, the [resistance](../../core-rules/resistances.md) applied by Helm's Protection comes from a normal [Blade Ward](../../spells/level-0/blade-ward.md), and applies to any source of [Bludgeoning](../../core-rules/damage-types/bludgeoning.md), [Piercing](../../core-rules/damage-types/piercing.md), and [Slashing](../../core-rules/damage-types/slashing.md) damage, not just damage from weapons.
