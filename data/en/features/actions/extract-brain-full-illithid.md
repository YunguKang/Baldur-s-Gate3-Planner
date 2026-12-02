---
id: extract-brain-full-illithid
title_en: Extract Brain (Full-illithid)
section: features/actions
source_url: https://bg3.wiki/wiki/Extract_Brain_(Full-illithid)
source_revision: 418333
source_lastmod: '2026-11-28T13:28:53Z'
retrieved: '2026-12-01'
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
  'Damage: 55~100 + modifiers': 5d10 + 50 + Strength or Dexterity modifier Piercing
  'Healing: 6~36': 6d6 Healing
  Details:
  - Melee Spell Attack Roll
  - 'Melee: 1.5 m (5 ft)'
  - 'Targets: Stunned, prone, sleeping, or unconscious creature'
  - 'Recharge: Per turn'
---

# Extract Brain (Full-illithid)

> This article is about the version of the ability granted to players after undergoing complete ceremorphosis. For the version used by mind flayer NPCs, see [Extract Brain](https://bg3.wiki/wiki/Extract_Brain).

**Extract Brain** is an action action and [illithid power](../illithid-powers/illithid-powers.md) available to [Full-illithids](../../races/full-illithid.md). This ability lets a mind flayer try to extract the brain of an unconscious or stunned creature, dealing massive damage and healing itself.

## Description

Lobotomize a nearby creature that is [Stunned](../../conditions/technical/stunned-status-group.md), [Prone](../../conditions/technical/prone-status-group.md), [Sleeping](../../conditions/technical/sg-sleeping.md), or [Unconscious](../../conditions/technical/unconscious-status-group.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 55~100 + modifiers**: 5d10 + 50 + [Strength or Dexterity modifier](../../equipment/weapon-properties/finesse.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Healing: 6~36**: 6d6 [Healing](../../core-rules/healing.md)
- **Details**
  - Melee Spell [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)
  - Targets: [Stunned](../../conditions/technical/stunned-status-group.md), [prone](../../conditions/technical/prone-status-group.md), [sleeping](../../conditions/technical/sg-sleeping.md), or [unconscious](../../conditions/technical/unconscious-status-group.md) creature
  - Recharge: Per turn

## Technical details

UID

`Target_ExtractBrain_Mindflayer`

Spell flags

[IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## How to learn

Used by creatures: [Full-illithid](../../races/full-illithid.md)

## Notes

- Compared with [Extract Brain](https://bg3.wiki/wiki/Extract_Brain), the NPC variant of this action, this version can additionally target [Prone](../../conditions/prone.md) creatures. It also does 5d10 + 50 [Piercing](../../core-rules/damage-types/piercing.md) instead of 10d10 [Piercing](../../core-rules/damage-types/piercing.md) damage.
