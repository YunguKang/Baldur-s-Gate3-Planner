---
id: arcane-ashes
title_en: Arcane Ashes
section: features/passive
source_url: https://bg3.wiki/wiki/Arcane_Ashes
source_revision: 432059
source_lastmod: '2026-11-28T13:26:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- MAG_Fire_HeatOnFireDamage_Gloves_Passive
---

# Arcane Ashes

**Arcane Ashes** is a passive feature that heats up the user whenever they deal fire damage.

## Description

Whenever you deal [Fire](../../core-rules/damage-types/fire.md) damage, you gain 2 turns of [Heat](../../conditions/heat.md).

## Technical details

UID

`MAG_Fire_HeatOnFireDamage_Gloves_Passive`

Property flags: OncePerAttack

Stats functor context: `OnDamage`

## Condition: Heat

**[Heat](../../conditions/heat.md)**

Duration: 2 turns

- Engulfed by a vengeful fire. Takes 1d4 [Fire](../../core-rules/damage-types/fire.md) damage each turn, but can use [Heat Convergence](heat-convergence.md).
- **Heat Convergence** consumes all remaining turns of **Heat** to deal extra [Fire](../../core-rules/damage-types/fire.md) damage on their next fire spell or attack.
- **Heat** has a maximum Duration: 7 turns.

## How to learn

Granted by the equipment:

- [Thermoarcanic Gloves](../../equipment/handwear/thermoarcanic-gloves.md)

Used by creatures:

- [Kansif](../../creatures/kansif.md)

## Notes

- Arcane Ashes only triggers once per attack, but may be triggered multiple times by casting [Scorching Ray](../../spells/level-2/scorching-ray.md) which counts each ray as a separate attack.
