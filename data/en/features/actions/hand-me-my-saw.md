---
id: hand-me-my-saw
title_en: Hand Me My Saw
section: features/actions
source_url: https://bg3.wiki/wiki/Hand_Me_My_Saw
source_revision: 288846
source_lastmod: '2026-11-28T13:26:17Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
uids:
- Target_SurgeryEnabler_Bonesaw_Nurse
properties:
  Cost: Action
  Details:
  - 'Melee: 1.5 m (5 ft)'
  - 'Targets: Malus Thorm'
  - 'Recharge: Per turn'
---

# Hand Me My Saw

**Hand Me My Saw** is a class action used by [Sister Hunna](https://bg3.wiki/wiki/Sister_Hunna) that allows [Malus Thorm](../../creatures/malus-thorm.md) to cast [Bloody Bonesaw](bloody-bonesaw.md). This action is only available after Malus Thorm [Requests Surgical Instrument](request-surgical-instrument.md) from her.

## Description

Equips the Surgeon with a gory, jagged bonesaw, allowing him to cast [Bloody Bonesaw](bloody-bonesaw.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Melee: 1.5 m (5 ft)
  - Targets: Malus Thorm
  - Recharge: Per turn

## Technical details

UID

`Target_SurgeryEnabler_Bonesaw_Nurse`

Spell flags

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Grants:

- [Bloody Bonesaw](bloody-bonesaw.md)

## Condition: Instrument of Loss: Bonesaw

**[Instrument of Loss: Bonesaw](../../conditions/instrument-of-loss-bonesaw.md)**

Duration: 1 turn

- The Surgeon can use its implement to [Bonesaw](bloody-bonesaw.md) a patient.

## How to learn

Used by creatures: [Sister Hunna](https://bg3.wiki/wiki/Sister_Hunna)

## Notes

- Additionally, this action dispels [incapacitating](../../conditions/technical/incapacitated-status-group.md), [frightening](../../conditions/technical/frightened-status-group.md), and [prone](../../conditions/technical/prone-status-group.md) conditions from Malus Thorm.
