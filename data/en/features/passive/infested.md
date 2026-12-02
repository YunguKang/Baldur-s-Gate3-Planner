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

> For the condition see: [Infested (Ettercap)](https://bg3.wiki/wiki/Infested_(Ettercap))

**Infested** is a passive feature available to [ettercaps](https://bg3.wiki/wiki/Ettercap) which lets them [Infest](https://bg3.wiki/wiki/Infested_(Ettercap)) nearby creatures.

## Description

Crawling with tiny spiders that deal 1~4 [Piercing](https://bg3.wiki/wiki/Piercing) and 1~4 [Poison](https://bg3.wiki/wiki/Poison) each turn.

When hit with a melee attack, the infestation spreads to the attacker. Upon death, the infestation spreads to all nearby creatures.

Removed by fire or acid.

Doesn't harm [ettercaps](https://bg3.wiki/wiki/Ettercap) or spiders.

## Technical details

UID

`Spider_Infestation`

Property flags: Highlighted

Stats functor context: `OnAttacked`

## Condition: Infested (Ettercap)

**[Infested](https://bg3.wiki/wiki/Infested_(Ettercap))**

Duration: 4 turns

[DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 13)

- Crawling with tiny spiders that deal 1d4 Piercing damage and 1d4 Poison damage each turn.
- When hit with a melee attack, the infestation spreads to the attacker. Upon death, the infestation spreads to all nearby creatures.
- Removed by [Fire](https://bg3.wiki/wiki/Fire) or [Acid](https://bg3.wiki/wiki/Acid) damage.
- Doesn't harm [ettercaps](https://bg3.wiki/wiki/Ettercap_(creature)) or spiders.

## How to learn

Used by creatures:

- [Ettercap (creature)](https://bg3.wiki/wiki/Ettercap_(creature))

## Bugs

- Due to a coding error, **Infested** displays a saving throw made by the ettercap in the combat log when attacked.

## Brief preview

Infests melee attackers with tiny spiders when attacked or upon death.
