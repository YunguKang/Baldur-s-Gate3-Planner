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

**Curving Shot** is an [Arcane Archer](../../classes/subclasses/arcane-archer.md) fighter passive feature/reaction that allows the fighter to redirect a missed ranged weapon attack towards another nearby enemy.

## Description

When you miss with any magical ranged attack, use a [Bonus Action](../../core-rules/resources.md) to attack the next closest target with the same attack.

## Technical details

UID

`CurvingShot`

Property flags: Highlighted

## Reaction: Curving Shot

Curving Shot (Bonus Action)

Use a [Bonus Action](../../core-rules/resources.md) to attack the next closest target with the same attack.

- Targets: Closest enemy to initial target
- Recharge: Per turn
- Ask
- UID `Interrupt_CurvingShot`

## How to learn

Classes:

- Class level 7: [Arcane Archer](../../classes/subclasses/arcane-archer.md)

## Notes

- Despite not stating such on any tooltip, Curving Shot is only usable once per turn due to it requiring and expending a hidden resource.
- It is not possible to choose the target of the redirected attack. It selects whichever enemy is closest to the original target.
- If there is not a clear path between the original and redirected targets, the projectile may collide with terrain and be wasted.
- This feature works with a hardcoded selection of special ranged weapon attacks[1], including Arcane Shots. The full list is as follows:
  - Normal ranged attacks, but not offhand attacks
  - All Arcane Shots
  - All [magic arrows](../../items/consumables/arrows.md) except [Arrow of Many Targets](https://bg3.wiki/wiki/Arrow_of_Many_Targets), [Arrow of Salving](../../items/consumables/arrow-of-salving.md), and [Arrow of Transposition](https://bg3.wiki/wiki/Arrow_of_Transposition).
  - The basic ranged weapon actions [Hamstring Shot](../actions/hamstring-shot.md), [Piercing Shot](../actions/piercing-shot.md), and [Mobile Shot](../actions/mobile-shot.md)
  - The [College of Swords](../../classes/subclasses/college-of-swords.md) flourishes [Defensive Flourish (Ranged)](../actions/defensive-flourish-ranged.md), [Mobile Flourish (Ranged)](../actions/mobile-flourish-ranged.md), [Slashing Flourish (Ranged)](../actions/slashing-flourish-ranged.md)
  - The ranger special attacks [Horde Breaker (Ranged)](https://bg3.wiki/wiki/Horde_Breaker_(Ranged)) and [Dread Ambusher (Ranged)](../actions/dread-ambusher-ranged.md)
  - The spells [Ensnaring Strike (Ranged)](../../spells/level-1/ensnaring-strike-ranged.md) (when cast at levels 1, 2, or 3) and [Branding Smite](../../spells/level-2/branding-smite.md) (when cast at level 2 or through [Zariel tiefling](../../races/tiefling.md)'s racial ability)
  - [Sneak Attack (Ranged)](../actions/sneak-attack-ranged.md)
  - The special weapon actions [Bolt of Celestial Light](../actions/bolt-of-celestial-light.md) and [Illuminating Shot](../actions/illuminating-shot.md)
  - The inaccessible weapon actions [Headcrack](../actions/headcrack.md) and [Pin Down](https://bg3.wiki/wiki/Pin_Down)
- Any other attack action not listed does not work with Curving Shot. This includes offhand attacks, special weapon actions like [Blinding Shot](../actions/blinding-shot.md), and any Battlemaster combat manoeuvres (which can be acquired as an Arcane Archer with the [Martial Adept](martial-adept.md) feat).
- If all nearby enemies are [incapacitated](../../conditions/technical/incapacitated-status-group.md) and the primary target is missed, Curving Shot does not trigger. This is because, `SG_Incapacitated` is excluded from the `HasEnemyWithinRange()` function check. This is not a bug, but a deliberate check.
  - If at least one nearby enemy is not incapacitated and the primary target is missed, Curving Shot does trigger.

## References

1. ↑ These are defined by the `IsCurvingShot()` function in `Mods/Shared/Scripts/thoth/helpers/CommonConditions.khn`.
