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

**Bend Luck** is a passive feature granted to [Wild Magic sorcerers](https://bg3.wiki/wiki/Wild_Magic_(sorcerer_subclass)).

## Description

When a creature you can see makes an [Attack Roll](https://bg3.wiki/wiki/Attack_Roll), [Ability Check](https://bg3.wiki/wiki/Ability_Check), or a [Saving Throw](https://bg3.wiki/wiki/Saving_Throw), you can use your reaction and spend 2 [Sorcery Points](https://bg3.wiki/wiki/Sorcery_Point) to roll 1d4, applying the number rolled as a bonus or penalty (your choice) to the creature's roll.

## Technical details

UID

`BendLuck`

Property flags: Highlighted

## Grants:

- [Bend Luck](https://bg3.wiki/wiki/Bend_Luck)

## Reaction: Bend Luck

Bend Luck (Reaction + 2 Sorcery Point)

When an ally makes an [Attack Roll](https://bg3.wiki/wiki/Attack_Roll) or [Saving Throw](https://bg3.wiki/wiki/Saving_Throw), it receives a +1d4 bonus.

- Targets: An Ally
- Ask
- UID `Interrupt_BendLuck_Bonus`

## Reaction: Bend Luck

Bend Luck (Reaction + 2 Sorcery Point)

When an enemy makes an [Attack Roll](https://bg3.wiki/wiki/Attack_Roll) or [Saving Throw](https://bg3.wiki/wiki/Saving_Throw), it receives a -1d4 penalty.

- Targets: An Enemy
- Ask
- UID `Interrupt_BendLuck_Malus`

## How to learn

Classes:

- Class level 6: [Wild Magic (sorcerer subclass)](https://bg3.wiki/wiki/Wild_Magic_(sorcerer_subclass))

## Bugs

- Due to a bug in reaction processing, if Bend Luck forces an enemy to fail a saving throw, a few abilities with multiple requirements have those requirements ignored. This is known to happen with [Piercing Shot](https://bg3.wiki/wiki/Piercing_Shot), [Profane Scourge](https://bg3.wiki/wiki/Profane_Scourge), and [Slay](https://bg3.wiki/wiki/Slay).
