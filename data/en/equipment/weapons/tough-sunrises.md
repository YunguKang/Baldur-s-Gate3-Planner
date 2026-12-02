---
id: tough-sunrises
title_en: Tough Sunrises
section: equipment/weapons
source_url: https://bg3.wiki/wiki/Tough_Sunrises
source_revision: 424312
source_lastmod: '2026-10-16T10:38:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Unobtainable
- Bugs
- Equipment
- Weapons
- Melee weapons
- Martial weapons
- Morningstars
- Uncommon items
uids:
- MAG_Dawn_Morningstar
- 907df6ab-93ab-4f51-bf57-ac767d48e382
- MAG_Dawn_Morningstar
properties:
  Damage: 1d8 + 1 (2~9) + Strength modifier Piercing
  Details:
  - Morningstars
  - 'Rarity: Uncommon'
  - 'Enchantment: + 1'
  - One-Handed
  - Dippable
  - 'Melee: 1.5 m (5 ft)'
  - 'Weight: 1.8 kg (3.6 lb)'
  - 'Price: gp'
  - UID MAG_Dawn_Morningstar UUID 907df6ab-93ab-4f51-bf57-ac767d48e382 Stats MAG_Dawn_Morningstar
---

# Tough Sunrises

|  | This article is about content – such as characters, quests, items, or mechanics – that **does not appear in normal gameplay** as of Patch 8, but can still be accessed through third party tools. |
|---|---|

**Tough Sunrises** is an uncommon, lightly enchanted (+1) variant of the [Morningstars](../other/morningstars.md) family of weapons. It is a [martial melee weapon](weapons.md) wielded in one hand.

Sent by [Lathander](../../creatures/lathander.md), the god of creativity and sunrises. Unfortunately, it was not received by the cleric who needed it at that crucial moment, but by a baffled librarian in [Daggerford](https://forgottenrealms.fandom.com/wiki/Daggerford), who used it as a door stopper.

## Properties

- **Damage**: 1d8 + 1 (2~9) + [Strength modifier](../../core-rules/damage.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - [Morningstars](../other/morningstars.md)
  - Rarity: Uncommon
  - Enchantment: **+ 1**
  - One-Handed
  - [Dippable](../../features/actions/dip.md)
  - Melee: 1.5 m (5 ft)
  - Weight: 1.8 kg (3.6 lb)
  - Price: gp
  - UID `MAG_Dawn_Morningstar` UUID `907df6ab-93ab-4f51-bf57-ac767d48e382` Stats `MAG_Dawn_Morningstar`

### Special

**The holder of this item gains:**

*Main Hand Only*

- **[Tenacity](../../features/passive/tenacity.md)**: When you miss a melee attack, you deal [Strength](../../core-rules/abilities/strength.md) [Modifier](../../core-rules/abilities.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage (minimum of 1) anyway.

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Heartstopper](../../features/actions/heartstopper.md) (Action)**: Smash an enemy's chest in and possibly inflict [Chest Trauma](https://bg3.wiki/wiki/Chest_Trauma_(Condition)). (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Concussive Smash](../../features/actions/concussive-smash.md) (Action)**: Hit an enemy with all your might to deal damage and possibly [Daze](../../conditions/dazed.md) them. (Recharge: [Short rest](../../core-rules/resting.md).)

### Special weapon actions

This weapon also grants the following:

- **[Dawnburst Strike](../../features/actions/dawnburst-strike.md) (Action)**: Deal additional [Radiant](../../core-rules/damage-types/radiant.md) damage equal to your [proficiency bonus](../../core-rules/proficiency.md). On a hit, light erupts around you in a 3 m (10 ft) area. Enemies in the light must succeed a [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) or be [Blinded](../../conditions/blinded.md). (Recharge: [Short rest](../../core-rules/resting.md).)

## Notes

*Notes included from [Tenacity](../../features/passive/tenacity.md):*

- If a [weapon action](https://bg3.wiki/wiki/Weapon_action) misses, using Tenacity does not trigger its effects.
- As Tenacity deals weapon damage even if an attack misses, it can trigger many on-hit effects from equipment. For example, from the [Gloves of Power](https://bg3.wiki/wiki/Gloves_of_Power), the [Callous Glow Ring](../rings/callous-glow-ring.md), [weapon coatings](../../items/consumables/coatings.md), or any infusion from the [Ring of Elemental Infusion](../rings/ring-of-elemental-infusion.md).

## Bugs

*Bugs included from [Tenacity](../../features/passive/tenacity.md):*

- As [Horde Breaker (Melee)](https://bg3.wiki/wiki/Horde_Breaker_(Melee)) rolls invisible, zero-damage weapon attacks against all enemies in the Horde Breaker area of effect, Tenacity can be prompted to trigger against them even if the first attack hits. It is therefore possible to score 2 hits in one attack: the full attack against the original Horde Breaker target and a Tenacity hit against another target.

*Bugs included from [Dawnburst Strike](../../features/actions/dawnburst-strike.md):*

- The description in-game notes an incorrect [DC](../../core-rules/dice-rolls.md) 13 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) save. It requires a weapon action save with a +2 DC bonus.
- Despite the in-game description stating only enemies in the light must save against becoming blinded, the blindness affects all creatures in the area, even allies.
  - Due to a coding error, blindness does not affect the original target of the attack.
- The additional [Radiant](../../core-rules/damage-types/radiant.md) damage is treated as a separate [damage rider source](https://bg3.wiki/wiki/DRS) even in [Honour Mode](../../core-rules/difficulty.md).
