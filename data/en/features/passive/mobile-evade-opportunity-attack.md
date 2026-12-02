---
id: mobile-evade-opportunity-attack
title_en: 'Mobile: Evade Opportunity Attack'
section: features/passive
source_url: https://bg3.wiki/wiki/Mobile:_Evade_Opportunity_Attack
source_revision: 439296
source_lastmod: '2026-11-28T13:22:52Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Passive features
uids:
- Mobile_CounterAttackOfOpportunity
---

# Mobile: Evade Opportunity Attack

> See also: [Mobile](https://bg3.wiki/wiki/Mobile) and [Mobile: Evade Difficult Terrain](https://bg3.wiki/wiki/Mobile:_Evade_Difficult_Terrain)

**Mobile: Evade Opportunity Attack** is a [passive feature](https://bg3.wiki/wiki/Passive_feature) granted by the [Mobile](https://bg3.wiki/wiki/Mobile_(feat)) feat. It lets a creature move away from a target without provoking an [Opportunity Attack](https://bg3.wiki/wiki/Opportunity_Attack), after they have made a melee attack against that target.

## Description

If you move after making a melee attack, you don't provoke [Opportunity Attacks](https://bg3.wiki/wiki/Opportunity_Attack) from your target.

This effect still works if your attack misses.

## Technical details

UID

`Mobile_CounterAttackOfOpportunity`

Property flags: Highlighted

Stats functor context: `OnAttack`

## Condition: Sluggardly

**[Sluggardly](https://bg3.wiki/wiki/Sluggardly)**

Duration: 1 turn

- Can't make an [Opportunity Attack](https://bg3.wiki/wiki/Opportunity_Attack) against its most recent attacker.

## How to learn

Granted by the feats: [Mobile (feat)](https://bg3.wiki/wiki/Mobile_(feat))

Used by creatures:

- [Dadger](https://bg3.wiki/wiki/Dadger), [Erus](https://bg3.wiki/wiki/Erus), [Faona](https://bg3.wiki/wiki/Faona), [Galleass](https://bg3.wiki/wiki/Galleass), [Gurira](https://bg3.wiki/wiki/Gurira), [Heen](https://bg3.wiki/wiki/Heen), [Helenia](https://bg3.wiki/wiki/Helenia), [Jacko](https://bg3.wiki/wiki/Jacko), [Loretta](https://bg3.wiki/wiki/Loretta), [Morra](https://bg3.wiki/wiki/Morra), [Smathers](https://bg3.wiki/wiki/Smathers), [Thamberg](https://bg3.wiki/wiki/Thamberg), [The Warden](https://bg3.wiki/wiki/The_Warden), [Theoda](https://bg3.wiki/wiki/Theoda), [Triava](https://bg3.wiki/wiki/Triava), [Yonni](https://bg3.wiki/wiki/Yonni)

## Notes

- This feature triggers on melee spell attacks.

## Bugs

- Due to a coding error, a creature affected by [Sluggardly](https://bg3.wiki/wiki/Sluggardly) cannot make an Opportunity Attack against a target with this passive who inflicted Sluggardly to a different creature during the turn.
