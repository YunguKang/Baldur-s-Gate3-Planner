---
id: invisibility-he-who-was
title_en: Invisibility (He Who Was)
section: features/actions
source_url: https://bg3.wiki/wiki/Invisibility_(He_Who_Was)
source_revision: 413578
source_lastmod: '2026-11-28T13:28:54Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Reactions
- Bugs
uids:
- Shout_Invisibility_ShadarKai_GloomWeaver
properties:
  Cost: Reaction
  Details:
  - 'Range: Self'
  - 'Recharge: Per turn'
---

# Invisibility (He Who Was)

**Invisibility** is a class action used by [shadar-kai](../../races/shadar-kai.md) after they take damage.

## Description

Become Invisible. The spell ends if you attack, take an action or take damage.

Invisibility ends early if you attack, cast another spell, take an action, or take damage.

## Properties

- **Cost**: [Reaction](../../core-rules/resources.md)
- **Details**
  - Range: Self
  - Recharge: Per turn

## Technical details

UID

`Shout_Invisibility_ShadarKai_GloomWeaver`

Spell flags

[IsConcentration](../../spells/technical/isconcentration-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## Condition: Gloomweave

**[Gloomweave](../../conditions/gloomweave.md)**

Duration: 1 turn

- Has [Advantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) and imposes [Disadvantage](../../core-rules/advantage.md) on enemy Attack Rolls. Attacking or casting spells that are not [Shadowslip](shadowslip.md) ends this condition.

## How to learn

Used by creatures: [He Who Was](../../creatures/he-who-was.md)

## Notes

- The invisibility only lasts for single turn contradictory what the tooltip says.

## Bugs

- Due to a bug with [Misty Presence](../passive/misty-presence.md), He Who Was never uses this action.
