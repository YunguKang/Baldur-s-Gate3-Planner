---
id: gargantuan-cleave
title_en: Gargantuan Cleave
section: features/actions
source_url: https://bg3.wiki/wiki/Gargantuan_Cleave
source_revision: 447201
source_lastmod: '2026-11-28T13:23:48Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Weapon actions
- Melee weapon attacks
- Actions
- Sources of Slashing damage
- Bugs
uids:
- Zone_UNI_SuperheavyWeapon_Spell
properties:
  Cost: Action
  'Damage: 1~6 + modifiers': 1/2 Normal weapon damage + 1d6 Slashing
  Details:
  - Melee Weapon Attack Roll
  - 'AoE: 1.5 m (5 ft) Cone'
  - 'Targets: Up to 3 non-allied creatures or items in the cone'
  - 'Recharge: Short rest'
  - Must be proficient with weapon
---

# Gargantuan Cleave

**Gargantuan Cleave** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [Very Heavy Greataxe](https://bg3.wiki/wiki/Very_Heavy_Greataxe).

## Description

Swing your weapon with all your might. You can attack multiple targets, dealing bonus 1d6 [Slashing](https://bg3.wiki/wiki/Slashing)[DRS](https://bg3.wiki/wiki/Damage_rider_as_source) damage, but become [Off Balanced](https://bg3.wiki/wiki/Off_Balance_(Gargantuan_Cleave)).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 1~6 + modifiers**: 1/2 Normal weapon damage+ 1d6 [Slashing](https://bg3.wiki/wiki/Slashing)
- **Details**
  - Melee Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - AoE: 1.5 m (5 ft) Cone
  - Targets: Up to 3 non-allied creatures or items in the cone
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)
  - Must be [proficient](https://bg3.wiki/wiki/Proficient) with weapon

## Technical details

UID

`Zone_UNI_SuperheavyWeapon_Spell`

Spell flags

IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## Condition: Off Balance (Gargantuan Cleave)

**[Off Balance](https://bg3.wiki/wiki/Off_Balance_(Gargantuan_Cleave))**

Duration: 1 turn

- When hit, must succeed a [DC](https://bg3.wiki/wiki/Dice_rolls#Save_DCs) 8 [Strength](https://bg3.wiki/wiki/Strength) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) or fall [Prone](https://bg3.wiki/wiki/Prone).

## How to learn

Granted by items:

- [Very Heavy Greataxe](https://bg3.wiki/wiki/Very_Heavy_Greataxe)

## Notes

- As with the regular [Cleave](https://bg3.wiki/wiki/Cleave), the maximum number of targets hit by this action is 3, targeting the closest ones first.
- The 1d6 [Slashing](https://bg3.wiki/wiki/Slashing) weapon action bonus damage is dealt whether or not the attack hits.
- The Off Balance condition applied by this weapon is different from the regular [Off Balance](https://bg3.wiki/wiki/Off_Balance) with the same name. It is applied to the attacker, not the targets of the attack.

## Bugs

- This action does not trigger [weapon functors](https://bg3.wiki/wiki/List_of_weapons_with_weapon_functors).
- The tooltip shows this action applying full weapon damage when in fact it deals half the weapon damage.
