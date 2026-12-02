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

**Soul Catching Prowess** is a free reaction granted by the [Gloves of Soul Catching](https://bg3.wiki/wiki/Gloves_of_Soul_Catching) after landing an unarmed strike. It grants the wearer a +5 bonus to a failed [Saving Throw](https://bg3.wiki/wiki/Saving_Throw), potentially turning it into a success.

This reaction is mutually exclusive with [Soul Snare: Heal](https://bg3.wiki/wiki/Soul_Snare:_Heal) and [Soul Catching Boon](https://bg3.wiki/wiki/Soul_Catching_Boon)Unknown action. Only one of these three [Soul Catching](https://bg3.wiki/wiki/Soul_Catching) features can be used in a single turn.

## Description

Gain a +5 bonus on your next [Saving Throw](https://bg3.wiki/wiki/Saving_Throw).

## Technical details

UID

`Interrupt_Legendary_SoulCatching_SavingThrow`

Interrupt Contexts

`OnPostRoll`

Enable Contexts

`OnStatusApplied`, `OnStatusRemoved`

## How to learn

Granted by conditions:

- [Grasp Essence](https://bg3.wiki/wiki/Grasp_Essence)

## Notes

- When this reaction is used, the [Grasp Essence](https://bg3.wiki/wiki/Grasp_Essence) condition is removed. This prevents using any of the three [Soul Catching](https://bg3.wiki/wiki/Soul_Catching) features again until the following turn when Grasp Essence can be regained.

## Bugs

- The in-game description of this feature is not accurate. It states "Gain [Advantage](https://bg3.wiki/wiki/Advantage) on your next [Saving Throw](https://bg3.wiki/wiki/Saving_Throw)." Instead, it grants a +5 bonus to a single failed saving throw, if it is sufficient to turn it into a success.
