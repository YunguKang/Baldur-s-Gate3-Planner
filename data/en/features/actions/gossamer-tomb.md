---
id: gossamer-tomb
title_en: Gossamer Tomb
section: features/actions
source_url: https://bg3.wiki/wiki/Gossamer_Tomb
source_revision: 443808
source_lastmod: '2026-11-28T13:27:50Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Honour mode
- Class actions
- Dexterity saving throws
- Sources of Poison damage
- Bugs
- Reactions
- Legendary actions
uids:
- Projectile_FOR_SpiderQueen_SilkTomb
properties:
  Details:
  - DEX Save (Spell save DC)
  - 'Range: 30 m (100 ft)'
  - 'Recharge: Per turn'
---

# Gossamer Tomb

This page is about content exclusive to [Honour mode](../../core-rules/difficulty.md).

**Gossamer Tomb** is a legendary action available to the [Phase Spider Matriarch](../../creatures/phase-spider-matriarch.md) in [Honour mode](../../core-rules/difficulty.md) that lets her entomb a creature attacking her [spiderlings](../../creatures/phase-spiderling.md) once per round, thanks to her passive feature [Legendary Action: Gossamer Tomb](../passive/legendary-action-gossamer-tomb.md).

## Description

Entomb a creature that attacks your offspring with an [Infested](../../conditions/infested-ettercap.md) glob of web.

Unless removed with Fire or Acid damage, this glob of web will eventually explode, dealing 10d8 [Poison](../../core-rules/damage-types/poison.md)*[See: Bugs]* to the entombed creature.

## Properties

Damage: 10~8010d8 [Poison](../../core-rules/damage-types/poison.md)

- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 30 m (100 ft)
  - Recharge: Per turn

## Technical details

UID

`Projectile_FOR_SpiderQueen_SilkTomb`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md)

## Condition: Gossamer Tomb

**[Gossamer Tomb](../../conditions/gossamer-tomb-condition.md)**

Duration: 3 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- This creature is entombed in [Infested](../../conditions/infested-ettercap.md) spider silk, and cannot move or take actions. Unless the silk is removed with [Acid](../../core-rules/damage-types/acid.md) or [Fire](../../core-rules/damage-types/fire.md) damage, it will explode, dealing 10d8 [Poison](../../core-rules/damage-types/poison.md)*[[See: Bugs](../../conditions/gossamer-tomb-condition.md)]* to the entombed creature.

## Condition: Infested (Ettercap)

**[Infested](../../conditions/infested-ettercap.md)**

Duration: 4 turns

- Crawling with tiny spiders that deal 1d4 Piercing damage and 1d4 Poison damage each turn.
- When hit with a melee attack, the infestation spreads to the attacker. Upon death, the infestation spreads to all nearby creatures.
- Removed by [Fire](../../core-rules/damage-types/fire.md) or [Acid](../../core-rules/damage-types/acid.md) damage.
- Doesn't harm [ettercaps](../../creatures/ettercap-creature.md) or spiders.

## How to learn

Used by creatures: [Phase Spider Matriarch](../../creatures/phase-spider-matriarch.md)

## Bugs

- Due to a typo, this action deals 10d8 [Poison](../../core-rules/damage-types/poison.md) instead of 8d10 [Poison](../../core-rules/damage-types/poison.md) like the tooltip lists.
