---
id: grasp-essence
title_en: Grasp Essence
section: conditions
source_url: https://bg3.wiki/wiki/Grasp_Essence
source_revision: 446803
source_lastmod: '2026-11-28T13:55:50Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- No status properties (temp)
- Has stack priority
- Bugs
- Conditions
uids:
- MAG_SOUL_CATCHING
- MAG_SOUL_CATCHING
- Interrupt_Legendary_SoulCatching_Attack
- Interrupt_Legendary_SoulCatching_SavingThrow
---

# Grasp Essence

**Grasp Essence**

- When you hit a creature with an unarmed attack, you can regain 10 [Hit Points](https://bg3.wiki/wiki/Hit_points) or choose to gain [Advantage](https://bg3.wiki/wiki/Advantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) or [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) before the end of your next turn.

## Technical details

UID

`MAG_SOUL_CATCHING`

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `MAG_SOUL_CATCHING`

[Stack priority](https://bg3.wiki/wiki/Stack_priority): 1

## Grants:

- **[Soul Snare: Heal](https://bg3.wiki/wiki/Soul_Snare:_Heal)**: Heal 10 [Hit Points](https://bg3.wiki/wiki/Hit_points) from catching a soul. (Recharge: Per turn.)

## Reaction: Soul Catching Boon

[Soul Catching Boon](https://bg3.wiki/wiki/Soul_Catching_Boon)

Gain +5 bonus on your next [Attack Roll](https://bg3.wiki/wiki/Attack_Roll).

- Recharge: Per turn
- Ask
- UID `Interrupt_Legendary_SoulCatching_Attack`

## Reaction: Soul Catching Prowess

[Soul Catching Prowess](https://bg3.wiki/wiki/Soul_Catching_Prowess)

Gain a +5 bonus on your next [Saving Throw](https://bg3.wiki/wiki/Saving_Throw).

- Recharge: Per turn
- Ask
- UID `Interrupt_Legendary_SoulCatching_SavingThrow`

## Notes

- As soon as you either use the 10 HP heal or either of the two reactions granted by this condition, Grasp Essence is lost.
- Grasp Essence cannot be gained more than once per turn.

## Bugs

- Due to a coding error, Grasp Essence will be removed from the wielder if it takes damage and does not have any temporary HP.

## Sources of Grasp Essence

- [Soul Catching](https://bg3.wiki/wiki/Soul_Catching)
