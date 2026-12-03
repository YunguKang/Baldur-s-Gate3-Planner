---
id: morphic-brine-explosion
title_en: Morphic Brine Explosion
section: features/actions
source_url: https://bg3.wiki/wiki/Morphic_Brine_Explosion
source_revision: 331750
source_lastmod: '2026-11-28T13:27:35Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Sources of Acid damage
uids:
- Projectile_DeathBurst_IntellectDevourer
properties:
  Details:
  - 'DEX Save (DC 14) (On Save: Targets still take half damage.)'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Creates Area: Caustic Brine'
---

# Morphic Brine Explosion

**Morphic Brine Explosion** is a class action available only to [Intellect Gluttons](../../creatures/intellect-glutton.md). They uses this ability to explode when it dies.

## Description

Shower nearby creatures in morphic brine that deals damage and coats surfaces.

## Properties

Damage: 8~488d6 [Acid](../../core-rules/damage-types/acid.md)

- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14) (On Save: Targets still take half damage.)
  - AoE: 3 m (10 ft) Radius
  - Creates Area: Caustic Brine

## Technical details

UID

`Projectile_DeathBurst_IntellectDevourer`

Spell flags

[CanAreaDamageEvade](../../spells/technical/canareadamageevade-spell-flag.md), [IsTrap](../../spells/technical/istrap-spell-flag.md)

## Area: Caustic Brine

**[Caustic Brine](../../core-rules/surfaces/caustic-brine.md)**Duration: 3 turnsAoE: 3 m (10 ft) Radius A pungent odour and acidic heat rise from this peculiar liquid. Deals 1d4 [Acid](../../core-rules/damage-types/acid.md) damage per turn. Type: [Surface](../../core-rules/areas.md) Condition: Caustic Brine **[Caustic Brine](../../conditions/caustic-brine-condition.md)**Duration: Whilst on surface • Takes 1d4 [Acid](../../core-rules/damage-types/acid.md) damage per turn.

## How to learn

Used by creatures: [Intellect Glutton](../../creatures/intellect-glutton.md)
