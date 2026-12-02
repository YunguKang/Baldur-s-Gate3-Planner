---
id: polearm-master-opportunity-attack
title_en: 'Polearm Master: Opportunity Attack'
section: features/passive
source_url: https://bg3.wiki/wiki/Polearm_Master:_Opportunity_Attack
source_revision: 433635
source_lastmod: '2026-11-28T13:23:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Bugs
- Passive features
uids:
- PolearmMaster_AttackOfOpportunity
- Interrupt_PolearmMaster
---

# Polearm Master: Opportunity Attack

**Polearm Master: Opportunity Attack** is a [passive feature](https://bg3.wiki/wiki/Passive_feature)/reaction granted by the [Polearm Master](https://bg3.wiki/wiki/Polearm_Master) feat. It grants the ability to spend a [Reaction](https://bg3.wiki/wiki/Resources#Reaction) to attack an enemy when they come within melee range.

## Description

When wielding a [Glaive](https://bg3.wiki/wiki/Glaives), [Halberd](https://bg3.wiki/wiki/Halberds), [Pike](https://bg3.wiki/wiki/Pikes),*[See: Bugs]* [Quarterstaff](https://bg3.wiki/wiki/Quarterstaves), or [Spear](https://bg3.wiki/wiki/Spears), you can make an [Opportunity Attack](https://bg3.wiki/wiki/Opportunity_Attack) when a target comes within range.

Prerequisite: Must be wielding a glaive, halberd, pike,*[See: Bugs]* quarterstaff, or spear.

## Technical details

UID

`PolearmMaster_AttackOfOpportunity`

## Reaction: Polearm Master: Opportunity Attack

Polearm Master: Opportunity Attack (Reaction)

Make an [Opportunity Attack](https://bg3.wiki/wiki/Opportunity_Attack) whenever a creature enters your reach.

Prerequisite: Must be wielding a glaive, halberd, pike,*[See: Bugs]* quarterstaff, or spear.

- Targets: Nearby enemy
- Ask
- UID `Interrupt_PolearmMaster`

## How to learn

Granted by the feats: [Polearm Master](https://bg3.wiki/wiki/Polearm_Master)

## Notes

- Cannot be triggered by moving forcibly an enemy into the range, for example, by shoving.
- Unlike the regular [Opportunity Attack](https://bg3.wiki/wiki/Opportunity_Attack), this reaction is able to be used while under the protection of [Sanctuary](https://bg3.wiki/wiki/Sanctuary) but will immediately break the effect.
- This passive is not listed on character sheets.

## Bugs

- This reaction is still able to attack targets that have either [Panache](https://bg3.wiki/wiki/Panache) or [Fancy Footwork](https://bg3.wiki/wiki/Fancy_Footwork).
- Due to a reaction timing issue, this reaction does not function with [Sentinel: Snare](https://bg3.wiki/wiki/Sentinel:_Snare) and a weapon with [Extra Reach](https://bg3.wiki/wiki/Extra_Reach) to stop creatures from entering within their 1.5 m (5 ft) melee range. The Opportunity Attack reaction window will prompt at 2.5 m (8 ft), but the attack will not be made until the creature has already moved to within 1.5 m (5 ft).
- The descriptions omit that Polearm Mastery works with [Pikes](https://bg3.wiki/wiki/Pikes) too. Polearm Master is coded to work with any weapon that is tagged as a SPEAR or STAVE (quarterstaffs), and weapons with [Extra Reach](https://bg3.wiki/wiki/Extra_Reach) (Glaives, Halberds and **Pikes**).
