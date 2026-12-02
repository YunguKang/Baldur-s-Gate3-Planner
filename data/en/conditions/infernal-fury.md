---
id: infernal-fury
title_en: Infernal Fury
section: conditions
source_url: https://bg3.wiki/wiki/Infernal_Fury
source_revision: 446903
source_lastmod: '2026-11-28T13:54:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Bugs
- Conditions
uids:
- ORI_KARLACH_INFERNAL_FURY
- ORI_KARLACH_INFERNAL_FURY
---

# Infernal Fury

**Infernal Fury**

- The hatred and pain of a captured soul fuels [Karlach's](../creatures/karlach.md) infernal machine.

- Her weapon and unarmed attacks deal an additional 1d4 [Fire](../core-rules/damage-types/fire.md) damage when she is [Raging](rage-condition.md) or when her [Hit Points](../core-rules/hit-points.md) drop below 25%.

## Technical details

UID

`ORI_KARLACH_INFERNAL_FURY`

[Stack ID](../core-rules/conditions.md): `ORI_KARLACH_INFERNAL_FURY`

## Notes

- Does not work while in wild shape form.

## Bugs

- Karlach deals *two* extra instances of 1d4 [Fire](../core-rules/damage-types/fire.md) damage (for a total of 2d4) when making an [Unarmed Strike](../features/actions/unarmed-strike.md) with the Infernal Fury buff active. She deals this extra damage regardless of her class, raging status, and current hit points.
- Karlach deals an extra instance of 1d4 [Fire](../core-rules/damage-types/fire.md) damage when making a weapon attack when she is raging OR when she is below 25% of her [Hit Points](../core-rules/hit-points.md).
  - This stacks with itself, meaning she will deal *two* extra instances of 1d4 [Fire](../core-rules/damage-types/fire.md) damage (for a total of 2d4) when making a weapon attack while [Raging](rage-condition.md) and below 25% [Hit Points](../core-rules/hit-points.md).

## Sources of Infernal Fury

- [Soul Coin](../items/other/soul-coin.md)

## Creatures with Infernal Fury

- [Karlach](../creatures/karlach.md)
