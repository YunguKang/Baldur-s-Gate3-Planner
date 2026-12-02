---
id: enrage
title_en: Enrage
section: features/actions
source_url: https://bg3.wiki/wiki/Enrage
source_revision: 444905
source_lastmod: '2026-11-28T13:25:11Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Bonus actions
- Rage actions
- Bugs
uids:
- Shout_Owlbear_Wildshape_Enrage
properties:
  Cost: Bonus Action + Rage Charge
  Details:
  - CON Save (DC 17)
  - 'Range: Self'
  - 'AoE: 4 m (13 ft) Radius'
---

# Enrage

> Not to be confused with [Rage](https://bg3.wiki/wiki/Rage)

**Enrage** is a [Wild Shape: Owlbear](https://bg3.wiki/wiki/Wild_Shape:_Owlbear) action that gives a temporary boost to [Strength](https://bg3.wiki/wiki/Strength), [Constitution](https://bg3.wiki/wiki/Constitution), and hit points.

## Description

Give in to the owlbear's base instincts to increase your [Strength](https://bg3.wiki/wiki/Strength) and [Constitution](https://bg3.wiki/wiki/Constitution) by 2, gain 12 [temporary hit points](https://bg3.wiki/wiki/Temporary_Hit_Points), and possibly make nearby creatures [Fearful](https://bg3.wiki/wiki/Fearful).

Available only in combat.

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) + [Rage Charge](https://bg3.wiki/wiki/Rage_Charge)
- **Details**
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 17)
  - Range: Self
  - AoE: 4 m (13 ft) Radius

## Technical details

UID

`Shout_Owlbear_Wildshape_Enrage`

Spell flags

[IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Owlbear's Rage (Wild Shape)

**[Owlbear's Rage](https://bg3.wiki/wiki/Owlbear%27s_Rage_(Wild_Shape))**

Duration: 3 turns

- The owlbear is enraged! [Strength](https://bg3.wiki/wiki/Strength) and [Constitution](https://bg3.wiki/wiki/Constitution) are increased by 2.
- The owlbear gains 12 [temporary hit points](https://bg3.wiki/wiki/Temporary_Hit_Points).

## Condition: Fearful

**[Fearful](https://bg3.wiki/wiki/Fearful)**

Duration: 1 turn

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 17)

- Has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Ability Checks](https://bg3.wiki/wiki/Ability_Check) and [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll).
- It must run from the source of its fear and cannot take any additional actions.
- Targets can make a [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) to shake off this effect if they end their turn out of sight from their source of fear.

## How to learn

Used by creatures: [Wild Shape: Owlbear](https://bg3.wiki/wiki/Wild_Shape:_Owlbear)

## Notes

- When wild shaping into an owlbear, you gain 3 [Rage Charges](https://bg3.wiki/wiki/Rage_Charge) to spend on Enrage.
- Allies can also be affected by the fear effect if they are in range.
- Can be active at the same time as Barbarian Rage

## Bugs

- Due to a coding error, Owlbear's Rage may not be removed from the Druid if Owlbear form is lost.
- If a character in Owlbear form enters a dialogue (which can only happen by speaking to other party members, [Withers](https://bg3.wiki/wiki/Withers), or [Mizora](https://bg3.wiki/wiki/Mizora); see [Wild Shape](https://bg3.wiki/wiki/Wild_Shape) for details), then when that dialogue ends, that character will no longer have the [Rage Charges](https://bg3.wiki/wiki/Rage_Charge) granted by Owlbear form.
