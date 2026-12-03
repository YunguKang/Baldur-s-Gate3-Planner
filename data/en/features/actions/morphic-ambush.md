---
id: morphic-ambush
title_en: Morphic Ambush
section: features/actions
source_url: https://bg3.wiki/wiki/Morphic_Ambush
source_revision: 292703
source_lastmod: '2026-11-28T13:26:51Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
uids:
- Shout_Shapechanger_Doppelganger_Dismiss_Urgent
properties:
  Cost: Bonus Action
  Details:
  - 'Range: Self'
  - 'AoE: 4 m (13 ft) Radius'
  - 'Recharge: Per combat'
---

# Morphic Ambush

**Morphic Ambush** is a class action used by [Doppelgangers](../../races/doppelganger.md). This action causes them to drop their disguise and startle their foes.

## Description

Undergo a shocking transformation to startle your foes. Successfully [Ambushed](../../conditions/ambushed.md) entities are more susceptible to your attacks.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Details**
  - Range: Self
  - AoE: 4 m (13 ft) Radius
  - Recharge: Per combat

## Technical details

UID

`Shout_Shapechanger_Doppelganger_Dismiss_Urgent`

Spell flags

[IgnoreSilence](../../spells/technical/ignoresilence-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## Condition: Ambushed

**[Ambushed](../../conditions/ambushed.md)**

Duration: 2 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 15)

- [Attack Rolls](../../core-rules/attacks.md) against the affected entity have [Advantage](../../core-rules/advantage.md) and it has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Checks](../../core-rules/abilities.md).

- Taking damage or being [Helped](help.md) ends this condition.

## How to learn

Used by creatures: [Doppelganger](../../races/doppelganger.md)
