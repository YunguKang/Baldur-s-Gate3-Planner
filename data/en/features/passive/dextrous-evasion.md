---
id: dextrous-evasion
title_en: Dextrous Evasion
section: features/passive
source_url: https://bg3.wiki/wiki/Dextrous_Evasion
source_revision: 425380
source_lastmod: '2026-11-28T13:25:20Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Passive item features
- Bugs
- Passive features
uids:
- MAG_DexteritySavingThrow_Evasion
- Interrupt_RingOfEvasion
---

# Dextrous Evasion

**Dextrous Evasion** is a passive feature/reaction that lets the wearer force a successful dexterity saving throw.

## Description

When you fail a [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throw](../../core-rules/saving-throws.md), you can use your [Reaction](../../core-rules/resources.md) to succeed instead.

## Technical details

UID

`MAG_DexteritySavingThrow_Evasion`

## Reaction: Ring of Evasion

Ring of Evasion (Reaction)

When you make a Dexterity [Saving Throw](../../core-rules/saving-throws.md), you can use your reaction to succeed instead.

- Targets: Self
- Ask
- UID `Interrupt_RingOfEvasion`

## How to learn

Granted by the equipment:

- [Ring of Evasion](../../equipment/rings/ring-of-evasion.md)

## Bugs

- The description for *Dextrous Evasion* in-game is incorrect. It states "When you make" instead of "When you fail" a Dexterity saving throw.
- This reaction is not triggered by saving throws originating from surfaces such as [Ice](../../core-rules/surfaces/ice.md) or areas like [Wall of Fire](https://bg3.wiki/wiki/Wall_of_Fire_(area)).
- As this reaction simply sets the wearer's saving throw roll to 20, if the save DC is higher than 20, they will still fail the save.
