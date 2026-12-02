---
id: ghoulish-touch
title_en: Ghoulish Touch
section: spells/level-1
source_url: https://bg3.wiki/wiki/Ghoulish_Touch
source_revision: 344229
source_lastmod: '2026-11-28T13:27:13Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Level 1 Spells
- Necromancy spells
- Actions
- Sources of Necrotic damage
- Bugs
uids:
- Target_MAG_Myrkulites_GhoulTouch
properties:
  Cost: Action
  'Damage: 2~12': 2d6 Necrotic
  Details:
  - Attack Roll
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Long rest'
---

# Ghoulish Touch

**Ghoulish Touch** is a [level 1 necromancy spell](../spells.md). This spell is only found granted by [Ring of Exalted Marrow](../../equipment/rings/ring-of-exalted-marrow.md). It allows the user to attack a target and possibly [Paralyse](../../conditions/paralysed.md) them.

## Description

Lash out with deadly claws and possibly [Paralyse](../../conditions/paralysed.md) the target.

Elves and undead cannot be Paralysed by this attack.*[See: Bugs]*

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~12**: 2d6 [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)
  - Recharge: [Long rest](../../core-rules/resting.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_MAG_Myrkulites_GhoulTouch`

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Paralysed

**[Paralysed](../../conditions/paralysed.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 13)

- Affected entity can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).
- Attacks against the entity are always [critical hits](../../core-rules/critical-hit.md) if the attacker is within 3 m (10 ft).
- Attack rolls against the entity have [Advantage](../../core-rules/advantage.md).
- Affected entity automatically fails all [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).

## How to learn

Granted by items:

- [Ring of Exalted Marrow](../../equipment/rings/ring-of-exalted-marrow.md) (Recharge: [Long rest](../../core-rules/resting.md))

## Bugs

- Contrary to the tooltip, elves and undead can be paralysed.
