---
id: natural-recovery
title_en: Natural Recovery
section: features/actions
source_url: https://bg3.wiki/wiki/Natural_Recovery
source_revision: 428898
source_lastmod: '2026-11-28T13:21:31Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Resource replenishing actions
uids:
- Shout_NaturalRecovery
- Shout_NaturalRecovery_1
- Shout_NaturalRecovery_2
- Shout_NaturalRecovery_3
- Shout_NaturalRecovery_4
- Shout_NaturalRecovery_5
properties:
  Cost: Action + Natural Recovery Charge
  Details: 'Range: Self'
---

# Natural Recovery

> See also: [Arcane Recovery](arcane-recovery.md) and [Create Spell Slot](create-spell-slot.md)

**Natural Recovery** is a [Circle of the Land](../../classes/subclasses/circle-of-the-land.md) druid class action. This ability allows these druids to replenish a number of spell slots each long rest.

## Description

Replenish expended [Spell Slots](../../spells/spells.md) while out of combat.

Available only out of combat.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Natural Recovery Charge](../other/natural-recovery-charge.md)
- **Details**: Range: Self

## At higher levels

- At level 3, unlock the ability to spend an [Action](../../core-rules/resources.md) + 2 [Natural Recovery Charges](../other/natural-recovery-charge.md) to replenish a [Level 2 Spell Slot](../../spells/spells.md).
- At level 5, unlock the ability to spend an [Action](../../core-rules/resources.md) + 3 [Natural Recovery Charges](../other/natural-recovery-charge.md) to replenish a [Level 3 Spell Slot](../../spells/spells.md).
- At level 7, unlock the ability to spend an [Action](../../core-rules/resources.md) + 4 [Natural Recovery Charges](../other/natural-recovery-charge.md) to replenish a [Level 4 Spell Slot](../../spells/spells.md).
- At level 9, unlock the ability to spend an [Action](../../core-rules/resources.md) + 5 [Natural Recovery Charges](../other/natural-recovery-charge.md) to replenish a [Level 5 Spell Slot](../../spells/spells.md).

## Technical details

UIDs

`Shout_NaturalRecovery`

Container ability

`Shout_NaturalRecovery_1`

Version to restore level 1 slot

`Shout_NaturalRecovery_2`

Version to restore level 2 slot

`Shout_NaturalRecovery_3`

Version to restore level 3 slot

`Shout_NaturalRecovery_4`

Version to restore level 4 slot

`Shout_NaturalRecovery_5`

Version to restore level 5 slot

Spell flags

[IsLinkedSpellContainer](../../spells/technical/islinkedspellcontainer-spell-flag.md)

## How to learn

Classes:

- Class level 2: [Circle of the Land](../../classes/subclasses/circle-of-the-land.md)

## Notes

- A Circle of the Land druid receives a number of [Natural Recovery Charges](../other/natural-recovery-charge.md) equal to class level divided by two, rounded up. For example, a level 5 druid will have 3 [Natural Recovery Charges](../other/natural-recovery-charge.md) total.
- These charges replenish after a long rest.
- Recovering a spell slot costs a number of charges equal to the spell level. For example, recovering a [Level 3 Spell Slot](../../spells/spells.md) costs 3 [Natural Recovery Charges](../other/natural-recovery-charge.md).
- The maximum spell level that can be replenished is capped at level 5 even though a level 11 or 12 druid will have 6 total charges.
- Unlike [Create Spell Slot](create-spell-slot.md), this action cannot add new spell slots, only replenish expended slots.
