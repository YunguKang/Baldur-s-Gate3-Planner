---
id: ability-drain
title_en: Ability Drain
section: features/illithid-powers
source_url: https://bg3.wiki/wiki/Ability_Drain
source_revision: 432037
source_lastmod: '2026-11-28T13:23:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive features
- Illithid Powers
uids:
- TAD_DrainAbility
properties:
  _: 'Recharge: Per turn'
---

# Ability Drain

**Ability Drain** is a passive feature and [Illithid Power](https://bg3.wiki/wiki/Illithid_Power). Once per turn while attacking, this ability reduces the target's relevant [Ability](https://bg3.wiki/wiki/Ability) score by 1.

## Description

Once per turn, when you make an [Attack Roll](https://bg3.wiki/wiki/Attack_Roll), the attack reduces that target's corresponding [Ability](https://bg3.wiki/wiki/Ability) by 1. The reduced ability score cannot be decreased lower than 1.

The Ability that is reduced is the same as the one used to make the Attack Roll.

For melee weapons, this is usually [Strength](https://bg3.wiki/wiki/Strength), for ranged weapons usually [Dexterity](https://bg3.wiki/wiki/Dexterity), and for spells usually your [Spellcasting Ability](https://bg3.wiki/wiki/Spellcasting_Ability).

Targets affected by Ability Drain regain their ability scores at the end of combat.

## Properties

- **Details**

- Recharge: Per turn

## Technical details

UID

`TAD_DrainAbility`

Property flags: Highlighted, OncePerTurn

Stats functor context: `OnAttack`

## Condition: Ability Drain: Strength

**[Ability Drain: Strength](https://bg3.wiki/wiki/Ability_Drain:_Strength)**

Duration: 1 turn

- Strength reduced by Ability Drain.

## Condition: Ability Drain: Dexterity

**[Ability Drain: Dexterity](https://bg3.wiki/wiki/Ability_Drain:_Dexterity)**

Duration: 1 turn

- Dexterity reduced by Ability Drain

## Condition: Ability Drain: Intelligence

**[Ability Drain: Intelligence](https://bg3.wiki/wiki/Ability_Drain:_Intelligence)**

Duration: 1 turn

- Intelligence reduced by Ability Drain.

## Condition: Ability Drain: Wisdom

**[Ability Drain: Wisdom](https://bg3.wiki/wiki/Ability_Drain:_Wisdom)**

Duration: 1 turn

- Wisdom reduced by Ability Drain.

## Condition: Ability Drain: Charisma

**[Ability Drain: Charisma](https://bg3.wiki/wiki/Ability_Drain:_Charisma)**

Duration: 1 turn

- Charisma reduced by Ability Drain.

## How to learn

Used by creatures:

- [Full-illithid](https://bg3.wiki/wiki/Full-illithid), [Orpheus](https://bg3.wiki/wiki/Orpheus)

Other ways to learn:

- Unlock from the [illithid power](https://bg3.wiki/wiki/Illithid_powers) skill tree with a [Mind Flayer Parasite Specimen](https://bg3.wiki/wiki/Mind_Flayer_Parasite_Specimen) after obtaining the following:
  - [Psionic Overload](https://bg3.wiki/wiki/Psionic_Overload)
- Obtained automatically after becoming a Full-Illithid

## Notes

- Weapon attacks using [spellcasting ability](https://bg3.wiki/wiki/Spellcasting_ability) (e.g., via [Shillelagh](https://bg3.wiki/wiki/Shillelagh), [Bind Pact Weapon](https://bg3.wiki/wiki/Bind_Pact_Weapon), or simply by using the [Sylvan Scimitar](https://bg3.wiki/wiki/Sylvan_Scimitar) or [Infernal Rapier](https://bg3.wiki/wiki/Infernal_Rapier)) apply Ability Drain for the respective spellcasting ability.
- All Ability Drain conditions are removed when a creature receives a condition from the [Unconscious](https://bg3.wiki/wiki/Unconscious_(status_group)), [Incapacitated](https://bg3.wiki/wiki/Incapacitated_(status_group)), or [Petrified](https://bg3.wiki/wiki/Petrified_(status_group)) status groups.
- Ability Drain does not trigger for attacks made against allies.
- As of Hotfix #16, Ability Drain does not reduce a target's ability below 1.
  - If a creature's total ability score (including all other increases and decreases) is less than or equal to 1, then attacks against it will not trigger Ability Drain.
