---
id: tigers-bloodlust
title_en: Tiger's Bloodlust
section: features/actions
source_url: https://bg3.wiki/wiki/Tiger's_Bloodlust
source_revision: 447200
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Weapon actions
- Melee weapon attacks
- Actions
- Bugs
uids:
- Zone_TigersBloodlust
properties:
  Cost: Action
  Damage: 1/2 Normal weapon damage
  Details:
  - Melee Weapon Attack Roll
  - 'AoE: 2 m (7 ft) Cone'
  - 'Targets: Up to 3 non-allied creatures in the cone'
---

# Tiger's Bloodlust

**Tiger's Bloodlust** is a [Wildheart](https://bg3.wiki/wiki/Wildheart) [Barbarian](https://bg3.wiki/wiki/Barbarian) weapon action only available while using [Rage: Tiger Heart](https://bg3.wiki/wiki/Rage:_Tiger_Heart), allowing you to attack multiple nearby enemies at once.

## Description

Lash out to attack up to 3 enemies at once. They each take half the damage your weapon usually deals and start to [Bleed](https://bg3.wiki/wiki/Bleeding).

Must be Enraged.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage**: 1/2 Normal weapon damage
- **Details**
  - Melee Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - AoE: 2 m (7 ft) Cone
  - Targets: Up to 3 non-allied creatures in the cone

## Technical details

UID

`Zone_TigersBloodlust`

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## Condition: Bleeding

**[Bleeding](https://bg3.wiki/wiki/Bleeding)**

Duration: 2 turns

- Takes 2 [Slashing](https://bg3.wiki/wiki/Slashing)[DRS](https://bg3.wiki/wiki/Damage_rider_as_source) damage at the start of each turn and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Removed by healing.

## How to learn

Classes:

- Class level 3: [Wildheart](https://bg3.wiki/wiki/Wildheart)

Granted by conditions:

- [Rage: Tiger Heart](https://bg3.wiki/wiki/Rage:_Tiger_Heart_(condition))

## Notes

- The bleeding condition has no saving throw, and applies as long as the attack hits.
- Like the normal [Cleave](https://bg3.wiki/wiki/Cleave), many damage bonuses applied to the attack are not halved along with the weapon damage. Most notably, this includes damage from [Great Weapon Master: All In](https://bg3.wiki/wiki/Great_Weapon_Master:_All_In) and Rage.

## Bugs

- This action does not trigger [weapon functors](https://bg3.wiki/wiki/List_of_weapons_with_weapon_functors).
