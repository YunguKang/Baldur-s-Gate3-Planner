---
id: phantasms
title_en: Phantasms
section: features/actions
source_url: https://bg3.wiki/wiki/Phantasms
source_revision: 296394
source_lastmod: '2026-11-28T13:27:36Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Movement-expending actions
- Summoning actions
uids:
- Target_Cloaker_Phantasms
- Target_Cloaker_Phantasms2
- Target_Cloaker_Phantasms3
- Target_Cloaker_Phantasms4_Hardcore
properties:
  Cost: Action + 15 m (50 ft) Movement Speed
  Details:
  - 'Range: 100 m (333 ft)'
  - 'Recharge: Per combat'
---

# Phantasms

**Phantasms** is an action available to [Cloakers](../../races/cloaker.md) that lets them summon up to three illusory duplicates of themselves at the start of combat. On [Tactician](../../core-rules/difficulty.md) difficulty, the number of illusions is increased to four.

## Description

Fill the shadows with three illusory duplicates of yourself that can hurt and [Frighten](../../conditions/frightened.md) creatures with their haunting [Moans](moan.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + 15 m (50 ft) [Movement Speed](../../core-rules/resources.md)
- **Details**
  - Range: 100 m (333 ft)
  - Recharge: Per combat

## Technical details

UIDs

`Target_Cloaker_Phantasms`

Initial action which summons 1 illusion

`Target_Cloaker_Phantasms2`

Free follow up action that summons a second illusion

`Target_Cloaker_Phantasms3`

Free follow up action that summons a third illusion

`Target_Cloaker_Phantasms4_Hardcore`

Free Tactician-exclusive follow up action that summons a fourth illusion

Spell flags

CannotTargetCharacter, CannotTargetItems

## Creature: Phantasm

| [STR](../../core-rules/abilities/strength.md) **18** (+4) | [DEX](../../core-rules/abilities/dexterity.md) **16** (+3) | [CON](../../core-rules/abilities/constitution.md) **15** (+2) | [INT](../../core-rules/abilities/intelligence.md) **12** (+1) | [WIS](../../core-rules/abilities/wisdom.md) **13** (+1) | [CHA](../../core-rules/abilities/charisma.md) **14** (+2) |
|---|---|---|---|---|---|
| Duration | Duration | Duration | 20 turns | 20 turns | 20 turns |
| Hit Points | Hit Points | Hit Points | 56 | 56 | 56 |
| Armour Class | Armour Class | Armour Class | 11 | 11 | 11 |
| Movement Speed | Movement Speed | Movement Speed | 16 m (53 ft) | 16 m (53 ft) | 16 m (53 ft) |
| Size | Size | Size | Tiny | Tiny | Tiny |

- **[Fly](fly-class-action.md) (Movement Speed (Half cost))**: Fly to a target position

- **[Moan](moan.md) (Action)**: Produce a piercing moan and Frighten nearby creatures.

## How to learn

Used by creatures: [Cloaker](../../races/cloaker.md)
