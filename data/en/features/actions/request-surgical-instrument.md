---
id: request-surgical-instrument
title_en: Request Surgical Instrument
section: features/actions
source_url: https://bg3.wiki/wiki/Request_Surgical_Instrument
source_revision: 314335
source_lastmod: '2026-11-28T13:26:17Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
uids:
- Target_SurgeryInstruRequest_Surgeon
properties:
  Cost: Bonus Action
  Details:
  - 'Range: 8 m (27 ft)'
  - 'Targets: Zealous Assistant with equipped surgical instrument'
  - 'Recharge: Per turn'
---

# Request Surgical Instrument

**Request Surgical Instrument** is a class action used by [Malus Thorm](../../creatures/malus-thorm.md) that allows him to ask one of his [undead assistants](../../creatures/zealous-assistant.md) for a surgical tool. The targeted nurse can then spend an [Action](../../core-rules/resources.md) to equip Malus Thorm with an instrument he can use to make a powerful attack the following turn.

## Description

Request a tool for advanced surgery.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Details**
  - Range: 8 m (27 ft)
  - Targets: [Zealous Assistant](../../creatures/zealous-assistant.md) with equipped surgical instrument
  - Recharge: Per turn

## Technical details

UID

`Target_SurgeryInstruRequest_Surgeon`

Spell flags

CannotTargetTerrain, [HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## Grants:

- [Hand Me My Saw](hand-me-my-saw.md)
- [Hand Me My Syringe](hand-me-my-syringe.md)
- [Hand Me My Trepan](hand-me-my-trepan.md)
- [Hand Me My Leech](hand-me-my-leech.md)

## Condition: Surgeon's Chosen

**[Surgeon's Chosen](../../conditions/surgeons-chosen.md)**

Duration: 1 turn

- Carrying the implement requested by the Surgeon to complete its surgery.
- The nurse gains a +4 bonus to [Armour Class](../../core-rules/armour-class.md).

## How to learn

Used by creatures: [Malus Thorm](../../creatures/malus-thorm.md)

## Notes

- The targeted nurse gains [Surgeon's Chosen](../../conditions/surgeons-chosen.md) which unlocks an action based on the different surgical instrument each nurse carries:
  - [Sister Hunna](https://bg3.wiki/wiki/Sister_Hunna) gains [Hand Me My Saw](hand-me-my-saw.md) which grants [Bloody Bonesaw](bloody-bonesaw.md) to Malus
  - [Sister Anya](https://bg3.wiki/wiki/Sister_Anya) gains [Hand Me My Syringe](hand-me-my-syringe.md) which grants [This Won't Hurt A Bit](this-wont-hurt-a-bit.md) to Malus
  - [Sister Vanessa](https://bg3.wiki/wiki/Sister_Vanessa) gains [Hand Me My Trepan](hand-me-my-trepan.md) which grants [Terror Trepan](terror-trepan.md) to Malus
  - [Sister Geanne](https://bg3.wiki/wiki/Sister_Geanne) gains [Hand Me My Leech](hand-me-my-leech.md) which grants [Lethal Leech](lethal-leech.md) to Malus
- The [Surgeon's Chosen](../../conditions/surgeons-chosen.md) buff additionally has an unlisted +4 bonus to [Armour Class](../../core-rules/armour-class.md).
