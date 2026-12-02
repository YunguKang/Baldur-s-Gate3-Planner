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

**Polearm Master: Opportunity Attack** is a [passive feature](../../core-rules/passive-feature.md)/reaction granted by the [Polearm Master](../../feats/feats.md) feat. It grants the ability to spend a [Reaction](../../core-rules/resources.md) to attack an enemy when they come within melee range.

## Description

When wielding a [Glaive](../../equipment/other/glaives.md), [Halberd](../../equipment/other/halberds.md), [Pike](../../equipment/other/pikes.md),*[See: Bugs]* [Quarterstaff](../../equipment/other/quarterstaves.md), or [Spear](../../equipment/other/spears.md), you can make an [Opportunity Attack](opportunity-attack.md) when a target comes within range.

Prerequisite: Must be wielding a glaive, halberd, pike,*[See: Bugs]* quarterstaff, or spear.

## Technical details

UID

`PolearmMaster_AttackOfOpportunity`

## Reaction: Polearm Master: Opportunity Attack

Polearm Master: Opportunity Attack (Reaction)

Make an [Opportunity Attack](opportunity-attack.md) whenever a creature enters your reach.

Prerequisite: Must be wielding a glaive, halberd, pike,*[See: Bugs]* quarterstaff, or spear.

- Targets: Nearby enemy
- Ask
- UID `Interrupt_PolearmMaster`

## How to learn

Granted by the feats: [Polearm Master](../../feats/feats.md)

## Notes

- Cannot be triggered by moving forcibly an enemy into the range, for example, by shoving.
- Unlike the regular [Opportunity Attack](opportunity-attack.md), this reaction is able to be used while under the protection of [Sanctuary](../../spells/level-1/sanctuary.md) but will immediately break the effect.
- This passive is not listed on character sheets.

## Bugs

- This reaction is still able to attack targets that have either [Panache](../actions/panache.md) or [Fancy Footwork](fancy-footwork.md).
- Due to a reaction timing issue, this reaction does not function with [Sentinel: Snare](sentinel-snare.md) and a weapon with [Extra Reach](../../equipment/weapon-properties/extra-reach.md) to stop creatures from entering within their 1.5 m (5 ft) melee range. The Opportunity Attack reaction window will prompt at 2.5 m (8 ft), but the attack will not be made until the creature has already moved to within 1.5 m (5 ft).
- The descriptions omit that Polearm Mastery works with [Pikes](../../equipment/other/pikes.md) too. Polearm Master is coded to work with any weapon that is tagged as a SPEAR or STAVE (quarterstaffs), and weapons with [Extra Reach](../../equipment/weapon-properties/extra-reach.md) (Glaives, Halberds and **Pikes**).
