---
id: paralysing-critical
title_en: Paralysing Critical
section: features/passive
source_url: https://bg3.wiki/wiki/Paralysing_Critical
source_revision: 432944
source_lastmod: '2026-11-28T13:25:11Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Passive item features
- Passive features
uids:
- MAG_TWN_Surgeon_ParalyzingCritical_Passive
- Interrupt_MAG_ParalyzingCritical
properties:
  _: 'Recharge: Long rest'
---

# Paralysing Critical

**Paralysing Critical** is a passive feature/reaction granted by the [Surgeon's Subjugation Amulet](../../equipment/amulets/surgeons-subjugation-amulet.md) that allows the wearer to paralyse a humanoid after landing a critical hit.

## Description

Once per [Long Rest](../../core-rules/resting.md), when scoring a [Critical Hit](../../core-rules/critical-hit.md) on a [humanoid](../../lists/list-of-creature-types.md), the wearer can [Paralyse](../../conditions/paralysed.md) the target for 2 turns.

## Properties

- **Details**

- Recharge: [Long rest](../../core-rules/resting.md)

## Technical details

UID

`MAG_TWN_Surgeon_ParalyzingCritical_Passive`

Property flags: OncePerLongRest

Stats functor context: `OnCreate;OnLongRest`

## Reaction: Paralysing Critical

Paralysing Critical

Once per [Long Rest](../../core-rules/resting.md), when scoring a [Critical Hit](../../core-rules/critical-hit.md) on a humanoid, you can [Paralyse](../../conditions/paralysed.md) the target for 2 turns.

- Targets: Enemy
- Recharge: [Long rest](../../core-rules/resting.md)
- Ask
- UID `Interrupt_MAG_ParalyzingCritical`

## Condition: Paralysed

**[Paralysed](../../conditions/paralysed.md)**

Duration: 2 turns

- Affected entity can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).
- Attacks against the entity are always [critical hits](../../core-rules/critical-hit.md) if the attacker is within 3 m (10 ft).
- Attack rolls against the entity have [Advantage](../../core-rules/advantage.md).
- Affected entity automatically fails all [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).

## How to learn

Granted by the equipment:

- [Surgeon's Subjugation Amulet](../../equipment/amulets/surgeons-subjugation-amulet.md)
