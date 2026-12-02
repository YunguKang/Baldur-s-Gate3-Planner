---
id: sentinel-snare
title_en: 'Sentinel: Snare'
section: features/passive
source_url: https://bg3.wiki/wiki/Sentinel:_Snare
source_revision: 433103
source_lastmod: '2026-11-28T13:23:04Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Passive features
- Applies to Wild Shape
uids:
- Sentinel_ZeroSpeed
---

# Sentinel: Snare

**Sentinel: Snare** is a [passive feature](../../core-rules/passive-feature.md) granted by the [Sentinel](../../feats/feats.md) feat. It makes [Opportunity Attacks](opportunity-attack.md) stop enemies in their tracks.

## Description

When you hit a creature with an [Opportunity Attack](opportunity-attack.md), it can no longer move for the rest of its turn.

## Technical details

UID

`Sentinel_ZeroSpeed`

Property flags: Highlighted

## Condition: Sentinel Foe

**[Sentinel Foe](https://bg3.wiki/wiki/Sentinel_Foe)**

Duration: 1 turn

- Can't move. Restrained by an [Opportunity Attack](opportunity-attack.md) from a Sentinel.

## How to learn

Granted by the feats: [Sentinel](../../feats/feats.md)

Used by creatures:

- [Blythe](https://bg3.wiki/wiki/Blythe), [Cirian](https://bg3.wiki/wiki/Cirian), [Derysia](https://bg3.wiki/wiki/Derysia), [Eni](https://bg3.wiki/wiki/Eni), [Feona](https://bg3.wiki/wiki/Feona), [Fustian](https://bg3.wiki/wiki/Fustian), [Glyria](https://bg3.wiki/wiki/Glyria), [Hoarding Merregon](https://bg3.wiki/wiki/Hoarding_Merregon), [Kevo Phogge](https://bg3.wiki/wiki/Kevo_Phogge), [Luke](https://bg3.wiki/wiki/Luke), [M'alice](https://bg3.wiki/wiki/M'alice), [Merregon Legionnaire](https://bg3.wiki/wiki/Merregon_Legionnaire), [Mitchia](../../creatures/mitchia.md), [Nov Shmoz](https://bg3.wiki/wiki/Nov_Shmoz), [Rycke](../../creatures/rycke.md), [Spaulder](https://bg3.wiki/wiki/Spaulder), [Vengeful Merregon](../../creatures/vengeful-merregon.md)

## Notes

- This feature does not interact with [War Caster: Opportunity Spell](war-caster-opportunity-spell.md).

## Bugs

- When used by unarmed characters, such as monks and druids in Wild Shape, the Damage Roll is empty in the combat log as this passive forces a melee weapon attack via `Target_Sentinel_AttackOfOpportunity` instead of the typical `UseAttack()` function. [Unarmed Strike](../actions/unarmed-strike.md) damage will still be correctly dealt.
