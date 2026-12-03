---
id: envenom
title_en: Envenom
section: features/passive
source_url: https://bg3.wiki/wiki/Envenom
source_revision: 434188
source_lastmod: '2026-11-28T13:25:20Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- MAG_Poison_PoisonExposure_Gloves_Passive
---

# Envenom

**Envenom** is a passive feature that inflicts [Poisoned](../../conditions/poisoned.md) on targets whenever the wearer deals poison type damage.

## Description

Whenever you deal [Poison](../../core-rules/damage-types/poison.md) damage, the target needs to succeed a [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) or become [Poisoned](../../conditions/poisoned.md).

## Technical details

UID

`MAG_Poison_PoisonExposure_Gloves_Passive`

Stats functor context: `OnDamage`

## Condition: Poisoned

**[Poisoned](../../conditions/poisoned.md)**

Duration: 3 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 13)

- Suffers [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) and [Ability Checks](../../core-rules/abilities.md).

## How to learn

Granted by the equipment:

- [Poisoner's Gloves](../../equipment/handwear/poisoners-gloves.md)

## Notes

- [Poisoned](../../conditions/poisoned.md) successfully applied by Envenom triggers [Deadly Derivation](deadly-derivation.md) on the [Derivation Cloak](../../equipment/cloaks/derivation-cloak.md). Because of this, this passive has combat synergy with [Broodmother's Revenge](../../equipment/amulets/broodmothers-revenge.md), especially when used in conjunction with [Bestow Curse: Constitution Disadvantage](../../spells/level-3/bestow-curse-constitution-disadvantage.md) and by those with high attack ratings and / or multiple attacks per round.
