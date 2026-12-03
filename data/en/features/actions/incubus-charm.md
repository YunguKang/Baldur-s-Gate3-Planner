---
id: incubus-charm
title_en: Incubus Charm
section: features/actions
source_url: https://bg3.wiki/wiki/Incubus_Charm
source_revision: 287548
source_lastmod: '2026-11-28T13:28:07Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Wisdom saving throws
- Actions
uids:
- Target_FiendishCharm_Incubus
properties:
  Cost: Action
  Details:
  - WIS Save
  - 'Range: 18 m (60 ft)'
---

# Incubus Charm

**Incubus Charm** is a class action available only to [Haarlep](../../creatures/haarlep.md). It allows him to charm a humanoid enemy, forcing it to fight alongside him.

## Description

Magically [Charm](../../conditions/incubus-charmed.md) a humanoid.

An afflicted target can repeat the [Saving Throw](../../core-rules/saving-throws.md) each time they take damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md)
  - Range: 18 m (60 ft)

## Technical details

UID

`Target_FiendishCharm_Incubus`

Spell flags

[HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Incubus Charmed

**[Incubus Charmed](../../conditions/incubus-charmed.md)**

Duration: 3 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- You are charmed by a devil and must support it in battle. You can make another [Saving Throw](../../core-rules/saving-throws.md) against this effect after taking damage.

## How to learn

Used by creatures: [Haarlep](../../creatures/haarlep.md)
