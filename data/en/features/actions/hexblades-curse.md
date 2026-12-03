---
id: hexblades-curse
title_en: Hexblade's Curse
section: features/actions
source_url: https://bg3.wiki/wiki/Hexblade's_Curse
source_revision: 429840
source_lastmod: '2026-11-28T13:28:47Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Bugs
- Patch 8 content
uids:
- Target_HexbladesCurse
properties:
  Cost: Bonus Action
  Healing: Warlock level + Charisma modifier Healing
  Details:
  - 'Range: 18 m (60 ft)'
  - 'Recharge: Short rest'
---

# Hexblade's Curse

**Hexblade's Curse** is a class action available to [The Hexblade](../../classes/subclasses/the-hexblade.md) warlocks that allows them to curse targets.

## Description

Curse a target. Your damage rolls against the target gain a bonus equal to your [Proficiency bonus](../../core-rules/proficiency.md). The number you need to roll a [Critical Hit](../../core-rules/critical-hit.md) while attacking the target is also reduced by 1.

If the target dies, you regain Warlock level + Charisma modifier [hit points](../../core-rules/hit-points.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Healing**: Warlock level + [Charisma modifier](../../core-rules/abilities/charisma.md) [Healing](../../core-rules/healing.md)
- **Details**
  - Range: 18 m (60 ft)
  - Recharge: [Short rest](../../core-rules/resting.md)

## Technical details

UID

`Target_HexbladesCurse`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Hexblade's Curse

**[Hexblade's Curse](../../conditions/hexblades-curse-condition.md)**

Duration: 10 turns

- Cursed by a Hexblade warlock. The warlock who cursed this entity adds their [proficiency bonus](../../core-rules/proficiency.md) to damage rolls against them. The number they need to [roll](../../core-rules/attacks.md) a [Critical Hit](../../core-rules/critical-hit.md) while attacking this entity is also reduced by 1.

## How to learn

Classes:

- Class level 1: [The Hexblade](../../classes/subclasses/the-hexblade.md)

## Bugs

- A level 1 Warlock with 8 Charisma (-1 Charisma Modifier) will heal for 0 hit points upon target creature death. If the Warlock is [Downed](../../conditions/downed.md) when the healing occurs they will be "revived" with 0 hit points.
