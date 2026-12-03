---
id: bloodlust
title_en: Bloodlust
section: features/actions
source_url: https://bg3.wiki/wiki/Bloodlust
source_revision: 442266
source_lastmod: '2026-11-28T13:27:36Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Bugs
uids:
- Target_BloodLust_RedCap
- Target_LOW_BlushingMermaid_Redcap_Bloodlust
properties:
  Cost: Action
  'Healing: 3~18': 3d6 Healing (If the target creature lands a killing blow)
  Details:
  - 'Range: 12 m (40 ft)'
  - 'Targets: 1 redcap armed with a weapon'
  - 'Recharge: Once per combat'
  - Concentration
---

# Bloodlust

> This article is about the redcap class action. For the elixir that grants an action on kill, see [Elixir of Bloodlust](../../items/consumables/elixir-of-bloodlust.md).

**Bloodlust** is a [redcap](../../races/redcap.md) action which grants the [Bloodlust](../../conditions/bloodlust-condition.md) condition to one of its allies.

## Description

The redcap's bloodthirsty cries fill one of its allies with bloodlust. It heals when it kills a creature and can attack three times.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Healing: 3~18**: 3d6 [Healing](../../core-rules/healing.md) (If the target creature lands a killing blow)
- **Details**
  - Range: 12 m (40 ft)
  - Targets: 1 [redcap](../../races/redcap.md) armed with a weapon
  - Recharge: Once per combat
  - [Concentration](../../core-rules/concentration.md)

## Technical details

UIDs

`Target_BloodLust_RedCap`

`Target_LOW_BlushingMermaid_Redcap_Bloodlust`

Spell flags

[HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md), [IsConcentration](../../spells/technical/isconcentration-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsSpell](../../spells/technical/isspell-spell-flag.md)

## Grants:

- [Multiattack](multiattack-redcap.md)

## Condition: Bloodlust

**[Bloodlust](../../conditions/bloodlust-condition.md)**

Duration: 5 turns

- Creature can attack three times. It regains 3d8 [Hit Points](../../core-rules/hit-points.md) if it lands a killing blow.

## How to learn

Used by creatures: [Redcap Blood Sage](../../creatures/redcap-blood-sage.md) and [Redcap Mystic Cannoneer](../../creatures/redcap-mystic-cannoneer.md)

## Notes

- This action is technically a spell and can be countered with [Counterspell](../../spells/level-3/counterspell.md).

## Bugs

- The version of this action used by Redcap Blood Sages in the [Sunlit Wetlands](../../locations/sunlit-wetlands.md) can be cast while affected by [Calm Emotions](../../spells/level-2/calm-emotions.md), while the version used by Redcap Mystic Cannoneers in [The Blushing Mermaid](../../locations/the-blushing-mermaid.md) cannot.
  - Both versions can be cast on a target affected by Calm Emotions.
