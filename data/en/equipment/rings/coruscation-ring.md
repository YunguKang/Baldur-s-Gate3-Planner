---
id: coruscation-ring
title_en: Coruscation Ring
section: equipment/rings
source_url: https://bg3.wiki/wiki/Coruscation_Ring
source_revision: 441215
source_lastmod: '2026-11-26T19:45:05Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Rings
- Uncommon items
- Luminous set
uids:
- MAG_Radiant_RadiatingOrb_Ring
- 3bd041cf-bff5-4464-9002-5c17b957b3c7
- MAG_Radiant_RadiatingOrb_Ring
---

# Coruscation Ring

Coruscation Ring is an uncommon [ring](../other/rings.md) that inflicts [Radiating Orb](../../conditions/radiating-orb.md) on creatures that the wearer deals spell damage to. The wearer must be illuminated for this effect to occur.

Provocative light blooms from the engraved contours of this ring.

## Properties

- [Rings](../other/rings.md)
- Rarity: Uncommon
- Weight: 0.05 kg (0.1 lb)
- Price: 40 gp
- UID `MAG_Radiant_RadiatingOrb_Ring` UUID `3bd041cf-bff5-4464-9002-5c17b957b3c7` Stats `MAG_Radiant_RadiatingOrb_Ring`

### Special

The wearer of this item gains:

- **[Arcane Radiance](../../features/passive/arcane-radiance.md)**: When the wearer deals spell damage while illuminated by a light source,*[[See: Bugs](../../features/passive/arcane-radiance.md)]* they also inflict [Radiating Orb](../../conditions/radiating-orb.md) upon the target for 2 turns.

## Where to find

- [Last Light Inn - Cellar](../../locations/last-light-inn.md) X: 44 Y: -734: in a trapped heavy chest in the cellar of the [Last Light Inn](../../locations/last-light-inn.md)

## Notes

- The chest is in a secret area, which is reached by going through a set of Double Oak Doors that are blocked by a destructible spiderweb and a pile of crates. The room beyond has a Cracked Wall, which, if broken, grants access to a cavernous area guarded by a pack of [Meenlocks](https://bg3.wiki/wiki/Meenlock_(creature)). In its far corner, behind another door, stands the chest.
  - Alternatively, the chest can also be reached by going through the cell next to the Evidence Chest. Its left wall can be broken to gain entry into another room with a door that opens into the area with the chest.
- The chest can be disarmed with a DC 10 [Sleight of Hand](../../core-rules/skills/sleight-of-hand.md) [Check](../../core-rules/abilities.md) and unlocked with a DC 14 [Sleight of Hand](../../core-rules/skills/sleight-of-hand.md) [Check](../../core-rules/abilities.md).
- This item has great synergy with the [Callous Glow Ring](callous-glow-ring.md). When an enemy receives Radiating Orb from Arcane Radiance, they become illuminated, which causes them to take an additional 2 Radiant damage from the Callous Glow Ring.

*Notes included from [Arcane Radiance](../../features/passive/arcane-radiance.md):*

- Multi-hit spells like [Eldritch Blast](../../spells/level-0/eldritch-blast.md), [Magic Missile](../../spells/level-1/magic-missile.md), and [Scorching Ray](../../spells/level-2/scorching-ray.md) apply the effect numerous times.
- [Booming Blade](../../spells/level-0/booming-blade.md) is treated as spell damage and thus inflicts [Radiating Orb](../../conditions/radiating-orb.md).

## Bugs

*Bugs included from [Arcane Radiance](../../features/passive/arcane-radiance.md):*

- Arcane Radiance inflicts [Radiating Orb](../../conditions/radiating-orb.md) regardless of the wearer's light level.
- Arcane Radiance triggers multiple times per attack with spells that include multiple `DealDamage` functions, such as [Booming Blade](../../spells/level-0/booming-blade.md) and the various [Smite](../../spells/other/smite.md) spells.
