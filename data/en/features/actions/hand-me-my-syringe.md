---
id: hand-me-my-syringe
title_en: Hand Me My Syringe
section: features/actions
source_url: https://bg3.wiki/wiki/Hand_Me_My_Syringe
source_revision: 288849
source_lastmod: '2026-11-28T13:26:17Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
uids:
- Target_SurgeryEnabler_Syringe_Nurse
properties:
  Cost: Action
  Details:
  - 'Melee: 1.5 m (5 ft)'
  - 'Targets: Malus Thorm'
  - 'Recharge: Per turn'
---

# Hand Me My Syringe

**Hand Me My Syringe** is a class action used by [Sister Anya](https://bg3.wiki/wiki/Sister_Anya) that allows [Malus Thorm](../../creatures/malus-thorm.md) to cast [This Won't Hurt A Bit](this-wont-hurt-a-bit.md). This action is only available after Malus Thorm [Requests Surgical Instrument](request-surgical-instrument.md) from her.

## Description

Equips the Surgeon with a crusty, rusted syringe, allowing him to cast [This Won't Hurt A Bit](this-wont-hurt-a-bit.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Melee: 1.5 m (5 ft)
  - Targets: Malus Thorm
  - Recharge: Per turn

## Technical details

UID

`Target_SurgeryEnabler_Syringe_Nurse`

Spell flags

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Grants:

- [This Won't Hurt A Bit](this-wont-hurt-a-bit.md)

## Condition: Instrument of Loss: Syringe

**[Instrument of Loss: Syringe](../../conditions/instrument-of-loss-syringe.md)**

Duration: 1 turn

- The Surgeon can use its implement to [Inject](this-wont-hurt-a-bit.md) a patient.

## How to learn

Used by creatures: [Sister Anya](https://bg3.wiki/wiki/Sister_Anya)

## Notes

- Additionally, this action dispels [incapacitating](../../conditions/technical/incapacitated-status-group.md), [frightening](../../conditions/technical/frightened-status-group.md), and [prone](../../conditions/technical/prone-status-group.md) conditions from Malus Thorm.
