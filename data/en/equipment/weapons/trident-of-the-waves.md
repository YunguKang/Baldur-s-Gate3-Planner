---
id: trident-of-the-waves
title_en: Trident of the Waves
section: equipment/weapons
source_url: https://bg3.wiki/wiki/Trident_of_the_Waves
source_revision: 424392
source_lastmod: '2026-11-16T18:52:45Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Item multi-id listings
- Bugs
- Equipment
- Weapons
- Melee weapons
- Martial weapons
- Tridents
- Very rare items
- Sources of Piercing damage
- Cold set
uids:
- S_LOW_CountingHouse_Vault4_WaveTrident
- f83344fb-209f-41b4-8850-18a4b2ce6775
- MAG_LC_Wave_Trident
- MAG_LC_Wave_Trident
- 657678f2-5924-4d8e-b8ce-a2079154c91b
- MAG_LC_Wave_Trident
properties:
  One-handed damage: 1d6 + 1 (2~7) + Strength modifier Piercing
  Two-handed damage: 1d8 + 1 (2~9) + Strength modifier Piercing
  Details:
  - Tridents
  - 'Rarity: Very rare'
  - 'Enchantment: + 1'
  - Versatile
  - Thrown
  - Dippable
  - 'Melee: 1.5 m (5 ft)'
  - 'Weight: 1.8 kg (3.6 lb)'
  - 'Price: 630 gp'
  - UID S_LOW_CountingHouse_Vault4_WaveTrident UUID f83344fb-209f-41b4-8850-18a4b2ce6775 Stats MAG_LC_Wave_Trident
  - UID MAG_LC_Wave_Trident UUID 657678f2-5924-4d8e-b8ce-a2079154c91b Stats MAG_LC_Wave_Trident
---

# Trident of the Waves

Trident of the Waves is a +1 [Trident](../other/tridents.md). It creates a [Water](../../core-rules/surfaces/water-surface.md) surface around the target and also applies the [Wet](../../conditions/wet.md) condition.

[Umberlee](https://bg3.wiki/wiki/Umberlee), the goddess of the sea, is deeply capricious, intelligent, and not nearly as wet around the edges as her domain might suggest. She often demands sacrificial tribute from sailors, such as their ships, their cargo, and, while she's at it, them.

## Properties

- **One-handed damage**: 1d6 + 1 (2~7) + [Strength modifier](../../core-rules/damage.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Two-handed damage**: 1d8 + 1 (2~9) + [Strength modifier](../../core-rules/damage.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - [Tridents](../other/tridents.md)
  - Rarity: Very rare
  - Enchantment: **+ 1**
  - [Versatile](../weapon-properties/versatile.md)
  - [Thrown](../weapon-properties/thrown.md)
  - [Dippable](../../features/actions/dip.md)
  - Melee: 1.5 m (5 ft)
  - Weight: 1.8 kg (3.6 lb)
  - Price: 630 gp
  - UID `S_LOW_CountingHouse_Vault4_WaveTrident` UUID `f83344fb-209f-41b4-8850-18a4b2ce6775` Stats `MAG_LC_Wave_Trident`
  - UID `MAG_LC_Wave_Trident` UUID `657678f2-5924-4d8e-b8ce-a2079154c91b` Stats `MAG_LC_Wave_Trident`

### Special

**The holder of this item gains:**

- **[The Water Caller](../../features/passive/the-water-caller.md)**: On a hit, inflict [Wet](../../conditions/wet.md) and create a 2 m (7 ft) [Water](../../core-rules/surfaces/water-surface.md) surface centred around the target.

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Rush Attack](../../features/actions/rush-attack.md) (Action)**: Charge forward and attack the first enemy in your way, possibly pushing them [Off Balance](https://bg3.wiki/wiki/Off_Balance_(Condition)). (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Piercing Strike](../../features/actions/piercing-strike.md) (Action)**: Stab an enemy and possibly inflict [Gaping Wounds](https://bg3.wiki/wiki/Gaping_Wounds_(Condition)). (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Disarming Strike](../../features/actions/disarming-strike.md) (Action)**: Focus your attack on your foe's hands and possibly force them to drop the weapons they are holding. (Recharge: [Short rest](../../core-rules/resting.md).)

## Where to find

- [The Counting House](../../locations/the-counting-house.md) X: -711 Y: 882: In the High Security Vault nº4

## Notes

- The water surface is not applied when the weapon is [Thrown](../weapon-properties/thrown.md).

## Bugs

- This [weapon's](weapons.md) game code indicates it should deal an additional 1d4 [Cold](../../core-rules/damage-types/cold.md) damage, but it is not present when acquired normally; the extra damage can still be acquired by recruiting a [hireling](../../core-rules/hirelings.md), having them equip the trident, dismissing them to the Fugue Plane, and then recruiting them again. The version of the trident the hireling spawns back with has the additional 1d4 [Cold](../../core-rules/damage-types/cold.md) damage.
  - Another method to force the game to spawn the trident with the additional 1d4 [Cold](../../core-rules/damage-types/cold.md) damage is to duplicate it using [the exploit](../../features/actions/invoke-duplicity.md) described on the [Invoke Duplicity](../../features/actions/invoke-duplicity.md) page.
