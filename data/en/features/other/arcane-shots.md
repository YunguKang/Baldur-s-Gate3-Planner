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

Arcane Shots are a set of class actions available to the [Arcane Archer](../../classes/subclasses/arcane-archer.md) Subclass starting at Level 3. They are powerful attacks that use [Arcane Arrow](arcane-arrow.md) to add additional effects to range attacks. They are recovered on [Short Rest](../../core-rules/resting.md) and are available in high numbers, allowing them to be used much more frequently than many other spells and class abilities.

### Save DC

- If the arcane shot requires a save DC, the DC will be equal to 8 + your Proficiency Modifier + your Intelligence modifier

## List of Arcane Shots

| Name | Area of Effect | Roll | Damage | Condition |
|---|---|---|---|---|
| [Arcane Shot: Banishing Arrow](../actions/arcane-shot-banishing-arrow.md) | - | Ranged Weapon [Attack Roll](../../core-rules/attacks.md)[CHA](../../core-rules/abilities/charisma.md) [Save](../../core-rules/saving-throws.md) | Normal weapon damage | [Banished](../../conditions/banished.md) |
| [Arcane Shot: Beguiling Arrow](../actions/arcane-shot-beguiling-arrow.md) | - | Ranged Weapon [Attack Roll](../../core-rules/attacks.md)[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | Normal weapon damage+ 2d6 [Psychic](../../core-rules/damage-types/psychic.md) | [Charmed](../../conditions/charmed.md) |
| [Arcane Shot: Bursting Arrow](../actions/arcane-shot-bursting-arrow.md) | 5 m (17 ft) (Radius) | Ranged Weapon [Attack Roll](../../core-rules/attacks.md) | Normal weapon damage+ 2d6 [Force](../../core-rules/damage-types/force.md) | - |
| [Arcane Shot: Enfeebling Arrow](../actions/arcane-shot-enfeebling-arrow.md) | - | Ranged Weapon [Attack Roll](../../core-rules/attacks.md)[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) | Normal weapon damage+ 2d6 [Necrotic](../../core-rules/damage-types/necrotic.md) | [Feeble](https://bg3.wiki/wiki/Feeble) |
| [Arcane Shot: Grasping Arrow](../actions/arcane-shot-grasping-arrow.md) | - | Ranged Weapon [Attack Roll](../../core-rules/attacks.md)[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) | Normal weapon damage+ 2d6 [Poison](../../core-rules/damage-types/poison.md)+ 2d6 [Slashing](../../core-rules/damage-types/slashing.md) (Per turn when moving) | [Grasping Arrow: Entangled](https://bg3.wiki/wiki/Grasping_Arrow:_Entangled) |
| [Arcane Shot: Piercing Arrow](../actions/arcane-shot-piercing-arrow.md) | 10 m (33 ft) (Line) | [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) | Normal weapon damage+ 1d6 [Weapon](../../equipment/weapons/weapons.md) | - |
| [Arcane Shot: Seeking Arrow](../actions/arcane-shot-seeking-arrow.md) | - | [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) | Normal weapon damage+ 1d6 [Force](../../core-rules/damage-types/force.md) | [Faerie Fire](../../conditions/faerie-fire-condition.md) |
| [Arcane Shot: Shadow Arrow](../actions/arcane-shot-shadow-arrow.md) | - | Ranged Weapon [Attack Roll](../../core-rules/attacks.md)[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | Normal weapon damage+ 2d6 [Psychic](../../core-rules/damage-types/psychic.md) | [Blinded](../../conditions/blinded.md) |

## Bugs

- Piercing Arrow and Seeking Arrow interact with [Damage Riders](../../core-rules/damage-mechanics.md) differently than the other arcane shots due to the lack of an attack roll. As a result, bonus damage from the [Titanstring Bow](../../equipment/weapons/titanstring-bow.md) and from [Sharpshooter: All In](../passive/sharpshooter-all-in.md) are not applied, despite the tooltip showing otherwise. However, other Damage Riders that function similarly to a [Dipped weapon](../actions/dip.md) or [Lightning Charges](../../conditions/lightning-charges.md) do have their bonus damage applied with these arrows.
- Due to an incorrectly used `DamageBonus` function, the bonus damage that Arcane Shots deliver on striking an enemy is not doubled on a [critical hit](../../core-rules/critical-hit.md).
