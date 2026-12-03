---
id: slimy-doom-stunned
title_en: 'Slimy Doom: Stunned'
section: features/passive
source_url: https://bg3.wiki/wiki/Slimy_Doom:_Stunned
source_revision: 433159
source_lastmod: '2026-11-28T13:27:13Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive features
uids:
- Contagion_Slimy_Doom_Stunned
---

# Slimy Doom: Stunned

**Slimy Doom: Stunned** is a passive feature that stuns the user whenever they receive damage from an attack.

## Description

When the affected entity is hit with an attack, it becomes [Stunned](../../conditions/stunned.md) for 1 turn.

## Technical details

UID

`Contagion_Slimy_Doom_Stunned`

Stats functor context: `OnDamaged`

## Condition: Stunned

**[Stunned](../../conditions/stunned.md)**

Duration: 1 turn

- Affected creatures cannot move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).
- Affected creatures automatically fail [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed by [Freedom of Movement](../../spells/level-4/freedom-of-movement.md), [Greater Restoration](../../spells/level-5/greater-restoration.md), [Unshackling Strike](../actions/unshackling-strike.md).
- Attack Rolls against affected creatures have [Advantage](../../core-rules/advantage.md).
- Breaks [Concentration](../../core-rules/concentration.md) of target when applied

## How to learn

*(Information not yet added.)*

## Notes

- This passive is applied after the target of the spell [Contagion: Slimy Doom](../../spells/level-5/contagion-slimy-doom.md) fails 3 saving throws and receives [Stricken With Slimy Doom](../../conditions/stricken-with-slimy-doom.md).
