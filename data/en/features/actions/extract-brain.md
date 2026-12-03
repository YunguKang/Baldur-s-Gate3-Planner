---
id: extract-brain
title_en: Extract Brain
section: features/actions
source_url: https://bg3.wiki/wiki/Extract_Brain
source_revision: 418332
source_lastmod: '2026-11-28T13:25:26Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee spell attacks
- Actions
- Sources of Piercing damage
uids:
- Target_ExtractBrain_Mindflayer
properties:
  Cost: Action
  'Damage: 10~100 + modifiers': 10d10 + Strength or Dexterity modifier Piercing
  'Healing: 6~36': 6d6 Healing
  Details:
  - Melee Spell Attack Roll
  - 'Melee: 1.5 m (5 ft)'
  - 'Targets: Stunned or unconscious creature that is not Prone'
  - 'Recharge: Per turn'
---

# Extract Brain

> This article is about the NPC version of the ability. For the version granted to players after undergoing complete ceremorphosis, see [Extract Brain (Full-illithid)](extract-brain-full-illithid.md).

**Extract Brain** is an action available to [mind flayers](../../races/mind-flayer.md). This ability lets a mind flayer try to extract the brain of an unconscious or stunned creature, dealing massive damage and healing itself.

## Description

Try to extract the brain of a [Stunned](../../conditions/technical/stunned-status-group.md) or [Unconscious](../../conditions/technical/unconscious-status-group.md) creature.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 10~100 + modifiers**: 10d10 + [Strength or Dexterity modifier](../../equipment/weapon-properties/finesse.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Healing: 6~36**: 6d6 [Healing](../../core-rules/healing.md)
- **Details**
  - Melee Spell [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)
  - Targets: [Stunned](../../conditions/technical/stunned-status-group.md) or [unconscious](../../conditions/technical/unconscious-status-group.md) creature that is not [Prone](../../conditions/prone.md)
  - Recharge: Per turn

## Technical details

UID

`Target_ExtractBrain_Mindflayer`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## How to learn

Used by creatures: [Illithid Arcanist](../../creatures/illithid-arcanist.md), [Mind Flayer](https://bg3.wiki/wiki/Mind_Flayer), [Omeluum](../../creatures/omeluum.md), and [The Emperor](../../creatures/the-emperor.md)
