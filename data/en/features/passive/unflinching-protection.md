---
id: unflinching-protection
title_en: Unflinching Protection
section: features/passive
source_url: https://bg3.wiki/wiki/Unflinching_Protection
source_revision: 425435
source_lastmod: '2026-11-28T13:25:11Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Passive item features
- Bugs
- Passive features
uids:
- MAG_LegendaryProtection_Passive
- Interrupt_LegendaryEvasion_Protection
---

# Unflinching Protection

**Unflinching Protection** is a passive feature/reaction granted by the [Unflinching Protector Amulet](../../equipment/amulets/unflinching-protector-amulet.md). The wearer can use this reaction to cause an attack targeting an ally to miss. This cannot be used against attacks targetting the wearer, only allies.

## Description

When a nearby ally is targeted by an attack of any kind, you can use your [Reaction](../../core-rules/resources.md) to make that attack automatically miss. This effect can only be used once per [Long Rest](../../core-rules/resting.md).*[See: Bugs]*

## Technical details

UID

`MAG_LegendaryProtection_Passive`

## Reaction: Unflinching Protection

Unflinching Protection (Reaction)

When your ally is about to be hit by a foe, you can use your [Reaction](../../core-rules/resources.md) to make it automatically miss. Used once per [Long Rest](../../core-rules/resting.md).

- Targets: Ally
- Recharge: [Long rest](../../core-rules/resting.md)
- Ask
- UID `Interrupt_LegendaryEvasion_Protection`

## How to learn

Granted by the equipment:

- [Unflinching Protector Amulet](../../equipment/amulets/unflinching-protector-amulet.md)

## Bugs

- This reaction still triggers on an attack that is already a miss, wasting the effect.
- Due to a coding error, this reaction only functions once per Long Rest instead of once per Short Rest, and requires the amulet to be unequipped and reequipped to reactivate.
