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

**Concussion Grenade** is a [grenade](https://bg3.wiki/wiki/Grenade) found in [Act Three](https://bg3.wiki/wiki/Act_Three). It explodes for a large amount of thunder damage.

Deals Fire and Thunder damage to nearby objects and knocks them back.

## Properties

- [Grenades](https://bg3.wiki/wiki/Grenades)
- Rarity: Common
- Weight: 0.3 kg (0.6 lb)
- Price: 10 gp
- UID `PUZ_Trap_Gortash_GrenadeInstantiator_Grenade` UUID `98f2cb6a-e268-4f99-aac3-62edabd8774c` Stats `WYR_Gortash_Grenade`

### Effect

- [Throw](https://bg3.wiki/wiki/Throw) a bomb that explodes on impact and deals 5d10+18 [Thunder](https://bg3.wiki/wiki/Thunder) damage
  - Range: 18 m (60 ft)
  - AoE: 4 m (13 ft) Radius
  - [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw): [DC](https://bg3.wiki/wiki/Difficulty_Class) 18 to halve the damage.

## Area: Fire

**[Fire](https://bg3.wiki/wiki/Fire_(surface))**Duration: 2 turnsAoE: 2 m (7 ft) Radius Deals 1d4 [Fire](https://bg3.wiki/wiki/Fire) damage per turn. Type: [Surface](https://bg3.wiki/wiki/Area#Surface) Condition: Burning **[Burning](https://bg3.wiki/wiki/Burning)**Duration: 1 turn • Takes 1d4 [Fire](https://bg3.wiki/wiki/Fire) damage per turn.

## Where to find

- Summoned by [Grenade Impellers](https://bg3.wiki/wiki/Grenade_Impeller) in [Wyrm's Rock Fortress](https://bg3.wiki/wiki/Wyrm%27s_Rock_Fortress).

## Notes

- Gains [Quickly Ticking Mine](https://bg3.wiki/wiki/Quickly_Ticking_Mine) after being left on the ground for one turn. Picking up the grenade in this state will lead to it exploding in the owner's inventory at the start of the next turn.
- Gains [Unstable Ballistics](https://bg3.wiki/wiki/Unstable_Ballistics) on [Tactician](https://bg3.wiki/wiki/Tactician) or [Honour Mode](https://bg3.wiki/wiki/Honour_Mode), causing them to explode immediately when interacted with.
- Due to a script used in the `Item Template`, kills with this grenade *do not* reward [experience](https://bg3.wiki/wiki/Experience).
- The explosion knocks targets back 4 m (13 ft) if they fail their saving throw. The knock back originates from the thrower's position, not the impact point of the grenade.

## Bugs

- Due to an incorrectly coded `DealDamage()` functor, the explosion deals 5d10+9 [Thunder](https://bg3.wiki/wiki/Thunder) damage instead of half the listed tooltip damage.
- Due to a peculiar `TargetConditions` entry, if a character with [Sculpt Spells](https://bg3.wiki/wiki/Sculpt_Spells) picks up and throws a Concussion Grenade, it will not deal any damage.
