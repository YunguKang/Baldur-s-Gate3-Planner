---
id: aegis-palms
title_en: Aegis Palms
section: features/passive
source_url: https://bg3.wiki/wiki/Aegis_Palms
source_revision: 432048
source_lastmod: '2026-11-28T13:25:12Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Revivify_Gloves_Passive
---

# Aegis Palms

**Aegis Palms** is a passive feature that protects creatures you heal or revive.

## Description

When you heal a creature, it gains the effect of [Blade Ward](https://bg3.wiki/wiki/Blade_Ward). When you [Revive](https://bg3.wiki/wiki/Revivify) a creature it gains the effect of [Death Ward](https://bg3.wiki/wiki/Death_Ward).

## Technical details

UID

`MAG_Revivify_Gloves_Passive`

Stats functor context: `OnAttack`, `OnHeal`

## Condition: Blade Ward

**[Blade Ward](https://bg3.wiki/wiki/Blade_Ward_(condition))**

Duration: 2 turns

- Has [Resistance](https://bg3.wiki/wiki/Damage_Types#Resistance) against [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning), [Piercing](https://bg3.wiki/wiki/Piercing), and [Slashing](https://bg3.wiki/wiki/Slashing) damage.

## Condition: Death Ward

**[Death Ward](https://bg3.wiki/wiki/Death_Ward_(condition))**

Duration: 2 turns

- The next time damage would reduce the affected entity to 0 [Hit Points](https://bg3.wiki/wiki/Hit_Points), it remains conscious with 1 Hit Point left.

## How to learn

Granted by the equipment:

- [The Reviving Hands](https://bg3.wiki/wiki/The_Reviving_Hands)

## Notes

- Unlike [Helm's Protection](https://bg3.wiki/wiki/Helm%27s_Protection) on [Hellrider's Pride](https://bg3.wiki/wiki/Hellrider%27s_Pride), the Aegis Palms *does* apply [Blade Ward](https://bg3.wiki/wiki/Blade_Ward) if the caster heals themselves.

## Bugs

- Aegis Palms does not apply Death Ward when Revivify is cast on an already dead ally. Casting it on an ally who is downed, but not yet dead, does apply Death Ward.
- The version of [Death Ward](https://bg3.wiki/wiki/Death_Ward) granted by Aegis Palms uniquely is not lost upon being triggered. There is no limit to the number of times it can be triggered during its 2 turn duration.
