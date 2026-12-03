---
id: hand-me-my-trepan
title_en: Hand Me My Trepan
section: features/actions
source_url: https://bg3.wiki/wiki/Hand_Me_My_Trepan
source_revision: 288848
source_lastmod: '2026-11-28T13:26:17Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
uids:
- Target_SurgeryEnabler_Trepan_Nurse
properties:
  Cost: Bonus Action
  Details:
  - 'Melee: 1.5 m (5 ft)'
  - 'Targets: Malus Thorm'
  - 'Recharge: Per turn'
---

# Hand Me My Trepan

**Hand Me My Trepan** is a class action used by [Sister Vanessa](https://bg3.wiki/wiki/Sister_Vanessa) that allows [Malus Thorm](../../creatures/malus-thorm.md) to cast [Terror Trepan](terror-trepan.md). This action is only available after Malus Thorm [Requests Surgical Instrument](request-surgical-instrument.md) from her.

## Description

Equips the Surgeon with a poisonous trepan, allowing him to cast [Terror Trepan](terror-trepan.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Details**
  - Melee: 1.5 m (5 ft)
  - Targets: Malus Thorm
  - Recharge: Per turn

## Technical details

UID

`Target_SurgeryEnabler_Trepan_Nurse`

Spell flags

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Grants:

- [Terror Trepan](terror-trepan.md)

## Condition: Instrument of Loss: Trepan

**[Instrument of Loss: Trepan](../../conditions/instrument-of-loss-trepan.md)**

Duration: 1 turn

- The Surgeon can use its implement to [Trepan](terror-trepan.md) a patient.

## How to learn

Used by creatures: [Sister Vanessa](https://bg3.wiki/wiki/Sister_Vanessa)

## Notes

- Additionally, this action dispels [incapacitating](../../conditions/technical/incapacitated-status-group.md), [frightening](../../conditions/technical/frightened-status-group.md), and [prone](../../conditions/technical/prone-status-group.md) conditions from Malus Thorm.
