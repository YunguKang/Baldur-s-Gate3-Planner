---
id: promised-victory
title_en: Promised Victory
section: features/passive
source_url: https://bg3.wiki/wiki/Promised_Victory
source_revision: 438454
source_lastmod: '2026-11-28T13:24:13Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- MAG_Victory_Longbow_Passive
---

# Promised Victory

**Promised Victory** is a passive feature that highlights enemies hit by arrows from [Gontr Mael](../../equipment/weapons/gontr-mael.md).

## Description

On a hit, possibly inflict [Guiding Bolt](../../conditions/guiding-bolt-condition.md) upon the target.

## Technical details

UID

`MAG_Victory_Longbow_Passive`

Stats functor context: `OnDamage`

## Condition: Guiding Bolt

**[Guiding Bolt](../../conditions/guiding-bolt-condition.md)**

Duration: 1 turn

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 15)

- The next [Attack Roll](../../core-rules/attacks.md) made against this creature has [Advantage](../../core-rules/advantage.md).

## How to learn

Granted by the weapons:

- [Gontr Mael](../../equipment/weapons/gontr-mael.md)

## Notes

- Promised Victory only applies 1 turn of Guiding Bolt, differing from the spell which applies 2 turns; as such the condition is lost immediately when the wielder of Gontr Mael ends their turn.
- [Arrows](../../items/consumables/arrows.md) that have an area of effect can trigger Promised Victory on all creatures and objects within the area, spreading [Guiding Bolt](../../conditions/guiding-bolt-condition.md) over multiple targets.
