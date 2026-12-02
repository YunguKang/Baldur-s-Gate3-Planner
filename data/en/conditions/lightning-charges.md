---
id: lightning-charges
title_en: Lightning Charges
section: conditions
source_url: https://bg3.wiki/wiki/Lightning_Charges
source_revision: 447003
source_lastmod: '2026-11-28T13:54:33Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No stack priority (temp)
- No status properties (temp)
- Damage Rider As Source
- Has tick type
- Has stack type
- Bugs
- Conditions
uids:
- MAG_CHARGED_LIGHTNING
- MAG_CHARGED_LIGHTNING
---

# Lightning Charges

> This article is about the condition. For items that grant or interact with it, see [Sparkstruck set](../equipment/sets/sparkstruck-set.md).

**Lightning Charges**

- Lightning courses through you. You have +1 to [Attack Rolls](../core-rules/attacks.md) and deal an additional 1 [Lightning](../core-rules/damage-types/lightning.md) damage.
- If you gain 5 charges, they are consumed the next time you deal damage, and you deal an additional 1d8 [Lightning](../core-rules/damage-types/lightning.md)[DRS](../core-rules/damage-mechanics.md) damage.
- You lose 1 charge per turn.

## Technical details

UID

`MAG_CHARGED_LIGHTNING`

[Stack ID](../core-rules/conditions.md): `MAG_CHARGED_LIGHTNING`

[Loses duration](../core-rules/conditions.md): start of turn

[If already applied](../core-rules/conditions.md): add to duration

## Notes

- The extra damage is added to [Falling damage](../core-rules/falling-damage.md) if the falling creature was shoved or pushed by someone with Lightning Charges.
- Enemies with lightning resistance do not receive the additional 1 [Lightning](../core-rules/damage-types/lightning.md) damage.
- Patch #3 changed how Lightning Charge damages enemies:
  - For Area of Effect spells such as [Shatter](../spells/level-2/shatter.md), the Lightning Charge damage is now dealt to every target hit.
  - For spells with two damage components such as [Ice Knife](../spells/level-1/ice-knife.md) or [Ice Storm](../spells/level-4/ice-storm.md), Lightning Charge damage is added to every component that damages a target.
  - [Draconic Bloodline](../classes/subclasses/draconic-bloodline.md) [Sorcerers](../classes/sorcerer.md) with a Lightning Ancestor can no longer increase the Lightning charge damage through [Elemental Affinity](../features/passive/elemental-affinity-damage.md).

## Bugs

- The hidden technical condition which applies the lightning damage also triggers [Arcane Echomalefaction](../features/passive/arcane-echomalefaction.md) and [Coldbrim Chill](../features/passive/coldbrim-chill.md) against enemy targets.

## Sources of Lightning Charges

- [Crackling with Kereska's Lightning](https://bg3.wiki/wiki/Crackling_with_Kereska's_Lightning)
- [Conductive Strikes](https://bg3.wiki/wiki/Conductive_Strikes)
- [Electric Blood](../features/passive/electric-blood.md)
- [Electric Veins](../features/passive/electric-veins.md)
- [Speedy Sparks](../features/passive/speedy-sparks.md)
- [Watersparks](../features/passive/watersparks.md)
