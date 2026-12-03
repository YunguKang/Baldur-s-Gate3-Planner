---
id: hand-me-my-leech
title_en: Hand Me My Leech
section: features/actions
source_url: https://bg3.wiki/wiki/Hand_Me_My_Leech
source_revision: 288842
source_lastmod: '2026-11-28T13:26:17Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
uids:
- Target_SurgeryEnabler_Leech_Nurse
properties:
  Cost: Bonus Action
  Details:
  - 'Melee: 1.5 m (5 ft)'
  - 'Targets: Malus Thorm'
  - 'Recharge: Per turn'
---

# Hand Me My Leech

**Hand Me My Leech** is a class action used by [Sister Geanne](https://bg3.wiki/wiki/Sister_Geanne) that allows [Malus Thorm](../../creatures/malus-thorm.md) to cast [Lethal Leech](lethal-leech.md). This action is only available after Malus Thorm [Requests Surgical Instrument](request-surgical-instrument.md) from her.

## Description

Equips the Surgeon with a bloated, biting leech, allowing him to cast [Leech](lethal-leech.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Details**
  - Melee: 1.5 m (5 ft)
  - Targets: Malus Thorm
  - Recharge: Per turn

## Technical details

UID

`Target_SurgeryEnabler_Leech_Nurse`

Spell flags

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Grants:

- [Lethal Leech](lethal-leech.md)

## Condition: Instrument of Loss: Leech

**[Instrument of Loss: Leech](../../conditions/instrument-of-loss-leech.md)**

Duration: 1 turn

- The Surgeon can use its implement to [Leech](lethal-leech.md) a patient.

## How to learn

Used by creatures: [Sister Geanne](https://bg3.wiki/wiki/Sister_Geanne)

## Notes

- Additionally, this action dispels [incapacitating](../../conditions/technical/incapacitated-status-group.md), [frightening](../../conditions/technical/frightened-status-group.md), and [prone](../../conditions/technical/prone-status-group.md) conditions from Malus Thorm.
