---
id: willing-whip
title_en: Willing Whip
section: features/passive
source_url: https://bg3.wiki/wiki/Willing_Whip
source_revision: 433452
source_lastmod: '2026-11-28T13:23:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Passive item features
- Bugs
- Passive features
uids:
- GOB_PainPriest_Scourge_Passive
---

# Willing Whip

**Willing Whip** is a passive feature that grants resistance to Necrotic damage but deals Necrotic damage to every creature nearby.

## Description

Grants [Resistance](../../core-rules/resistances.md) to [Necrotic](../../core-rules/damage-types/necrotic.md) damage. Deals an additional 1d6 [Necrotic](../../core-rules/damage-types/necrotic.md)[DRS](../../core-rules/damage-mechanics.md) damage to nearby targets, including the wielder.

## Technical details

UID

`GOB_PainPriest_Scourge_Passive`

Stats functor context: `OnDamage`

## How to learn

Granted by the weapons:

- [Loviatar's Scourge](../../equipment/weapons/loviatars-scourge.md)

Used by creatures:

- [Abdirak](../../creatures/abdirak.md)

## Notes

- The area of effect is centred on the creature that is hit, and the radius is 2 m (7 ft).
- Due to the resistance granted by this passive, the wielder takes only 0~3 [Necrotic](../../core-rules/damage-types/necrotic.md) damage (fractional damage is rounded down). However, nearby allies take full damage.
- [Helldusk Armour](../../equipment/armour/helldusk-armour.md) effectively negates all Necrotic damage otherwise inflicted upon the wielder by this passive.
- Attacks which deal multiple instances of damage, such as the various [smite](../../spells/other/smite.md) spells or [Booming Blade](../../spells/level-0/booming-blade.md), trigger multiple instances of Willing Whip.
  - Similarly, weapon attacks that target multiple creatures, such as [Tiger's Bloodlust](../actions/tigers-bloodlust.md), cause this passive to activate separately on each successful attack, potentially causing the wielder and all nearby creatures to take significant damage.
- This feature is particularly useful against groupings of low-hit-point enemies that may otherwise have many opportunities to score [critical hits](../../core-rules/critical-hit.md) against the party.
- If [Lae'zel](../../creatures/laezel.md) is in the party while fighting the murder of [Shadow-Cursed Ravens](../../creatures/shadow-cursed-raven.md) on the [Ruined Battlefield](../../locations/ruined-battlefield.md) in [Act Two](../../quests/acts/act-two.md) at X: 30 Y: 114, the area of effect damage from this passive may easily earn the [Soldier](../../backgrounds/soldier.md)'s [Pentacrush](../../backgrounds/soldier.md) [Inspiration](../../core-rules/inspiration.md), while taking little to no damage in the process.

## Bugs

- Some damage riders like [Lightning Charges](../../conditions/lightning-charges.md) and [Callous Glow](callous-glow.md) (from [Callous Glow Ring](../../equipment/rings/callous-glow-ring.md)) are added both to regular attacks and to the Willing Whip effect, so they also hurt the mace wielder.
- Creatures close to the one struck by this weapon take damage every time, but those on the border of its AoE radius sometimes do not. This is especially noticeable with wide area attacks, such as [Slashing Flourish (Melee)](../actions/slashing-flourish-melee.md).
- When dual-wielding Loviatar's Scourge with a [flail](../../equipment/other/flails.md) or [morningstar](../../equipment/other/morningstars.md) using the [Dual Wielder](dual-wielder.md) feat, [Tenacity](tenacity.md) can be triggered by missing an attack with the mace, dealing [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage and triggering Willing Whip.
