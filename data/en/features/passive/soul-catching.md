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

**Soul Catching** is a passive feature granted to the wearer of the [Gloves of Soul Catching](../../equipment/handwear/gloves-of-soul-catching.md). After landing an unarmed or throwing attack, the wearer can heal 10 hit points or gain a +5 bonus to a single attack roll or saving throw. Only one of these options can be used each turn.

## Description

Once per turn, on an unarmed hit, you regain 10 [Hit Points](../../core-rules/hit-points.md). Alternatively, you may forego healing to gain a +5 bonus on an [Attack Roll](../../core-rules/attacks.md) or [Saving Throw](../../core-rules/saving-throws.md) until the end of your next turn.*[See: Bugs]*

## Properties

- **Details**

- Recharge: Per turn

## Technical details

UID

`MAG_PHB_SoulCatching_ExtraEffect_Passive`

Property flags: OncePerTurn

Stats functor context: `OnDamage`

## Condition: Grasp Essence

**[Grasp Essence](../../conditions/grasp-essence.md)**

Duration: 2 turns

- When you hit a creature with an unarmed attack, you can regain 10 [Hit Points](../../core-rules/hit-points.md) or choose to gain [Advantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) or [Saving Throws](../../core-rules/saving-throws.md) before the end of your next turn.

## How to learn

Granted by the equipment:

- [Gloves of Soul Catching](../../equipment/handwear/gloves-of-soul-catching.md)

## Bugs

- Soul Catching has numerous errors:
  - It states it requires an 'unarmed hit' while the [Grasp Essence](../../conditions/grasp-essence.md) condition states "hit a creature with an unarmed attack". Functionally, any damaging unarmed attack will trigger the effect, even against world items.
  - It states the wielder regains 10 [Hit Points](../../core-rules/hit-points.md), but instead it grants an a free action that, when used, provides the healing.
  - It states the wielder may gain Advantage on attack rolls *and* saving throws until the end of their next turn, while the Grasp Essence condition states the wielder may gain Advantage on attack rolls *or* saving throws before the end of their next turn.
  - Advantage is not actually gained, but rather a free reaction is granted that provides the wielder with a choice of either adding a +5 bonus to a single attack roll or to a single saving throw, at which time the Grasp Essence condition is removed.
  - Due to a coding error, Grasp Essence is removed from the wielder if they take damage and do not have any temporary HP.
