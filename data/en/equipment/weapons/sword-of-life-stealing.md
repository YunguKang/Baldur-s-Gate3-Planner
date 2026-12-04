---
id: sword-of-life-stealing
title_en: Sword of Life Stealing
section: equipment/weapons
source_url: https://bg3.wiki/wiki/Sword_of_Life_Stealing
source_revision: 423795
source_lastmod: '2026-10-25T16:09:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon pages with galleries
- Damage Rider As Source
- Bugs
- Equipment
- Weapons
- Melee weapons
- Martial weapons
- Shortswords
- Very rare items
- Sources of Piercing damage
- Sources of Necrotic damage
- Sources of Temporary HP
- Necrotic set
- Self-Heal set
uids:
- MAG_PHB_OfLifestealing_Shortsword
- 2b5243b8-658e-4ff2-bccf-0f39e5c53f3e
- MAG_PHB_OfLifestealing_Shortsword
properties:
  Damage: 1d6 + 2 (3~8) + Strength or Dexterity modifier Piercing
  Details:
  - Shortswords
  - 'Rarity: Very rare'
  - 'Enchantment: + 2'
  - One-Handed
  - Finesse
  - Light
  - Dippable
  - 'Melee: 1.5 m (5 ft)'
  - 'Weight: 0.9 kg (1.8 lb)'
  - 'Price: 480 gp / 1550 gp H'
  - UID MAG_PHB_OfLifestealing_Shortsword UUID 2b5243b8-658e-4ff2-bccf-0f39e5c53f3e Stats MAG_PHB_OfLifestealing_Shortsword
---

# Sword of Life Stealing

The Sword of Life Stealing is a very rare +2 [shortsword](../other/shortswords.md) which deals an extra 10 Necrotic damage on a [critical hit](../../core-rules/critical-hit.md), and heals the wielder for the same amount.

Folded into the steel of this menacing weapon is an alloy of enchanted metal. It waits like a leech in thick swamp water, awaiting a victim to taste, awaiting a chance to restore your heartiness and inflict suffering on your foes.

## Properties

- **Damage**: 1d6 + 2 (3~8) + [Strength or Dexterity modifier](../../core-rules/damage.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - [Shortswords](../other/shortswords.md)
  - Rarity: Very rare
  - Enchantment: **+ 2**
  - One-Handed
  - [Finesse](../weapon-properties/finesse.md)
  - [Light](../weapon-properties/light-weapon-property.md)
  - [Dippable](../../features/actions/dip.md)
  - Melee: 1.5 m (5 ft)
  - Weight: 0.9 kg (1.8 lb)
  - Price: 480 gp / 1550 gp (Honour mode only)
  - UID `MAG_PHB_OfLifestealing_Shortsword` UUID `2b5243b8-658e-4ff2-bccf-0f39e5c53f3e` Stats `MAG_PHB_OfLifestealing_Shortsword`

### Special

**The holder of this item gains:**

- **[Life Stealing Critical](../../features/passive/life-stealing-critical.md)**: On a [Critical Hit](../../core-rules/critical-hit.md), the target takes an extra 10 [Necrotic](../../core-rules/damage-types/necrotic.md)[DRS](../../core-rules/damage-mechanics.md) damage as long as it isn't a construct or an undead. You also gain 10 [temporary hit points](../../core-rules/hit-points.md).

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Piercing Strike](../../features/actions/piercing-strike.md) (Action)**: Stab an enemy and possibly inflict [Gaping Wounds](https://bg3.wiki/wiki/Gaping_Wounds_(Condition)). (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Flourish](../../features/actions/flourish.md) (Bonus Action)**: Feint an attack to possibly throw your opponent [Off Balance](https://bg3.wiki/wiki/Off_Balance_(Condition)). (Recharge: [Short rest](../../core-rules/resting.md).)

## Where to find

- [Last Light Inn](../../locations/last-light-inn.md) X: -33 Y: 164: Sold by [Dammon](../../creatures/dammon.md)

## Notes

*Notes included from [Life Stealing Critical](../../features/passive/life-stealing-critical.md):*

- Despite the ambiguity of the description, only a critical hit from the Sword of Life Stealing triggers this effect; it does not trigger from attacks with other equipped weapons.

## Bugs

*Bugs included from [Life Stealing Critical](../../features/passive/life-stealing-critical.md):*

- The temporary hit points only have a `StackPriority` of 1, and as such are overridden by any other source of temporary hit points that have a `StackPriority` of 1 or higher, even if the new source is of a lesser value.
