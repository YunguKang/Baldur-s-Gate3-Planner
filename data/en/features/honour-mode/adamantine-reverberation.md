---
id: adamantine-reverberation
title_en: Adamantine Reverberation
section: features/honour-mode
source_url: https://bg3.wiki/wiki/Adamantine_Reverberation
source_revision: 426941
source_lastmod: '2026-11-28T13:27:46Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Feature pages with unknown type
- Honour mode
- Constitution saving throws
- Legendary actions
- Sources of Thunder damage
uids:
- Shout_KineticArmor_AdamantineGolem
- Projectile_KineticArmor_Explode
properties:
  Details:
  - 'CON Save (On Save: Targets still take half damage.)'
  - 'Range: Self'
  - 'Targets: Self'
  - 'Recharge: Per turn'
---

# Adamantine Reverberation

This page is about content exclusive to [Honour mode](../../core-rules/difficulty.md).

**Adamantine Reverberation** is a legendary class action available to [Grym](../../creatures/grym.md) in Honour mode. Once per turn when struck by an attack, Grym reverberates, granting 10 [temporary hit points](../../core-rules/hit-points.md) and doubled movement speed until the temporary hit points are depleted.

## Description

Grym's form vibrates after being struck, providing 10 [temporary hit points](../../core-rules/hit-points.md) and doubling its movement speed while the temporary hit points are present.

When the temporary hit points are removed, a shockwave pushing targets back 4 m (13 ft) and dealing 4d8 [Thunder](../../core-rules/damage-types/thunder.md) will explode outward.

## Properties

- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) (On Save: Targets still take half damage.)
  - Range: Self
  - Targets: Self
  - Recharge: Per turn

## Technical details

UIDs

`Shout_KineticArmor_AdamantineGolem`

The action used by Grym

`Projectile_KineticArmor_Explode`

The explosion action that causes the damage

## Condition: Adamantine Reverberation

**[Adamantine Reverberation](../../conditions/adamantine-reverberation-condition.md)**

Duration: 1 turn

- While it has temporary hit points, this creature's movement speed is doubled. Immediately after losing these temporary hit points, the creature knocks back foes 4 m (13 ft) with a [Reverb Shockwave](../actions/reverb-shockwave.md) that deals 4d8 [Thunder](../../core-rules/damage-types/thunder.md).

## How to learn

Granted by conditions:

- [Legendary Action: Adamantine Reverberation](../../conditions/legendary-action-adamantine-reverberation-condition.md)

Used by creatures: [Grym](../../creatures/grym.md)

## Notes

- This class action gains DC bonus from Strength ability score; the DC raises to 19 in tactician mode and 21 in honour mode.
- Grym cannot acquire Adamantine Reverberation condition while [Prone](../../conditions/prone.md). However, if it already has this condition before becoming prone, the shockwave is actived once the temporary hit points are removed.
- Grym cannot acquire Adamantine Reverberation condition while [Muddy](../../conditions/muddy.md).
- The radius for the blastwave is 3 m measured from the Grym's red circle.
