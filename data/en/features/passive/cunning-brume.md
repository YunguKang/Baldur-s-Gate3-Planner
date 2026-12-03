---
id: cunning-brume
title_en: Cunning Brume
section: features/passive
source_url: https://bg3.wiki/wiki/Cunning_Brume
source_revision: 439148
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- MAG_Shadow_FogOfCloudDisengage_Cloak_Passive
---

# Cunning Brume

**Cunning Brume** is a passive feature that creates a [cloud](../../core-rules/surfaces/fog.md) at the wearer's feet when they disengage.

## Description

When the wearer [Disengages](../actions/disengage.md), they also create a foggy cloud with 2 m (7 ft) radius that lasts for 1 turn.

## Technical details

UID

`MAG_Shadow_FogOfCloudDisengage_Cloak_Passive`

Stats functor context: `OnCast`

## Area: Fog

**[Fog](../../core-rules/surfaces/fog.md)**Duration: 2 turnsAoE: 2 m (7 ft) Radius Heavily Obscures and Blinds creatures within. Type: [Cloud](../../core-rules/areas.md) Condition: Blinded **[Blinded](../../conditions/blinded.md)**Duration: Whilst on surface • Has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md). Range of attacks and spells reduced to 3 m (10 ft).<br>• Attack Rolls against Blinded creatures have [Advantage](../../core-rules/advantage.md).

## How to learn

Granted by the equipment:

- [Cloak of Cunning Brume](../../equipment/cloaks/cloak-of-cunning-brume.md)

## Notes

- The effect produces a miniature [fog cloud](../../core-rules/surfaces/fog.md), obscuring and [blinding](../../conditions/blinded.md) all creatures within. This makes it very useful for thievery and getting [Advantage](../../core-rules/advantage.md) on enemies threatening the user.
- This effect triggers when using one of the disengage actions:
  - [Cunning Action: Disengage](../actions/cunning-action-disengage.md)
  - [Disengage](../actions/disengage.md)
  - [Disengage: Bonus Action](../actions/disengage-bonus-action.md)
  - [Step of the Wind: Disengage](../actions/step-of-the-wind-disengage.md)
- It *does not* trigger when disengaging through [Cautious Healer](cautious-healer.md)
- The cloud's area can be expanded each turn if disengaging in a spot which adds any amount of *new* area to the cloud's existing mass, and given some portion of the new cloud overlaps a section of the current cloud's mass. In this way, the whole of the mass's duration is reset with each addition, and may be expanded indefinitely.
- Within the cloud, a wearer illuminated by an effect will meet both the requirements for "obscured" and "illuminated" equipment.
- While the cloud will not block line of sight for enemy ranged attacks once in combat, it does block vision for enemies into and behind the cloud for characters in stealth, bypassing the stealth check.
- Qualifying disengage actions only produce the cloud while the character is already in combat.
