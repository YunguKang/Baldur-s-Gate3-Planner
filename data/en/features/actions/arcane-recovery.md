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

**Arcane Recovery** is a [Wizard](https://bg3.wiki/wiki/Wizard) class action. This ability allows you to regain half your wizard level, rounded up, in spell slots once per day.

## Description

Replenish [Spell Slots](https://bg3.wiki/wiki/Spells#Spell_Slots) while out of combat. You cannot restore spell slots above 5th level.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Arcane Recovery Charge](https://bg3.wiki/wiki/Arcane_Recovery_Charge)
- **Details**: Range: Self

## At higher levels

- At level 3, unlock the ability to spend an [Action](https://bg3.wiki/wiki/Resources#Action) + 2 [Arcane Recovery Charges](https://bg3.wiki/wiki/Arcane_Recovery_Charge) to replenish a [Level 2 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots).
- At level 5, unlock the ability to spend an [Action](https://bg3.wiki/wiki/Resources#Action) + 3 [Arcane Recovery Charges](https://bg3.wiki/wiki/Arcane_Recovery_Charge) to replenish a [Level 3 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots).
- At level 7, unlock the ability to spend an [Action](https://bg3.wiki/wiki/Resources#Action) + 4 [Arcane Recovery Charges](https://bg3.wiki/wiki/Arcane_Recovery_Charge) to replenish a [Level 4 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots).
- At level 9, unlock the ability to spend an [Action](https://bg3.wiki/wiki/Resources#Action) + 5 [Arcane Recovery Charges](https://bg3.wiki/wiki/Arcane_Recovery_Charge) to replenish a [Level 5 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots).

## Technical details

UID

`Shout_ArcaneRecovery`

Spell flags

[IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag))

## How to learn

Classes:

- Class level 1: [Wizard](https://bg3.wiki/wiki/Wizard)

## Notes

- A wizard receives a number of [Arcane Recovery Charges](https://bg3.wiki/wiki/Arcane_Recovery_Charge) equal to class level divided by two, rounded up. For example, a level 5 wizard will have 3 [Arcane Recovery Charges](https://bg3.wiki/wiki/Arcane_Recovery_Charge) total.
- These charges replenish after a long rest.
- Recovering a spell slot costs a number of charges equal to the spell level. For example, recovering a [Level 3 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots) costs 3 [Arcane Recovery Charges](https://bg3.wiki/wiki/Arcane_Recovery_Charge).
- The maximum spell level that can be replenished is capped at level 5 even though a level 11 or 12 wizard will have 6 total charges.
- Unlike [Create Spell Slot](https://bg3.wiki/wiki/Create_Spell_Slot) and elixirs of [Arcane Cultivation](https://bg3.wiki/wiki/Arcane_Cultivation), this action cannot add new spell slots, only replenish expended slots and is depicted in the hotbar by a grey pip changing into blue.
