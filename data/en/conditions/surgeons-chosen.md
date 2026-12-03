---
id: surgeons-chosen
title_en: Surgeon's Chosen
section: conditions
source_url: https://bg3.wiki/wiki/Surgeon's_Chosen
source_revision: 447952
source_lastmod: '2026-11-28T13:54:59Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- Has tick type
- Has stack type
- Has stack priority
- Has status properties
- Conditions
uids:
- SURGEON_NURSE_REQUEST_BUFF
- NURSE_REQUEST_BUFF
---

# Surgeon's Chosen

**Surgeon's Chosen**

- Carrying the implement requested by the Surgeon to complete its surgery.
- The nurse gains a +4 bonus to [Armour Class](../core-rules/armour-class.md).

## Technical details

UID

`SURGEON_NURSE_REQUEST_BUFF`

[Stack ID](../core-rules/conditions.md): `NURSE_REQUEST_BUFF`

[Loses duration](../core-rules/conditions.md): start of turn

[If already applied](../core-rules/conditions.md): do not apply

[Stack priority](../core-rules/conditions.md): 0

[More properties](../core-rules/conditions.md): [ForceOverhead](technical/status-properties-forceoverhead.md), [TickingWithSource](technical/status-properties-tickingwithsource.md)

## Grants:

- **[Hand Me My Saw](../features/actions/hand-me-my-saw.md) (Action)**: Equips the Surgeon with a gory, jagged bonesaw, allowing him to cast [Bloody Bonesaw](../features/actions/bloody-bonesaw.md). (Recharge: Per turn.)

- **[Hand Me My Syringe](../features/actions/hand-me-my-syringe.md) (Action)**: Equips the Surgeon with a crusty, rusted syringe, allowing him to cast [This Won't Hurt A Bit](../features/actions/this-wont-hurt-a-bit.md). (Recharge: Per turn.)

- **[Hand Me My Trepan](../features/actions/hand-me-my-trepan.md) (Bonus Action)**: Equips the Surgeon with a poisonous trepan, allowing him to cast [Terror Trepan](../features/actions/terror-trepan.md). (Recharge: Per turn.)

- **[Hand Me My Leech](../features/actions/hand-me-my-leech.md) (Bonus Action)**: Equips the Surgeon with a bloated, biting leech, allowing him to cast [Leech](../features/actions/lethal-leech.md). (Recharge: Per turn.)

## Notes

- This condition can be removed by disarming the affected nurse.

## Sources of Surgeon's Chosen

- [Request Surgical Instrument](../features/actions/request-surgical-instrument.md)
