---
id: polmas-wrath
title_en: Polma's Wrath
section: features/actions
source_url: https://bg3.wiki/wiki/Polma's_Wrath
source_revision: 421878
source_lastmod: '2026-11-28T13:28:00Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bugs
uids:
- Shout_GOB_Ogre_Enrage
properties:
  Details: 'Recharge: Long rest'
---

# Polma's Wrath

> See also: [Buthir's Wrath](buthirs-wrath.md)

**Polma's Wrath** is a free class action used by [Polma](../../creatures/polma.md) if she witnesses [Priestess Gut](https://bg3.wiki/wiki/Priestess_Gut) being killed. This can only happen if Gut imprisons the party in the cell near her chambers.

## Description

Increase [Strength](../../core-rules/abilities/strength.md) by 4, while [Armour Class](../../core-rules/armour-class.md) is reduced by 2.

## Properties

- **Details**: Recharge: [Long rest](../../core-rules/resting.md)

## Technical details

UID

`Shout_GOB_Ogre_Enrage`

Spell flags

[IgnoreSilence](../../spells/technical/ignoresilence-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## Condition: Polma's Wrath

**[Polma's Wrath](../../conditions/polmas-wrath-condition.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Polma is enraged! [Strength](../../core-rules/abilities/strength.md) increased by 4, [Armour Class](../../core-rules/armour-class.md) reduced by 2.

## How to learn

Used by creatures: [Polma](../../creatures/polma.md)

## Notes

- This effect can be prevented or suppressed by [Calm Emotions](../../spells/level-2/calm-emotions.md).

## Bugs

- This action lacks a `Self()` restriction, and can provide its effect to other characters albeit at a very close range.
