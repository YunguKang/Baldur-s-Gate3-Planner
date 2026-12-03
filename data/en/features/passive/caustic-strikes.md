---
id: caustic-strikes
title_en: Caustic Strikes
section: features/passive
source_url: https://bg3.wiki/wiki/Caustic_Strikes
source_revision: 432157
source_lastmod: '2026-11-28T13:23:09Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Passive features
uids:
- HAV_Phasm_ParalizingAttacks
---

# Caustic Strikes

**Caustic Strikes** is a feature available to the [Strange Ox](../../creatures/strange-ox.md) in [Tactician](../../core-rules/difficulty.md) difficulty and above. It significantly increases the power of its melee attacks.

## Description

This creature's attack deals additional 4d8 [Acid](../../core-rules/damage-types/acid.md) damage and may inflict [Paralysed](../../conditions/paralysed.md).

## Technical details

UID

`HAV_Phasm_ParalizingAttacks`

Property flags: Highlighted

Stats functor context: `OnAttack`

## Condition: Paralysed

**[Paralysed](../../conditions/paralysed.md)**

Duration: 1 turn

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 15)

- Affected entity can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).
- Attacks against the entity are always [critical hits](../../core-rules/critical-hit.md) if the attacker is within 3 m (10 ft).
- Attack rolls against the entity have [Advantage](../../core-rules/advantage.md).
- Affected entity automatically fails all [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).

## How to learn

Used by creatures:

- [Strange Ox](../../creatures/strange-ox.md)

## Notes

- This feature still applies when the Strange Ox is one of its alternate forms such as [Alternate Form: Dire Wolf](../actions/alternate-form-dire-wolf.md).

## Bugs

- This feature triggers even on a miss, dealing damage and potentially [Paralysing](../../conditions/paralysed.md) the target.
