---
id: lesser-infernal-touch
title_en: Lesser Infernal Touch
section: features/passive
source_url: https://bg3.wiki/wiki/Lesser_Infernal_Touch
source_revision: 433641
source_lastmod: '2026-11-28T13:25:52Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Lesser_Infernal_Metal_Gloves_FireDamage_Passive
---

# Lesser Infernal Touch

> See also: [Infernal Touch](infernal-touch.md)

**Lesser Infernal Touch** is a passive feature that deals extra fire damage if armed or extra necrotic damage if unarmed.

## Description

Your weapon attacks deal an additional 1d4 [Fire](../../core-rules/damage-types/fire.md) damage. Your unarmed attacks deal an additional 1d4 [Necrotic](../../core-rules/damage-types/necrotic.md) damage, and can possibly inflict [Bleeding](../../conditions/bleeding.md).

## Technical details

UID

`MAG_Lesser_Infernal_Metal_Gloves_FireDamage_Passive`

Stats functor context: `OnDamage`

## Condition: Bleeding

**[Bleeding](../../conditions/bleeding.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 13)

- Takes 2 [Slashing](../../core-rules/damage-types/slashing.md)[DRS](../../core-rules/damage-mechanics.md) damage at the start of each turn and has [Disadvantage](../../core-rules/advantage.md) on [Constitution](../../core-rules/abilities/constitution.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed by healing.

## How to learn

Granted by the equipment:

- [Flawed Helldusk Gloves](../../equipment/handwear/flawed-helldusk-gloves.md)

## Bugs

- On Thrown weapon attacks, Lesser Infernal Touch applies both the extra Fire damage meant for weapon attacks and the [Bleeding](../../conditions/bleeding.md) condition meant for unarmed attacks.
- The target's [DC](../../core-rules/dice-rolls.md) 13 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) to resist the Bleeding condition from Lesser Infernal Touch does not appear in the combat log.
