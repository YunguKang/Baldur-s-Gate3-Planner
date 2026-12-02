---
id: soul-catching
title_en: Soul Catching
section: features/passive
source_url: https://bg3.wiki/wiki/Soul_Catching
source_revision: 433171
source_lastmod: '2026-11-28T13:22:51Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_PHB_SoulCatching_ExtraEffect_Passive
properties:
  _: 'Recharge: Per turn'
---

# Soul Catching

**Soul Catching** is a passive feature granted to the wearer of the [Gloves of Soul Catching](https://bg3.wiki/wiki/Gloves_of_Soul_Catching). After landing an unarmed or throwing attack, the wearer can heal 10 hit points or gain a +5 bonus to a single attack roll or saving throw. Only one of these options can be used each turn.

## Description

Once per turn, on an unarmed hit, you regain 10 [Hit Points](https://bg3.wiki/wiki/Hit_points). Alternatively, you may forego healing to gain a +5 bonus on an [Attack Roll](https://bg3.wiki/wiki/Attack_Roll) or [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) until the end of your next turn.*[See: Bugs]*

## Properties

- **Details**

- Recharge: Per turn

## Technical details

UID

`MAG_PHB_SoulCatching_ExtraEffect_Passive`

Property flags: OncePerTurn

Stats functor context: `OnDamage`

## Condition: Grasp Essence

**[Grasp Essence](https://bg3.wiki/wiki/Grasp_Essence)**

Duration: 2 turns

- When you hit a creature with an unarmed attack, you can regain 10 [Hit Points](https://bg3.wiki/wiki/Hit_points) or choose to gain [Advantage](https://bg3.wiki/wiki/Advantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) or [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) before the end of your next turn.

## How to learn

Granted by the equipment:

- [Gloves of Soul Catching](https://bg3.wiki/wiki/Gloves_of_Soul_Catching)

## Bugs

- Soul Catching has numerous errors:
  - It states it requires an 'unarmed hit' while the [Grasp Essence](https://bg3.wiki/wiki/Grasp_Essence) condition states "hit a creature with an unarmed attack". Functionally, any damaging unarmed attack will trigger the effect, even against world items.
  - It states the wielder regains 10 [Hit Points](https://bg3.wiki/wiki/Hit_points), but instead it grants an a free action that, when used, provides the healing.
  - It states the wielder may gain Advantage on attack rolls *and* saving throws until the end of their next turn, while the Grasp Essence condition states the wielder may gain Advantage on attack rolls *or* saving throws before the end of their next turn.
  - Advantage is not actually gained, but rather a free reaction is granted that provides the wielder with a choice of either adding a +5 bonus to a single attack roll or to a single saving throw, at which time the Grasp Essence condition is removed.
  - Due to a coding error, Grasp Essence is removed from the wielder if they take damage and do not have any temporary HP.
