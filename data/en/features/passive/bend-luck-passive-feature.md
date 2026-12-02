---
id: bend-luck-passive-feature
title_en: Bend Luck (passive feature)
section: features/passive
source_url: https://bg3.wiki/wiki/Bend_Luck_(passive_feature)
source_revision: 439262
source_lastmod: '2026-11-28T13:26:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Bugs
- Class features
- Passive features
uids:
- BendLuck
- Interrupt_BendLuck_Bonus
- Interrupt_BendLuck_Malus
---

# Bend Luck (passive feature)

**Bend Luck** is a passive feature granted to [Wild Magic sorcerers](../../classes/subclasses/wild-magic-sorcerer-subclass.md).

## Description

When a creature you can see makes an [Attack Roll](../../core-rules/attacks.md), [Ability Check](../../core-rules/abilities.md), or a [Saving Throw](../../core-rules/saving-throws.md), you can use your reaction and spend 2 [Sorcery Points](../../core-rules/sorcery-point.md) to roll 1d4, applying the number rolled as a bonus or penalty (your choice) to the creature's roll.

## Technical details

UID

`BendLuck`

Property flags: Highlighted

## Grants:

- [Bend Luck](../actions/bend-luck.md)

## Reaction: Bend Luck

Bend Luck (Reaction + 2 Sorcery Point)

When an ally makes an [Attack Roll](../../core-rules/attacks.md) or [Saving Throw](../../core-rules/saving-throws.md), it receives a +1d4 bonus.

- Targets: An Ally
- Ask
- UID `Interrupt_BendLuck_Bonus`

## Reaction: Bend Luck

Bend Luck (Reaction + 2 Sorcery Point)

When an enemy makes an [Attack Roll](../../core-rules/attacks.md) or [Saving Throw](../../core-rules/saving-throws.md), it receives a -1d4 penalty.

- Targets: An Enemy
- Ask
- UID `Interrupt_BendLuck_Malus`

## How to learn

Classes:

- Class level 6: [Wild Magic (sorcerer subclass)](../../classes/subclasses/wild-magic-sorcerer-subclass.md)

## Bugs

- Due to a bug in reaction processing, if Bend Luck forces an enemy to fail a saving throw, a few abilities with multiple requirements have those requirements ignored. This is known to happen with [Piercing Shot](../actions/piercing-shot.md), [Profane Scourge](../actions/profane-scourge.md), and [Slay](https://bg3.wiki/wiki/Slay).
