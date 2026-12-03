---
id: infested
title_en: Infested
section: features/passive
source_url: https://bg3.wiki/wiki/Infested
source_revision: 443813
source_lastmod: '2026-11-28T13:22:17Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Passive features
uids:
- Spider_Infestation
---

# Infested

> For the condition see: [Infested (Ettercap)](../../conditions/infested-ettercap.md)

**Infested** is a passive feature available to [ettercaps](../../races/ettercap.md) which lets them [Infest](../../conditions/infested-ettercap.md) nearby creatures.

## Description

Crawling with tiny spiders that deal 1~4 [Piercing](../../core-rules/damage-types/piercing.md) and 1~4 [Poison](../../core-rules/damage-types/poison.md) each turn.

When hit with a melee attack, the infestation spreads to the attacker. Upon death, the infestation spreads to all nearby creatures.

Removed by fire or acid.

Doesn't harm [ettercaps](../../races/ettercap.md) or spiders.

## Technical details

UID

`Spider_Infestation`

Property flags: Highlighted

Stats functor context: `OnAttacked`

## Condition: Infested (Ettercap)

**[Infested](../../conditions/infested-ettercap.md)**

Duration: 4 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 13)

- Crawling with tiny spiders that deal 1d4 Piercing damage and 1d4 Poison damage each turn.
- When hit with a melee attack, the infestation spreads to the attacker. Upon death, the infestation spreads to all nearby creatures.
- Removed by [Fire](../../core-rules/damage-types/fire.md) or [Acid](../../core-rules/damage-types/acid.md) damage.
- Doesn't harm [ettercaps](../../creatures/ettercap-creature.md) or spiders.

## How to learn

Used by creatures:

- [Ettercap (creature)](../../creatures/ettercap-creature.md)

## Bugs

- Due to a coding error, **Infested** displays a saving throw made by the ettercap in the combat log when attacked.

## Brief preview

Infests melee attackers with tiny spiders when attacked or upon death.
