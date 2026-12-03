---
id: concussion-grenade
title_en: Concussion Grenade
section: items/consumables
source_url: https://bg3.wiki/wiki/Concussion_Grenade
source_revision: 417229
source_lastmod: '2026-11-26T19:44:33Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Grenades
- Common items
- Sources of Thunder damage
uids:
- PUZ_Trap_Gortash_GrenadeInstantiator_Grenade
- 98f2cb6a-e268-4f99-aac3-62edabd8774c
- WYR_Gortash_Grenade
---

# Concussion Grenade

**Concussion Grenade** is a [grenade](grenades.md) found in [Act Three](../../quests/acts/act-three.md). It explodes for a large amount of thunder damage.

Deals Fire and Thunder damage to nearby objects and knocks them back.

## Properties

- [Grenades](grenades.md)
- Rarity: Common
- Weight: 0.3 kg (0.6 lb)
- Price: 10 gp
- UID `PUZ_Trap_Gortash_GrenadeInstantiator_Grenade` UUID `98f2cb6a-e268-4f99-aac3-62edabd8774c` Stats `WYR_Gortash_Grenade`

### Effect

- [Throw](../../features/actions/throw.md) a bomb that explodes on impact and deals 5d10+18 [Thunder](../../core-rules/damage-types/thunder.md) damage
  - Range: 18 m (60 ft)
  - AoE: 4 m (13 ft) Radius
  - [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throw](../../core-rules/saving-throws.md): [DC](../../core-rules/dice-rolls.md) 18 to halve the damage.

## Area: Fire

**[Fire](../../core-rules/surfaces/fire-surface.md)**Duration: 2 turnsAoE: 2 m (7 ft) Radius Deals 1d4 [Fire](../../core-rules/damage-types/fire.md) damage per turn. Type: [Surface](../../core-rules/areas.md) Condition: Burning **[Burning](../../conditions/burning.md)**Duration: 1 turn • Takes 1d4 [Fire](../../core-rules/damage-types/fire.md) damage per turn.

## Where to find

- Summoned by [Grenade Impellers](../../world/grenade-impeller.md) in [Wyrm's Rock Fortress](../../locations/wyrms-rock-fortress.md).

## Notes

- Gains [Quickly Ticking Mine](../../conditions/quickly-ticking-mine.md) after being left on the ground for one turn. Picking up the grenade in this state will lead to it exploding in the owner's inventory at the start of the next turn.
- Gains [Unstable Ballistics](../../conditions/unstable-ballistics.md) on [Tactician](../../core-rules/difficulty.md) or [Honour Mode](../../core-rules/difficulty.md), causing them to explode immediately when interacted with.
- Due to a script used in the `Item Template`, kills with this grenade *do not* reward [experience](../../core-rules/experience.md).
- The explosion knocks targets back 4 m (13 ft) if they fail their saving throw. The knock back originates from the thrower's position, not the impact point of the grenade.

## Bugs

- Due to an incorrectly coded `DealDamage()` functor, the explosion deals 5d10+9 [Thunder](../../core-rules/damage-types/thunder.md) damage instead of half the listed tooltip damage.
- Due to a peculiar `TargetConditions` entry, if a character with [Sculpt Spells](../../features/passive/sculpt-spells.md) picks up and throws a Concussion Grenade, it will not deal any damage.
