---
id: cautious-healer
title_en: Cautious Healer
section: features/passive
source_url: https://bg3.wiki/wiki/Cautious_Healer
source_revision: 432159
source_lastmod: '2026-11-28T13:26:15Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- MAG_Healer_DisengageOnHeal_Passive
---

# Cautious Healer

**Cautious Healer** is a passive feature that lets the user automatically escape an enemy after healing.

## Description

When the wearer heals a creature, it automatically [Disengages](../actions/disengage.md) and won't trigger [Opportunity Attacks](opportunity-attack.md).

## Technical details

UID

`MAG_Healer_DisengageOnHeal_Passive`

Stats functor context: `OnHeal`

## Condition: Disengage

**[Disengage](https://bg3.wiki/wiki/Disengage_(condition))**

Duration: 1 turn

- Can move without provoking [Opportunity Attacks](opportunity-attack.md).

## How to learn

Granted by the equipment:

- [Slippery Chain Shirt](../../equipment/armour/slippery-chain-shirt.md)

## Notes

- The wearer is the one who [Disengages](../actions/disengage.md), after healing someone (including themselves).
- Despite giving the wearer the [Disengage condition](https://bg3.wiki/wiki/Disengage_(condition)), it does not trigger [Cunning Brume](cunning-brume.md) on the [Cloak of Cunning Brume](../../equipment/cloaks/cloak-of-cunning-brume.md), because its passive is triggered `OnCast`, when an ability is used, instead of `OnStatusApplied`, when the condition is applied.
