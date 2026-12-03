---
id: radiating-orb-gloves
title_en: Radiating Orb Gloves
section: features/passive
source_url: https://bg3.wiki/wiki/Radiating_Orb_Gloves
source_revision: 432993
source_lastmod: '2026-11-28T13:26:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- MAG_Radiant_RadiatingOrb_Gloves_Passive
---

# Radiating Orb Gloves

**Radiating Orb Gloves** is a passive feature that surrounds targets with globes of light every time the user deals radiant damage to them.

## Description

When the wearer deals [Radiant](../../core-rules/damage-types/radiant.md) damage, the target receives 2 turns of [Radiating Orb](../../conditions/radiating-orb.md).

## Technical details

UID

`MAG_Radiant_RadiatingOrb_Gloves_Passive`

Stats functor context: `OnDamage`

## Condition: Radiating Orb

**[Radiating Orb](../../conditions/radiating-orb.md)**

Duration: 2 turns

- Affected entity has **-1** to [Attack Rolls](../../core-rules/attacks.md) per remaining turn. It also sheds bright light in an area surrounding it.

- Reduce the duration by 2 each time the entity makes an attack.

## How to learn

Granted by the equipment:

- [Luminous Gloves](../../equipment/handwear/luminous-gloves.md)

## Notes

- In earlier versions, Radiating Orb Gloves applied 1 turn of Radiating Orb instead of 2. This may explain the current typo in the tooltip for this passive feature, which reads "the target receives 2 turn of Radiating Orb", rather than "the target receives 2 turns of Radiating Orb".
- Radiating Orb Gloves does not work with [Moonbeam](../../spells/level-2/moonbeam.md).
