---
id: loviatars-scourge
title_en: Loviatar's Scourge
section: equipment/weapons
source_url: https://bg3.wiki/wiki/Loviatar's_Scourge
source_revision: 420636
source_lastmod: '2026-11-25T16:26:56Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Bugs
- Equipment
- Weapons
- Melee weapons
- Simple weapons
- Maces
- Uncommon items
- Sources of Bludgeoning damage
- Sources of Necrotic damage
- Resistant to Necrotic
- Low HP set
- Necrotic set
uids:
- WPN_GOB_PainPriest_Scourge
- b1dc33ba-c595-4036-9683-26635f297e44
- GOB_PainPriest_Scourge
properties:
  Damage: 1d6 (1~6) + Strength modifier Bludgeoning
  Extra damage: 1d6 (1~6) Necrotic
  Details:
  - Maces
  - 'Rarity: Uncommon'
  - 'Enchantment: None'
  - One-Handed
  - Dippable
  - Consumable by Gale
  - 'Melee: 1.5 m (5 ft)'
  - 'Weight: 1.8 kg (3.6 lb)'
  - 'Price: 370 gp'
  - UID WPN_GOB_PainPriest_Scourge UUID b1dc33ba-c595-4036-9683-26635f297e44 Stats GOB_PainPriest_Scourge
---

# Loviatar's Scourge

Loviatar's Scourge is an uncommon [Mace](../other/maces.md) that grants the wielder resistance to Necrotic damage. It also deals additional Necrotic damage to all nearby creatures, including the wielder.

More club than scourge, this weapon has a serrated edge made for drawing long, shallow cuts.

## Properties

- **Damage**: 1d6 (1~6) + [Strength modifier](../../core-rules/damage.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Extra damage**: 1d6 (1~6) [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - [Maces](../other/maces.md)
  - Rarity: Uncommon
  - Enchantment: None
  - One-Handed
  - [Dippable](../../features/actions/dip.md)
  - [Consumable](https://bg3.wiki/wiki/List_of_Items_consumable_by_Gale) by [Gale](https://bg3.wiki/wiki/Gale)
  - Melee: 1.5 m (5 ft)
  - Weight: 1.8 kg (3.6 lb)
  - Price: 370 gp
  - UID `WPN_GOB_PainPriest_Scourge` UUID `b1dc33ba-c595-4036-9683-26635f297e44` Stats `GOB_PainPriest_Scourge`

### Special

**The holder of this item gains:**

- **[Willing Whip](../../features/passive/willing-whip.md)**: Grants [Resistance](../../core-rules/resistances.md) to [Necrotic](../../core-rules/damage-types/necrotic.md) damage. Deals an additional 1d6 [Necrotic](../../core-rules/damage-types/necrotic.md)[DRS](../../core-rules/damage-mechanics.md) damage to nearby targets, including the wielder.

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Concussive Smash](../../features/actions/concussive-smash.md) (Action)**: Hit an enemy with all your might to deal damage and possibly [Daze](../../conditions/dazed.md) them. (Recharge: [Short rest](../../core-rules/resting.md).)

## Where to find

- [Shattered Sanctum](../../locations/shattered-sanctum.md) X: 338 Y: -21: Carried by [Abdirak](../../creatures/abdirak.md)

## Notes

- If this mace is purchased from Abdirak through his barter screen, it transfers back to him automatically when he needs to use it.

*Notes included from [Willing Whip](../../features/passive/willing-whip.md):*

- The area of effect is centred on the creature that is hit, and the radius is 2 m (7 ft).
- Due to the resistance granted by this passive, the wielder takes only 0~3 [Necrotic](../../core-rules/damage-types/necrotic.md) damage (fractional damage is rounded down). However, nearby allies take full damage.
- [Helldusk Armour](../armour/helldusk-armour.md) effectively negates all Necrotic damage otherwise inflicted upon the wielder by this passive.
- Attacks which deal multiple instances of damage, such as the various [smite](../../spells/other/smite.md) spells or [Booming Blade](../../spells/level-0/booming-blade.md), trigger multiple instances of Willing Whip.
  - Similarly, weapon attacks that target multiple creatures, such as [Tiger's Bloodlust](../../features/actions/tigers-bloodlust.md), cause this passive to activate separately on each successful attack, potentially causing the wielder and all nearby creatures to take significant damage.
- This feature is particularly useful against groupings of low-hit-point enemies that may otherwise have many opportunities to score [critical hits](../../core-rules/critical-hit.md) against the party.
- If [Lae'zel](../../creatures/laezel.md) is in the party while fighting the murder of [Shadow-Cursed Ravens](../../creatures/shadow-cursed-raven.md) on the [Ruined Battlefield](../../locations/ruined-battlefield.md) in [Act Two](../../quests/acts/act-two.md) at X: 30 Y: 114, the area of effect damage from this passive may easily earn the [Soldier](../../backgrounds/soldier.md)'s [Pentacrush](../../backgrounds/soldier.md) [Inspiration](../../core-rules/inspiration.md), while taking little to no damage in the process.

## Bugs

*Bugs included from [Willing Whip](../../features/passive/willing-whip.md):*

- Some damage riders like [Lightning Charges](../../conditions/lightning-charges.md) and [Callous Glow](../../features/passive/callous-glow.md) (from [Callous Glow Ring](../rings/callous-glow-ring.md)) are added both to regular attacks and to the Willing Whip effect, so they also hurt the mace wielder.
- Creatures close to the one struck by this weapon take damage every time, but those on the border of its AoE radius sometimes do not. This is especially noticeable with wide area attacks, such as [Slashing Flourish (Melee)](../../features/actions/slashing-flourish-melee.md).
- When dual-wielding Loviatar's Scourge with a [flail](../other/flails.md) or [morningstar](../other/morningstars.md) using the [Dual Wielder](../../features/passive/dual-wielder.md) feat, [Tenacity](../../features/passive/tenacity.md) can be triggered by missing an attack with the mace, dealing [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage and triggering Willing Whip.
