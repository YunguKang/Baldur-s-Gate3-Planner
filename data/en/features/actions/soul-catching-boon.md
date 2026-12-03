---
id: soul-catching-boon
title_en: Soul Catching Boon
section: features/actions
source_url: https://bg3.wiki/wiki/Soul_Catching_Boon
source_revision: 449332
source_lastmod: '2026-11-24T05:43:04Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions
uids:
- Interrupt_Legendary_SoulCatching_Attack
---

# Soul Catching Boon

**Soul Catching Boon** is a free reaction granted by the [Gloves of Soul Catching](../../equipment/handwear/gloves-of-soul-catching.md) after landing an unarmed strike. It grants the wearer a +5 bonus to a missed [Attack Roll](../../core-rules/attacks.md), potentially turning it into a hit.

This reaction is mutually exclusive with [Soul Snare: Heal](soul-snare-heal.md) and [Soul Catching Prowess](soul-catching-prowess.md). Only one of these three [Soul Catching](../passive/soul-catching.md) features can be used in a single turn.

## Description

Gain +5 bonus on your next [Attack Roll](../../core-rules/attacks.md).

## Technical details

UID

`Interrupt_Legendary_SoulCatching_Attack`

Interrupt Contexts

`OnPostRoll`

Enable Contexts

`OnStatusApplied`, `OnStatusRemoved`

## How to learn

Granted by conditions:

- [Grasp Essence](../../conditions/grasp-essence.md)

## Notes

- When this reaction is used, the [Grasp Essence](../../conditions/grasp-essence.md) condition is removed. This prevents using any of the three [Soul Catching](../passive/soul-catching.md) features again until the following turn when Grasp Essence can be regained.
- While [Soul Catching](../passive/soul-catching.md) itself is only triggered on unarmed and throwing attacks, this reaction can boost any type of attack roll including weapon or spell attacks.

## Bugs

- The in-game description of this feature is not accurate. It states "Gain [Advantage](../../core-rules/advantage.md) on your next [Attack Roll](../../core-rules/attacks.md)." Instead, it grants a +5 bonus to a single missed attack roll, if it is sufficient to turn it into a hit.
