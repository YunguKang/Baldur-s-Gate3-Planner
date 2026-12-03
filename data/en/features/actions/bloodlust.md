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

> This article is about the redcap class action. For the elixir that grants an action on kill, see [Elixir of Bloodlust](https://bg3.wiki/wiki/Elixir_of_Bloodlust).

**Bloodlust** is a [redcap](https://bg3.wiki/wiki/Redcap) action which grants the [Bloodlust](https://bg3.wiki/wiki/Bloodlust_(condition)) condition to one of its allies.

## Description

The redcap's bloodthirsty cries fill one of its allies with bloodlust. It heals when it kills a creature and can attack three times.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Healing: 3~18**: 3d6 [Healing](https://bg3.wiki/wiki/Healing) (If the target creature lands a killing blow)
- **Details**
  - Range: 12 m (40 ft)
  - Targets: 1 [redcap](https://bg3.wiki/wiki/Redcap) armed with a weapon
  - Recharge: Once per combat
  - [Concentration](https://bg3.wiki/wiki/Concentration)

## Technical details

UIDs

`Target_BloodLust_RedCap`

`Target_LOW_BlushingMermaid_Redcap_Bloodlust`

Spell flags

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Grants:

- [Multiattack](https://bg3.wiki/wiki/Multiattack_(Redcap))

## Condition: Bloodlust

**[Bloodlust](https://bg3.wiki/wiki/Bloodlust_(condition))**

Duration: 5 turns

- Creature can attack three times. It regains 3d8 [Hit Points](https://bg3.wiki/wiki/Hit_points) if it lands a killing blow.

## How to learn

Used by creatures: [Redcap Blood Sage](https://bg3.wiki/wiki/Redcap_Blood_Sage) and [Redcap Mystic Cannoneer](https://bg3.wiki/wiki/Redcap_Mystic_Cannoneer)

## Notes

- This action is technically a spell and can be countered with [Counterspell](https://bg3.wiki/wiki/Counterspell).

## Bugs

- The version of this action used by Redcap Blood Sages in the [Sunlit Wetlands](https://bg3.wiki/wiki/Sunlit_Wetlands) can be cast while affected by [Calm Emotions](https://bg3.wiki/wiki/Calm_Emotions), while the version used by Redcap Mystic Cannoneers in [The Blushing Mermaid](https://bg3.wiki/wiki/The_Blushing_Mermaid) cannot.
  - Both versions can be cast on a target affected by Calm Emotions.
