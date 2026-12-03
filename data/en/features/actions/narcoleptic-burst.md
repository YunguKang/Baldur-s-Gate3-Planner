---
id: narcoleptic-burst
title_en: Narcoleptic Burst
section: features/actions
source_url: https://bg3.wiki/wiki/Narcoleptic_Burst
source_revision: 377073
source_lastmod: '2026-11-28T13:29:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
uids:
- Projectile_NarcolepticBurst
properties:
  Details:
  - WIS Save (DC 15)
  - 'AoE: 6 m (20 ft) Radius'
  - 'Targets: Creatures'
---

# Narcoleptic Burst

**Narcoleptic Burst** is a free action used by [Soporific Rats](../../creatures/soporific-rat.md). On death, these rats explode, potentially putting nearby creatures asleep.

## Description

Explode upon death, releasing toxins that put nearby creatures to [Sleep](../../conditions/sleeping.md).

## Properties

- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 15)
  - AoE: 6 m (20 ft) Radius
  - Targets: Creatures

## Technical details

UID

`Projectile_NarcolepticBurst`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Sleeping

**[Sleeping](../../conditions/sleeping.md)**

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 15)

- A sleeping creature cannot move or act.
- Moreover, the creature automatically fails [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- [Attack Rolls](../../core-rules/attacks.md) against it have [Advantage](../../core-rules/advantage.md), and any attack that hits the creature is a [critical hit](../../core-rules/critical-hit.md) if the attacker is within 1.5 m (5 ft) of the creature.
- Removed by taking damage, becoming [Wet](../../conditions/wet.md), receiving [Help](help.md) or being [Shoved](shove.md).

## How to learn

Used by creatures: [Soporific Rat](../../creatures/soporific-rat.md)
