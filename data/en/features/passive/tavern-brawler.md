---
id: tavern-brawler
title_en: Tavern Brawler
section: features/passive
source_url: https://bg3.wiki/wiki/Tavern_Brawler
source_revision: 438927
source_lastmod: '2026-11-28T13:22:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Passive features
- Applies to Wild Shape
uids:
- TavernBrawler
---

# Tavern Brawler

**Tavern Brawler** is a passive feature granted by the [feat](https://bg3.wiki/wiki/Feat) of the same name. It increases the accuracy and damage of [Unarmed Strikes](https://bg3.wiki/wiki/Unarmed_Strike), [Throw](https://bg3.wiki/wiki/Throw) attacks, and [Improvised Melee Weapon](https://bg3.wiki/wiki/Improvised_Melee_Weapon) attacks.

## Description

When you make an unarmed attack, use an improvised weapon, or throw something, your Strength [Modifier](https://bg3.wiki/wiki/Modifier) is added to the damage and [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) an additional time.

## Technical details

UID

`TavernBrawler`

Property flags: Highlighted

Stats functor context: `OnAttack`

## How to learn

Granted by the feats: [Tavern Brawler (feat)](https://bg3.wiki/wiki/Tavern_Brawler_(feat))

## Notes

- This feat always adds the [Strength](https://bg3.wiki/wiki/Strength) modifier. For example, if an [Unarmed Strike](https://bg3.wiki/wiki/Unarmed_Strike) is made with [Dexterity](https://bg3.wiki/wiki/Dexterity), both the Dexterity and Strength modifiers are added a single time.
- Druids in [Wild Shape](https://bg3.wiki/wiki/Wild_Shape) receive the bonus, except when taking the form of a [Fire](https://bg3.wiki/wiki/Wild_Shape:_Fire_Myrmidon), [Water](https://bg3.wiki/wiki/Wild_Shape:_Water_Myrmidon), or [Air Myrmidon](https://bg3.wiki/wiki/Wild_Shape:_Air_Myrmidon).
- Characters (and Wild Shape forms) with negative Strength modifiers have their attack and damage rolls reduced an additional time by this feat.
  - This does not apply to damage from [Throw](https://bg3.wiki/wiki/Throw) and [Improvised Melee Weapon](https://bg3.wiki/wiki/Improvised_Melee_Weapon) attacks,[1] however, because Tavern Brawler adds a separate damage source which cannot deal less than 0 damage.
- When a creature is Thrown, it takes extra damage from Tavern Brawler when it lands.[1]
- This feat, especially in conjunction with high Strength, is considered to be one of the strongest in the game, as it significantly increases both the likelihood of a hit and the damage dealt.[3] It also benefits from a number of synergies:
  - [Halfling Luck](https://bg3.wiki/wiki/Halfling_Luck), which significantly reduces the odds of a [critical miss](https://bg3.wiki/wiki/Critical_miss) when an attack roll would succeed on a 2 or higher, as Tavern Brawler enables. Normally, there is a 1 in 20 chance of a miss on such an attack, but for halflings there is only a 1 in 400 chance (or 1 in 160,000 with [Advantage](https://bg3.wiki/wiki/Advantage)).
  - When making a Throw attack or Improvised Melee Weapon attack, the additional damage of Tavern Brawler is treated as a [DRS](https://bg3.wiki/wiki/DRS).[1]

## Bugs

- As of Patch 8, bonus damage from this feat bypasses [Sturdy](https://bg3.wiki/wiki/Sturdy) and similar conditions when attacking with [Throw](https://bg3.wiki/wiki/Throw).[1]
- As of Patch 8, this feat applies to the damage of several spells and effects while the caster is in [Wild Shape](https://bg3.wiki/wiki/Wild_Shape), including spells like [Spike Growth](https://bg3.wiki/wiki/Spike_Growth) and items like [Noxious Spore Grenades](https://bg3.wiki/wiki/Noxious_Spore_Grenade). Wild Shape forms with low Strength have a penalty applied to the damage rolls of these spells and effects.
  - Additional elemental damage from attacks while in Wild Shape, such as [Acid](https://bg3.wiki/wiki/Acid) damage from [Corrosive Spit](https://bg3.wiki/wiki/Corrosive_Spit) or [Thunder](https://bg3.wiki/wiki/Thunder) damage from [Grounded Thunder Strike](https://bg3.wiki/wiki/Grounded_Thunder_Strike), will receive an additional damage bonus, even in Honour Mode.
- The additional damage of Tavern Brawler applied to Throw attacks and [Improvised Melee Weapon](https://bg3.wiki/wiki/Improvised_Melee_Weapon) attacks has no damage type and therefore can never be resisted,[1] even by an [Elixir of Universal Resistance](https://bg3.wiki/wiki/Elixir_of_Universal_Resistance) or [Warding Bond](https://bg3.wiki/wiki/Warding_Bond) (In this case, both the caster and target take full damage). Flat damage reduction effects still apply.
- In Honour Mode, Improvised Melee Weapon attacks do not receive extra damage from Tavern Brawler. They receive a bonus to attack rolls, as expected.
  - Although using Throw on anything but [Thrown](https://bg3.wiki/wiki/Thrown) weapons behaves similarly to Improvised Melee Weapon, Throw attacks always benefit from both the attack roll and damage benefits of Tavern Brawler. However, when throwing a creature in Honour Mode, the creature will not receive extra damage from Tavern Brawler when landing.

## References

1. ↑ 1.0 1.1 1.2 1.3 1.4 Except in Honour Mode.
2. ↑ [(BG3) Why exactly is Tavern Brawler so OP?](https://www.youtube.com/watch?v=hnNoKqwdvLs) – ethan
3. ↑ This is arguably a significant deviation from the bounded accuracy principle[2] of D&D 5e, which aims to keep ACs, DCs, and roll modifiers within a certain range to ensure that the outcome of an action is determined by a d20 roll, rather than many flat modifiers stacked together.
