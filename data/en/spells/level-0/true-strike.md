---
id: true-strike
title_en: True Strike
section: spells/level-0
source_url: https://bg3.wiki/wiki/True_Strike
source_revision: 425926
source_lastmod: '2026-11-28T13:21:52Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Cantrips
- Divination spells
- Actions
- Bugs
- Spells that can be cast while silenced
uids:
- Target_TrueStrike
properties:
  Cost: Action
  Details:
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# True Strike

**True Strike** is a [cantrip (Divination)](../spells.md). It gives the caster Advantage on their next Attack Roll against the target.

## Description

Gain [Advantage](../../core-rules/advantage.md) on your next [Attack Roll](../../core-rules/attacks.md).

This spell can be cast while you are [Silenced](../../conditions/silenced.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Range: 18 m (60 ft)
  - [Concentration](../../core-rules/concentration.md)

## Technical details

UID

`Target_TrueStrike`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: True Strike

**[True Strike](../../conditions/true-strike-condition.md)**

Duration: 2 turns

- The spellcaster has [Advantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) against this creature.

## How to learn

Classes:

- Class level 1: [Bard](../../classes/bard.md), [Sorcerer](../../classes/sorcerer.md), [Warlock](../../classes/warlock.md), and [Wizard](../../classes/wizard.md)
- Class level 3: [Arcane Archer](../../classes/subclasses/arcane-archer.md), [Arcane Trickster](../../classes/subclasses/arcane-trickster.md), and [Eldritch Knight](../../classes/subclasses/eldritch-knight.md)

Races:

- Character level 1: [High Elf](../../races/elf.md) and [High Half-Elf](../../races/half-elf.md)

(*Character level* is the sum of all class levels for a multi-classed character.)

Granted by feats: [Magic Initiate: Bard](../../features/passive/magic-initiate-bard.md), [Magic Initiate: Sorcerer](../../features/passive/magic-initiate-sorcerer.md), [Magic Initiate: Warlock](../../features/passive/magic-initiate-warlock.md), and [Magic Initiate: Wizard](../../features/passive/magic-initiate-wizard.md)

Other ways to learn:

- [Mage Breaker](../../features/passive/mage-breaker.md) (Ranger class feature)
- There are no scrolls available for [wizards](../../classes/wizard.md) to [transcribe](../../core-rules/transcribing-scrolls.md) to their spellbooks.

## Notes

- The description of True Strike is among the more confusingly worded, and thus prone to being misunderstood. Specifically:
  - Only the caster of this spell gains [Advantage](../../core-rules/advantage.md) on their next attack against the affected target, not their allies.
  - Only the first attack roll following the application of the condition gains Advantage. The condition is removed immediately afterward, regardless of the result.
  - The duration is 2 turns, but includes the turn on which the condition is applied. This is true of many spells, but is especially important here.
- True Strike is rarely considered worth using due to its opportunity cost: a full [Action](../../core-rules/resources.md) must be spent on it to improve the chances of hitting once. Attacking twice is often more effective.
  - At 50% hit chance, for example, True Strike brings that single attack up to 75%, while two normal attacks give a 50% chance to hit one and a 25% chance to hit *both*. If an enemy is eliminated on the first attack, the character can use their next turn action for something else.
- *However*, True Strike is not considered "aggressive", so the caster could cast it just before combat to gain its benefits without having to spend an action mid-fight, thus eliminating the opportunity cost.
- Another niche use case exists for an [Arcane Trickster](../../classes/subclasses/arcane-trickster.md) making a [Sneak Attack](../../features/actions/sneak-attack-melee.md). If no allies can flank for a sneak attack *and* there is no other way to gain advantage for an attack roll (such as [Cunning Action: Hide](../../features/actions/cunning-action-hide.md)), spending the action on True Strike to enable an offhand sneak attack could be considered efficient.
- True Strike can also be used when a [Concentration](../../core-rules/concentration.md) spell is needed, such as to activate [Vital Conduit](../../features/passive/vital-conduit.md), [Concentrated Blast](../../features/illithid-powers/concentrated-blast.md), or just to bait attacks from enemies looking to break the player's spell concentration.

## Bugs

- Though not displayed in its description, True Strike can be cast while [Silenced](../../conditions/silenced.md).
