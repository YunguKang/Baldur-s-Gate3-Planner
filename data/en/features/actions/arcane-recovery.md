---
id: arcane-recovery
title_en: Arcane Recovery
section: features/actions
source_url: https://bg3.wiki/wiki/Arcane_Recovery
source_revision: 428903
source_lastmod: '2026-11-28T13:21:47Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Resource replenishing actions
uids:
- Shout_ArcaneRecovery
properties:
  Cost: Action + Arcane Recovery Charge
  Details: 'Range: Self'
---

# Arcane Recovery

**Arcane Recovery** is a [Wizard](../../classes/wizard.md) class action. This ability allows you to regain half your wizard level, rounded up, in spell slots once per day.

## Description

Replenish [Spell Slots](../../spells/spells.md) while out of combat. You cannot restore spell slots above 5th level.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Arcane Recovery Charge](../other/arcane-recovery-charge.md)
- **Details**: Range: Self

## At higher levels

- At level 3, unlock the ability to spend an [Action](../../core-rules/resources.md) + 2 [Arcane Recovery Charges](../other/arcane-recovery-charge.md) to replenish a [Level 2 Spell Slot](../../spells/spells.md).
- At level 5, unlock the ability to spend an [Action](../../core-rules/resources.md) + 3 [Arcane Recovery Charges](../other/arcane-recovery-charge.md) to replenish a [Level 3 Spell Slot](../../spells/spells.md).
- At level 7, unlock the ability to spend an [Action](../../core-rules/resources.md) + 4 [Arcane Recovery Charges](../other/arcane-recovery-charge.md) to replenish a [Level 4 Spell Slot](../../spells/spells.md).
- At level 9, unlock the ability to spend an [Action](../../core-rules/resources.md) + 5 [Arcane Recovery Charges](../other/arcane-recovery-charge.md) to replenish a [Level 5 Spell Slot](../../spells/spells.md).

## Technical details

UID

`Shout_ArcaneRecovery`

Spell flags

[IsLinkedSpellContainer](../../spells/technical/islinkedspellcontainer-spell-flag.md)

## How to learn

Classes:

- Class level 1: [Wizard](../../classes/wizard.md)

## Notes

- A wizard receives a number of [Arcane Recovery Charges](../other/arcane-recovery-charge.md) equal to class level divided by two, rounded up. For example, a level 5 wizard will have 3 [Arcane Recovery Charges](../other/arcane-recovery-charge.md) total.
- These charges replenish after a long rest.
- Recovering a spell slot costs a number of charges equal to the spell level. For example, recovering a [Level 3 Spell Slot](../../spells/spells.md) costs 3 [Arcane Recovery Charges](../other/arcane-recovery-charge.md).
- The maximum spell level that can be replenished is capped at level 5 even though a level 11 or 12 wizard will have 6 total charges.
- Unlike [Create Spell Slot](create-spell-slot.md) and elixirs of [Arcane Cultivation](../../disambiguation/arcane-cultivation.md), this action cannot add new spell slots, only replenish expended slots and is depicted in the hotbar by a grey pip changing into blue.
