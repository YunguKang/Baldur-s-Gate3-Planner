---
id: fiendish-ascension
title_en: Fiendish Ascension
section: features/actions
source_url: https://bg3.wiki/wiki/Fiendish_Ascension
source_revision: 329998
source_lastmod: '2026-11-28T13:27:36Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
uids:
- Shout_LOW_Raphael_Transform
- Shout_LOW_Raphael_Transform_2
- Shout_LOW_Raphael_Transform_3
- Shout_LOW_Raphael_Transform_4
properties:
  Details: 'Recharge: Four times per battle'
---

# Fiendish Ascension

**Fiendish Ascension** is a free action available to [Raphael](../../creatures/raphael.md) that lets him take his infernal form after a Soul Pillar has been destroyed. He can use this action once per destroy Soul Pillar.

## Description

Harness the energy of a recently shattered Soul Pillar to take on a more powerful infernal form, and consume a new soul for every broken pillar.

Each time Raphael transforms he may stay in this heightened aspect for longer.

## Properties

- **Details**: Recharge: Four times per battle

## Technical details

UIDs

`Shout_LOW_Raphael_Transform`

Version usable after one soul pillar is destroyed

`Shout_LOW_Raphael_Transform_2`

Version usable after two soul pillars are destroyed

`Shout_LOW_Raphael_Transform_3`

Version usable after three soul pillars are destroyed

`Shout_LOW_Raphael_Transform_4`

Version usable after all soul pillars are destroyed

Spell flags

[IgnoreSilence](../../spells/technical/ignoresilence-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## Condition: Ascended Fiend

**[Ascended Fiend](../../conditions/ascended-fiend.md)**

- Raphael has gorged on souls and enhanced his fiendish powers, granting him an even deadlier array of spells and abilities. In this form, [Soul Overcharge](../../conditions/soul-overcharge.md) will not prevent him from using Souls to cast spells.

## How to learn

Used by creatures: [Raphael](../../creatures/raphael.md)

## Notes

- Raphael has four versions of this ability with escalating potency.
  - After one soul pillar is destroyed, he transforms into [Ascended Fiend](../../conditions/ascended-fiend.md) for 1 turn.
  - After two soul pillars are destroyed, he transforms into [Ascended Fiend](../../conditions/ascended-fiend.md) for 2 turns.
  - After three soul pillar are destroyed, he transforms into [Ascended Fiend](../../conditions/ascended-fiend.md) for 3 turns.
  - After all soul pillars are destroyed, he transforms into [Ascended Fiend](../../conditions/ascended-fiend.md) permanently. Additionally, Raphael becomes enraged, changing his AI to only use melee attacks.
- These versions do not need to be used in order. Raphael will skip to using the strongest one available to him.
- The in-game tooltip says this ability is once per battle, but this is misleading since each of the four copies can be used once per battle.
