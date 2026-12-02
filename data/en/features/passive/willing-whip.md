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

Grants [Resistance](https://bg3.wiki/wiki/Resistance) to [Necrotic](https://bg3.wiki/wiki/Necrotic) damage. Deals an additional 1d6 [Necrotic](https://bg3.wiki/wiki/Necrotic)[DRS](https://bg3.wiki/wiki/Damage_rider_as_source) damage to nearby targets, including the wielder.

## Technical details

UID

`GOB_PainPriest_Scourge_Passive`

Stats functor context: `OnDamage`

## How to learn

Granted by the weapons:

- [Loviatar's Scourge](https://bg3.wiki/wiki/Loviatar%27s_Scourge)

Used by creatures:

- [Abdirak](https://bg3.wiki/wiki/Abdirak)

## Notes

- The area of effect is centred on the creature that is hit, and the radius is 2 m (7 ft).
- Due to the resistance granted by this passive, the wielder takes only 0~3 [Necrotic](https://bg3.wiki/wiki/Necrotic) damage (fractional damage is rounded down). However, nearby allies take full damage.
- [Helldusk Armour](https://bg3.wiki/wiki/Helldusk_Armour) effectively negates all Necrotic damage otherwise inflicted upon the wielder by this passive.
- Attacks which deal multiple instances of damage, such as the various [smite](https://bg3.wiki/wiki/Smite) spells or [Booming Blade](https://bg3.wiki/wiki/Booming_Blade), trigger multiple instances of Willing Whip.
  - Similarly, weapon attacks that target multiple creatures, such as [Tiger's Bloodlust](https://bg3.wiki/wiki/Tiger%27s_Bloodlust), cause this passive to activate separately on each successful attack, potentially causing the wielder and all nearby creatures to take significant damage.
- This feature is particularly useful against groupings of low-hit-point enemies that may otherwise have many opportunities to score [critical hits](https://bg3.wiki/wiki/Critical_hit) against the party.
- If [Lae'zel](https://bg3.wiki/wiki/Lae%27zel) is in the party while fighting the murder of [Shadow-Cursed Ravens](https://bg3.wiki/wiki/Shadow-Cursed_Raven) on the [Ruined Battlefield](https://bg3.wiki/wiki/Ruined_Battlefield) in [Act Two](https://bg3.wiki/wiki/Act_Two) at X: 30 Y: 114, the area of effect damage from this passive may easily earn the [Soldier](https://bg3.wiki/wiki/Soldier)'s [Pentacrush](https://bg3.wiki/wiki/Soldier#Pentacrush) [Inspiration](https://bg3.wiki/wiki/Inspiration), while taking little to no damage in the process.

## Bugs

- Some damage riders like [Lightning Charges](https://bg3.wiki/wiki/Lightning_Charges) and [Callous Glow](https://bg3.wiki/wiki/Callous_Glow) (from [Callous Glow Ring](https://bg3.wiki/wiki/Callous_Glow_Ring)) are added both to regular attacks and to the Willing Whip effect, so they also hurt the mace wielder.
- Creatures close to the one struck by this weapon take damage every time, but those on the border of its AoE radius sometimes do not. This is especially noticeable with wide area attacks, such as [Slashing Flourish (Melee)](https://bg3.wiki/wiki/Slashing_Flourish_(Melee)).
- When dual-wielding Loviatar's Scourge with a [flail](https://bg3.wiki/wiki/Flails) or [morningstar](https://bg3.wiki/wiki/Morningstars) using the [Dual Wielder](https://bg3.wiki/wiki/Dual_Wielder) feat, [Tenacity](https://bg3.wiki/wiki/Tenacity) can be triggered by missing an attack with the mace, dealing [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning) damage and triggering Willing Whip.
