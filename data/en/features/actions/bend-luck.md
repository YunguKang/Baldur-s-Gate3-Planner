---
id: bend-luck
title_en: Bend Luck
section: features/actions
source_url: https://bg3.wiki/wiki/Bend_Luck
source_revision: 439246
source_lastmod: '2026-11-28T13:25:11Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Sorcery Points actions
uids:
- Target_BendLuck
properties:
  Cost: 2 Sorcery Points
  Details: 'Range: 18 m (60 ft)'
---

# Bend Luck

> "Bend Luck" redirects here. For the passive feature, see, see [Bend Luck (passive feature)](../passive/bend-luck-passive-feature.md).

**Bend Luck** is both a free action and reaction available to [Wild Magic](../../classes/subclasses/wild-magic-sorcerer-subclass.md) sorcerers that grants a bonus or penalty to a target's attack roll, ability check, or saving throw.

## Description

Give a target a 1d4 bonus or penalty to [Ability Checks](../../core-rules/abilities.md).

You can also apply this bonus or penalty to a target's [Attack Roll](../../core-rules/attacks.md) or [Saving Throw](../../core-rules/saving-throws.md) as a [Reaction](../../core-rules/resources.md).

## Properties

- **Cost**: 2 [Sorcery Points](../../core-rules/sorcery-point.md)
- **Details**: Range: 18 m (60 ft)

## Technical details

UID

`Target_BendLuck`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [Invisible](../../spells/technical/invisible-spell-flag.md), [IsLinkedSpellContainer](../../spells/technical/islinkedspellcontainer-spell-flag.md), [Stealth](../../spells/technical/stealth-spell-flag.md)

## Variants

- [Bend Luck: Ability Check Bonus](bend-luck-ability-check-bonus.md)
- [Bend Luck: Ability Check Penalty](bend-luck-ability-check-penalty.md)

## How to learn

Classes:

- Class level 6: [Wild Magic (sorcerer subclass)](../../classes/subclasses/wild-magic-sorcerer-subclass.md)

## Notes

- If performed manually, this ability is a free action and applies [Bend Luck: Ability Check Bonus](../../conditions/bend-luck-ability-check-bonus-condition.md) or [Bend Luck: Ability Check Penalty](../../conditions/bend-luck-ability-check-penalty-condition.md). It can only affect ability checks when manually activated like this.
- If triggered as a [reaction](../../core-rules/resources.md), this ability consumes a [Reaction](../../core-rules/resources.md) resource and does not apply a condition. It only affects the triggering action that was reacted to.
- As a reaction, this ability cannot affect the sorcerer's own rolls. When manually cast, it can target the sorcerer.
