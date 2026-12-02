---
id: curving-shot
title_en: Curving Shot
section: features/passive
source_url: https://bg3.wiki/wiki/Curving_Shot
source_revision: 432219
source_lastmod: '2026-11-28T13:27:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Class features
- Passive features
- Reactions
- Patch 8 content
uids:
- CurvingShot
- Interrupt_CurvingShot
---

# Curving Shot

**Curving Shot** is an [Arcane Archer](https://bg3.wiki/wiki/Arcane_Archer) fighter passive feature/reaction that allows the fighter to redirect a missed ranged weapon attack towards another nearby enemy.

## Description

When you miss with any magical ranged attack, use a [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) to attack the next closest target with the same attack.

## Technical details

UID

`CurvingShot`

Property flags: Highlighted

## Reaction: Curving Shot

Curving Shot (Bonus Action)

Use a [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) to attack the next closest target with the same attack.

- Targets: Closest enemy to initial target
- Recharge: Per turn
- Ask
- UID `Interrupt_CurvingShot`

## How to learn

Classes:

- Class level 7: [Arcane Archer](https://bg3.wiki/wiki/Arcane_Archer)

## Notes

- Despite not stating such on any tooltip, Curving Shot is only usable once per turn due to it requiring and expending a hidden resource.
- It is not possible to choose the target of the redirected attack. It selects whichever enemy is closest to the original target.
- If there is not a clear path between the original and redirected targets, the projectile may collide with terrain and be wasted.
- This feature works with a hardcoded selection of special ranged weapon attacks[1], including Arcane Shots. The full list is as follows:
  - Normal ranged attacks, but not offhand attacks
  - All Arcane Shots
  - All [magic arrows](https://bg3.wiki/wiki/Arrows) except [Arrow of Many Targets](https://bg3.wiki/wiki/Arrow_of_Many_Targets), [Arrow of Salving](https://bg3.wiki/wiki/Arrow_of_Salving), and [Arrow of Transposition](https://bg3.wiki/wiki/Arrow_of_Transposition).
  - The basic ranged weapon actions [Hamstring Shot](https://bg3.wiki/wiki/Hamstring_Shot), [Piercing Shot](https://bg3.wiki/wiki/Piercing_Shot), and [Mobile Shot](https://bg3.wiki/wiki/Mobile_Shot)
  - The [College of Swords](https://bg3.wiki/wiki/College_of_Swords) flourishes [Defensive Flourish (Ranged)](https://bg3.wiki/wiki/Defensive_Flourish_(Ranged)), [Mobile Flourish (Ranged)](https://bg3.wiki/wiki/Mobile_Flourish_(Ranged)), [Slashing Flourish (Ranged)](https://bg3.wiki/wiki/Slashing_Flourish_(Ranged))
  - The ranger special attacks [Horde Breaker (Ranged)](https://bg3.wiki/wiki/Horde_Breaker_(Ranged)) and [Dread Ambusher (Ranged)](https://bg3.wiki/wiki/Dread_Ambusher_(Ranged))
  - The spells [Ensnaring Strike (Ranged)](https://bg3.wiki/wiki/Ensnaring_Strike_(Ranged)) (when cast at levels 1, 2, or 3) and [Branding Smite](https://bg3.wiki/wiki/Branding_Smite) (when cast at level 2 or through [Zariel tiefling](https://bg3.wiki/wiki/Tiefling#Zariel_tiefling)'s racial ability)
  - [Sneak Attack (Ranged)](https://bg3.wiki/wiki/Sneak_Attack_(Ranged))
  - The special weapon actions [Bolt of Celestial Light](https://bg3.wiki/wiki/Bolt_of_Celestial_Light) and [Illuminating Shot](https://bg3.wiki/wiki/Illuminating_Shot)
  - The inaccessible weapon actions [Headcrack](https://bg3.wiki/wiki/Headcrack) and [Pin Down](https://bg3.wiki/wiki/Pin_Down)
- Any other attack action not listed does not work with Curving Shot. This includes offhand attacks, special weapon actions like [Blinding Shot](https://bg3.wiki/wiki/Blinding_Shot), and any Battlemaster combat manoeuvres (which can be acquired as an Arcane Archer with the [Martial Adept](https://bg3.wiki/wiki/Martial_Adept) feat).
- If all nearby enemies are [incapacitated](https://bg3.wiki/wiki/SG_Incapacitated) and the primary target is missed, Curving Shot does not trigger. This is because, `SG_Incapacitated` is excluded from the `HasEnemyWithinRange()` function check. This is not a bug, but a deliberate check.
  - If at least one nearby enemy is not incapacitated and the primary target is missed, Curving Shot does trigger.

## References

1. ↑ These are defined by the `IsCurvingShot()` function in `Mods/Shared/Scripts/thoth/helpers/CommonConditions.khn`.
