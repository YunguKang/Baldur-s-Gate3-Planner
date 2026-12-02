---
id: arcane-shots
title_en: Arcane Shots
section: features/other
source_url: https://bg3.wiki/wiki/Arcane_Shots
source_revision: 401970
source_lastmod: '2026-11-23T05:26:14Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class features
---

# Arcane Shots

Arcane Shots are a set of class actions available to the [Arcane Archer](https://bg3.wiki/wiki/Arcane_Archer) Subclass starting at Level 3. They are powerful attacks that use [Arcane Arrow](https://bg3.wiki/wiki/Arcane_Arrow) to add additional effects to range attacks. They are recovered on [Short Rest](https://bg3.wiki/wiki/Short_Rest) and are available in high numbers, allowing them to be used much more frequently than many other spells and class abilities.

### Save DC

- If the arcane shot requires a save DC, the DC will be equal to 8 + your Proficiency Modifier + your Intelligence modifier

## List of Arcane Shots

| Name | Area of Effect | Roll | Damage | Condition |
|---|---|---|---|---|
| [Arcane Shot: Banishing Arrow](https://bg3.wiki/wiki/Arcane_Shot:_Banishing_Arrow) | - | Ranged Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)[CHA](https://bg3.wiki/wiki/Charisma) [Save](https://bg3.wiki/wiki/Saving_throws) | Normal weapon damage | [Banished](https://bg3.wiki/wiki/Banished) |
| [Arcane Shot: Beguiling Arrow](https://bg3.wiki/wiki/Arcane_Shot:_Beguiling_Arrow) | - | Ranged Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)[WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws) | Normal weapon damage+ 2d6 [Psychic](https://bg3.wiki/wiki/Psychic) | [Charmed](https://bg3.wiki/wiki/Charmed) |
| [Arcane Shot: Bursting Arrow](https://bg3.wiki/wiki/Arcane_Shot:_Bursting_Arrow) | 5 m (17 ft) (Radius) | Ranged Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll) | Normal weapon damage+ 2d6 [Force](https://bg3.wiki/wiki/Force) | - |
| [Arcane Shot: Enfeebling Arrow](https://bg3.wiki/wiki/Arcane_Shot:_Enfeebling_Arrow) | - | Ranged Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) | Normal weapon damage+ 2d6 [Necrotic](https://bg3.wiki/wiki/Necrotic) | [Feeble](https://bg3.wiki/wiki/Feeble) |
| [Arcane Shot: Grasping Arrow](https://bg3.wiki/wiki/Arcane_Shot:_Grasping_Arrow) | - | Ranged Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)[STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) | Normal weapon damage+ 2d6 [Poison](https://bg3.wiki/wiki/Poison)+ 2d6 [Slashing](https://bg3.wiki/wiki/Slashing) (Per turn when moving) | [Grasping Arrow: Entangled](https://bg3.wiki/wiki/Grasping_Arrow:_Entangled) |
| [Arcane Shot: Piercing Arrow](https://bg3.wiki/wiki/Arcane_Shot:_Piercing_Arrow) | 10 m (33 ft) (Line) | [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) | Normal weapon damage+ 1d6 [Weapon](https://bg3.wiki/wiki/Weapon) | - |
| [Arcane Shot: Seeking Arrow](https://bg3.wiki/wiki/Arcane_Shot:_Seeking_Arrow) | - | [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) | Normal weapon damage+ 1d6 [Force](https://bg3.wiki/wiki/Force) | [Faerie Fire](https://bg3.wiki/wiki/Faerie_Fire_(condition)) |
| [Arcane Shot: Shadow Arrow](https://bg3.wiki/wiki/Arcane_Shot:_Shadow_Arrow) | - | Ranged Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)[WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws) | Normal weapon damage+ 2d6 [Psychic](https://bg3.wiki/wiki/Psychic) | [Blinded](https://bg3.wiki/wiki/Blinded) |

## Bugs

- Piercing Arrow and Seeking Arrow interact with [Damage Riders](https://bg3.wiki/wiki/Damage_mechanics) differently than the other arcane shots due to the lack of an attack roll. As a result, bonus damage from the [Titanstring Bow](https://bg3.wiki/wiki/Titanstring_Bow) and from [Sharpshooter: All In](https://bg3.wiki/wiki/Sharpshooter:_All_In) are not applied, despite the tooltip showing otherwise. However, other Damage Riders that function similarly to a [Dipped weapon](https://bg3.wiki/wiki/Dip) or [Lightning Charges](https://bg3.wiki/wiki/Lightning_Charges) do have their bonus damage applied with these arrows.
- Due to an incorrectly used `DamageBonus` function, the bonus damage that Arcane Shots deliver on striking an enemy is not doubled on a [critical hit](https://bg3.wiki/wiki/Critical_hit).
