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

**Tavern Brawler** is a passive feature granted by the [feat](../../feats/feats.md) of the same name. It increases the accuracy and damage of [Unarmed Strikes](../actions/unarmed-strike.md), [Throw](../actions/throw.md) attacks, and [Improvised Melee Weapon](../actions/improvised-melee-weapon.md) attacks.

## Description

When you make an unarmed attack, use an improvised weapon, or throw something, your Strength [Modifier](../../core-rules/abilities.md) is added to the damage and [Attack Rolls](../../core-rules/attacks.md) an additional time.

## Technical details

UID

`TavernBrawler`

Property flags: Highlighted

Stats functor context: `OnAttack`

## How to learn

Granted by the feats: [Tavern Brawler (feat)](../../feats/feats.md)

## Notes

- This feat always adds the [Strength](../../core-rules/abilities/strength.md) modifier. For example, if an [Unarmed Strike](../actions/unarmed-strike.md) is made with [Dexterity](../../core-rules/abilities/dexterity.md), both the Dexterity and Strength modifiers are added a single time.
- Druids in [Wild Shape](../actions/wild-shape.md) receive the bonus, except when taking the form of a [Fire](../actions/wild-shape-fire-myrmidon.md), [Water](../actions/wild-shape-water-myrmidon.md), or [Air Myrmidon](../actions/wild-shape-air-myrmidon.md).
- Characters (and Wild Shape forms) with negative Strength modifiers have their attack and damage rolls reduced an additional time by this feat.
  - This does not apply to damage from [Throw](../actions/throw.md) and [Improvised Melee Weapon](../actions/improvised-melee-weapon.md) attacks,[1] however, because Tavern Brawler adds a separate damage source which cannot deal less than 0 damage.
- When a creature is Thrown, it takes extra damage from Tavern Brawler when it lands.[1]
- This feat, especially in conjunction with high Strength, is considered to be one of the strongest in the game, as it significantly increases both the likelihood of a hit and the damage dealt.[3] It also benefits from a number of synergies:
  - [Halfling Luck](halfling-luck.md), which significantly reduces the odds of a [critical miss](https://bg3.wiki/wiki/Critical_miss) when an attack roll would succeed on a 2 or higher, as Tavern Brawler enables. Normally, there is a 1 in 20 chance of a miss on such an attack, but for halflings there is only a 1 in 400 chance (or 1 in 160,000 with [Advantage](../../core-rules/advantage.md)).
  - When making a Throw attack or Improvised Melee Weapon attack, the additional damage of Tavern Brawler is treated as a [DRS](https://bg3.wiki/wiki/DRS).[1]

## Bugs

- As of Patch 8, bonus damage from this feat bypasses [Sturdy](https://bg3.wiki/wiki/Sturdy) and similar conditions when attacking with [Throw](../actions/throw.md).[1]
- As of Patch 8, this feat applies to the damage of several spells and effects while the caster is in [Wild Shape](../actions/wild-shape.md), including spells like [Spike Growth](../../spells/level-2/spike-growth.md) and items like [Noxious Spore Grenades](../../items/consumables/noxious-spore-grenade.md). Wild Shape forms with low Strength have a penalty applied to the damage rolls of these spells and effects.
  - Additional elemental damage from attacks while in Wild Shape, such as [Acid](../../core-rules/damage-types/acid.md) damage from [Corrosive Spit](../actions/corrosive-spit.md) or [Thunder](../../core-rules/damage-types/thunder.md) damage from [Grounded Thunder Strike](https://bg3.wiki/wiki/Grounded_Thunder_Strike), will receive an additional damage bonus, even in Honour Mode.
- The additional damage of Tavern Brawler applied to Throw attacks and [Improvised Melee Weapon](../actions/improvised-melee-weapon.md) attacks has no damage type and therefore can never be resisted,[1] even by an [Elixir of Universal Resistance](../../items/consumables/elixir-of-universal-resistance.md) or [Warding Bond](../../spells/level-2/warding-bond.md) (In this case, both the caster and target take full damage). Flat damage reduction effects still apply.
- In Honour Mode, Improvised Melee Weapon attacks do not receive extra damage from Tavern Brawler. They receive a bonus to attack rolls, as expected.
  - Although using Throw on anything but [Thrown](../../equipment/weapon-properties/thrown.md) weapons behaves similarly to Improvised Melee Weapon, Throw attacks always benefit from both the attack roll and damage benefits of Tavern Brawler. However, when throwing a creature in Honour Mode, the creature will not receive extra damage from Tavern Brawler when landing.

## References

1. ↑ 1.0 1.1 1.2 1.3 1.4 Except in Honour Mode.
2. ↑ [(BG3) Why exactly is Tavern Brawler so OP?](https://www.youtube.com/watch?v=hnNoKqwdvLs) – ethan
3. ↑ This is arguably a significant deviation from the bounded accuracy principle[2] of D&D 5e, which aims to keep ACs, DCs, and roll modifiers within a certain range to ensure that the outcome of an action is determined by a d20 roll, rather than many flat modifiers stacked together.
