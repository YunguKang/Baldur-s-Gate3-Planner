---
id: soul-catching-prowess
title_en: Soul Catching Prowess
section: features/actions
source_url: https://bg3.wiki/wiki/Soul_Catching_Prowess
source_revision: 415464
source_lastmod: '2026-11-24T05:43:04Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions
uids:
- Interrupt_Legendary_SoulCatching_SavingThrow
---

# Soul Catching Prowess

**Soul Catching Prowess** is a free reaction granted by the [Gloves of Soul Catching](../../equipment/handwear/gloves-of-soul-catching.md) after landing an unarmed strike. It grants the wearer a +5 bonus to a failed [Saving Throw](../../core-rules/saving-throws.md), potentially turning it into a success.

This reaction is mutually exclusive with [Soul Snare: Heal](soul-snare-heal.md) and [Soul Catching Boon](soul-catching-boon.md)Unknown action. Only one of these three [Soul Catching](../passive/soul-catching.md) features can be used in a single turn.

## Description

Gain a +5 bonus on your next [Saving Throw](../../core-rules/saving-throws.md).

## Technical details

UID

`Interrupt_Legendary_SoulCatching_SavingThrow`

Interrupt Contexts

`OnPostRoll`

Enable Contexts

`OnStatusApplied`, `OnStatusRemoved`

## How to learn

Granted by conditions:

- [Grasp Essence](../../conditions/grasp-essence.md)

## Notes

- When this reaction is used, the [Grasp Essence](../../conditions/grasp-essence.md) condition is removed. This prevents using any of the three [Soul Catching](../passive/soul-catching.md) features again until the following turn when Grasp Essence can be regained.

## Bugs

- The in-game description of this feature is not accurate. It states "Gain [Advantage](../../core-rules/advantage.md) on your next [Saving Throw](../../core-rules/saving-throws.md)." Instead, it grants a +5 bonus to a single failed saving throw, if it is sufficient to turn it into a success.
