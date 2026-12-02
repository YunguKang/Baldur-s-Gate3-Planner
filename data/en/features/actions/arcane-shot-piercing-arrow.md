---
id: arcane-shot-piercing-arrow
title_en: 'Arcane Shot: Piercing Arrow'
section: features/actions
source_url: https://bg3.wiki/wiki/Arcane_Shot:_Piercing_Arrow
source_revision: 441899
source_lastmod: '2026-11-28T13:28:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Dexterity saving throws
- Actions
- Bugs
- Patch 8 content
uids:
- Zone_ArcaneShot_PiercingArrow
properties:
  Cost: Action + Arcane Arrow
  'Damage: 1~6': Normal weapon damage + 1d6 Weapon
  Details:
  - 'DEX Save (Spell save DC) (On Save: Targets still take half damage.)'
  - 'Range: Self'
  - 'AoE: 10 m (33 ft) Line'
---

# Arcane Shot: Piercing Arrow

**Arcane Shot: Piercing Arrow** is a special arcane arrow attack available to [Arcane Archers](https://bg3.wiki/wiki/Arcane_Archer) which hits all targets within a line and deals an extra 1d6 [Piercing](https://bg3.wiki/wiki/Piercing) damage. This attack does not require an attack roll and instead has targets save for half damage.

## Description

Use Transmutation magic to attack all those within the line of your shot. Each target must succeed a [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) or be dealt an additional 1d6 [Piercing](https://bg3.wiki/wiki/Piercing) damage.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Arcane Arrow](https://bg3.wiki/wiki/Arcane_Arrow)
- **Damage: 1~6**: Normal weapon damage+ 1d6 [Weapon](https://bg3.wiki/wiki/Weapon)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) (On Save: Targets still take half damage.)
  - Range: Self
  - AoE: 10 m (33 ft) Line

## Technical details

UID

`Zone_ArcaneShot_PiercingArrow`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [IsAttack](https://bg3.wiki/wiki/IsAttack_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## How to learn

Classes:

- Class level 3: [Arcane Archer](https://bg3.wiki/wiki/Arcane_Archer)

## Notes

- This attack is one of the small handful of actions without attack rolls that work with [Extra Attack](https://bg3.wiki/wiki/Extra_Attack).
- The tooltip indicates that a target only saves to avoid the extra d6 damage, but, in fact, the overall damage from this attack is reduced by half on a successful saving throw.
- Despite what the in-game tooltip indicates, this attack does not necessarily deal [Piercing](https://bg3.wiki/wiki/Piercing) damage. It inherits the damage type of the weapon it is used with, so it deals [Force](https://bg3.wiki/wiki/Force) damage with the [Ne'er Misser](https://bg3.wiki/wiki/Ne%27er_Misser).
- The AoE can include targets at different height levels, including targets at the player's height and the ground below.

## Bugs

- Since this attack does not involve an attack roll, it does not benefit from certain bonus damage sources which check the attack roll type despite listing the additional damage on the tooltip. These include:
  - [Arcane Synergy](https://bg3.wiki/wiki/Arcane_Synergy)
  - [Gloves of Archery](https://bg3.wiki/wiki/Gloves_of_Archery)
  - [Hunter's Mark](https://bg3.wiki/wiki/Hunter%27s_Mark)
  - [Sharpshooter: All In](https://bg3.wiki/wiki/Sharpshooter:_All_In)
  - [Titanstring Bow](https://bg3.wiki/wiki/Titanstring_Bow)
