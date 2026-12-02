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

**Soul Catching Boon** is a free reaction granted by the [Gloves of Soul Catching](https://bg3.wiki/wiki/Gloves_of_Soul_Catching) after landing an unarmed strike. It grants the wearer a +5 bonus to a missed [Attack Roll](https://bg3.wiki/wiki/Attack_Roll), potentially turning it into a hit.

This reaction is mutually exclusive with [Soul Snare: Heal](https://bg3.wiki/wiki/Soul_Snare:_Heal) and [Soul Catching Prowess](https://bg3.wiki/wiki/Soul_Catching_Prowess). Only one of these three [Soul Catching](https://bg3.wiki/wiki/Soul_Catching) features can be used in a single turn.

## Description

Gain +5 bonus on your next [Attack Roll](https://bg3.wiki/wiki/Attack_Roll).

## Technical details

UID

`Interrupt_Legendary_SoulCatching_Attack`

Interrupt Contexts

`OnPostRoll`

Enable Contexts

`OnStatusApplied`, `OnStatusRemoved`

## How to learn

Granted by conditions:

- [Grasp Essence](https://bg3.wiki/wiki/Grasp_Essence)

## Notes

- When this reaction is used, the [Grasp Essence](https://bg3.wiki/wiki/Grasp_Essence) condition is removed. This prevents using any of the three [Soul Catching](https://bg3.wiki/wiki/Soul_Catching) features again until the following turn when Grasp Essence can be regained.
- While [Soul Catching](https://bg3.wiki/wiki/Soul_Catching) itself is only triggered on unarmed and throwing attacks, this reaction can boost any type of attack roll including weapon or spell attacks.

## Bugs

- The in-game description of this feature is not accurate. It states "Gain [Advantage](https://bg3.wiki/wiki/Advantage) on your next [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)." Instead, it grants a +5 bonus to a single missed attack roll, if it is sufficient to turn it into a hit.
