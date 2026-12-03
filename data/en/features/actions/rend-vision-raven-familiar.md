---
id: rend-vision-raven-familiar
title_en: Rend Vision (Raven Familiar)
section: features/actions
source_url: https://bg3.wiki/wiki/Rend_Vision_(Raven_Familiar)
source_revision: 422289
source_lastmod: '2026-11-28T13:25:29Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Piercing damage
uids:
- Target_RendVision_RavenFamiliar_Summon
properties:
  Cost: Action
  'Damage: 1': 1 Piercing
  Details:
  - Melee Unarmed Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Rend Vision (Raven Familiar)

> This article is about the attack used by raven familiars. For other versions, see [Rend Vision (disambiguation)](../../disambiguation/rend-vision-disambiguation.md).

**Rend Vision** is a [Find Familiar: Raven](../../spells/level-1/find-familiar-raven.md) action. It is a melee attack that deals minimal piercing damage and blinds the target.

## Description

Attack a creature's eyes and [Blind](../../conditions/blinded.md) it.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1**: 1 [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_RendVision_RavenFamiliar_Summon`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Blinded

**[Blinded](../../conditions/blinded.md)**

Duration: 1 turn

- Has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md). Range of attacks and spells reduced to 3 m (10 ft).
- Attack Rolls against Blinded creatures have [Advantage](../../core-rules/advantage.md).

## How to learn

Used by creatures: [Quothe](../../creatures/quothe.md)

## Notes

- There is no [saving throw](../../core-rules/saving-throws.md) to avoid the [Blinded](../../conditions/blinded.md) effect. The attack merely needs to hit for the effect to be applied.
- Unlike the [Wild Shape version](rend-vision-dire-raven.md), the duration of [Blinded](../../conditions/blinded.md) is less than one full combat round; it ends at the start of the (blinded) enemy's [turn](../../core-rules/turn-based-mode.md).
