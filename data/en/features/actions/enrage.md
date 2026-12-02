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

> Not to be confused with [Rage](rage.md)

**Enrage** is a [Wild Shape: Owlbear](wild-shape-owlbear.md) action that gives a temporary boost to [Strength](../../core-rules/abilities/strength.md), [Constitution](../../core-rules/abilities/constitution.md), and hit points.

## Description

Give in to the owlbear's base instincts to increase your [Strength](../../core-rules/abilities/strength.md) and [Constitution](../../core-rules/abilities/constitution.md) by 2, gain 12 [temporary hit points](../../core-rules/hit-points.md), and possibly make nearby creatures [Fearful](../../conditions/fearful.md).

Available only in combat.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md) + [Rage Charge](../other/rage-charge.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 17)
  - Range: Self
  - AoE: 4 m (13 ft) Radius

## Technical details

UID

`Shout_Owlbear_Wildshape_Enrage`

Spell flags

[IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Owlbear's Rage (Wild Shape)

**[Owlbear's Rage](https://bg3.wiki/wiki/Owlbear's_Rage_(Wild_Shape))**

Duration: 3 turns

- The owlbear is enraged! [Strength](../../core-rules/abilities/strength.md) and [Constitution](../../core-rules/abilities/constitution.md) are increased by 2.
- The owlbear gains 12 [temporary hit points](../../core-rules/hit-points.md).

## Condition: Fearful

**[Fearful](../../conditions/fearful.md)**

Duration: 1 turn

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 17)

- Has [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md).
- It must run from the source of its fear and cannot take any additional actions.
- Targets can make a [Saving Throw](../../core-rules/saving-throws.md) to shake off this effect if they end their turn out of sight from their source of fear.

## How to learn

Used by creatures: [Wild Shape: Owlbear](wild-shape-owlbear.md)

## Notes

- When wild shaping into an owlbear, you gain 3 [Rage Charges](../other/rage-charge.md) to spend on Enrage.
- Allies can also be affected by the fear effect if they are in range.
- Can be active at the same time as Barbarian Rage

## Bugs

- Due to a coding error, Owlbear's Rage may not be removed from the Druid if Owlbear form is lost.
- If a character in Owlbear form enters a dialogue (which can only happen by speaking to other party members, [Withers](../../creatures/withers.md), or [Mizora](../../creatures/mizora.md); see [Wild Shape](wild-shape.md) for details), then when that dialogue ends, that character will no longer have the [Rage Charges](../other/rage-charge.md) granted by Owlbear form.
