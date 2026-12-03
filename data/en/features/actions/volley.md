---
id: volley
title_en: Volley
section: features/actions
source_url: https://bg3.wiki/wiki/Volley
source_revision: 444718
source_lastmod: '2026-11-28T13:25:05Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Ranged weapon attacks
- Actions
uids:
- Target_Volley
properties:
  Cost: Action
  Damage: Normal weapon damage
  Details:
  - Ranged Weapon Attack Roll
  - 'Range: Normal weapon range'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Targets: All non-allied creatures and objects'
---

# Volley

**Volley** is a [Hunter](../../classes/subclasses/hunter.md) ranger weapon action. This ability allows Hunters to attack every enemy in a large area with a ranged weapon rather than a single target.

## Description

Fire a cascade of magical broadheads and bodkin arrows upon nearby foes.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage**: Normal weapon damage
- **Details**
  - Ranged Weapon [Attack Roll](../../core-rules/attacks.md)
  - Range: Normal weapon range
  - AoE: 3 m (10 ft) Radius
  - Targets: All non-allied creatures and objects

## Technical details

UID

`Target_Volley`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## How to learn

Classes:

- Class level 11: [Hunter](../../classes/subclasses/hunter.md)

## Notes

- This is used essentially in place of a normal ranged attack. It cannot hit party members, but it can hit other friendly NPCs. Otherwise, there is no drawback to using this over a normal ranged attack.
- Some properties of items are applied to every creature which is hit but some are applied only to a single creature.
  - There does not seem to be a *simple* rule which creature is affected if only a single creature is affected.
  - It is not obvious which properties apply to every creature and which apply only to a single creature.
  - A list of some useful properties which are applied to every hit enemy:
    - [Amulet of Bhaal](../../equipment/amulets/amulet-of-bhaal.md): Bleed
    - [Bow of the Banshee](../../equipment/weapons/bow-of-the-banshee.md): Frightened
    - [Braindrain Gloves](../../equipment/handwear/braindrain-gloves.md): Mental Fatigue
    - All [Coatings](../../items/consumables/coatings.md), excluding: [Oil of Diminution](../../items/consumables/oil-of-diminution.md) (only one creature Reduced, -1 Weapon Enchantment still applies to every roll), [Oil of Bane](../../items/consumables/oil-of-bane.md), and all toxins
    - [Encrusted with Frost](../../conditions/encrusted-with-frost.md)
    - [Giantbreaker](../../equipment/weapons/giantbreaker.md): Reeling
    - [Gloves of Baneful Striking](../../equipment/handwear/gloves-of-baneful-striking.md): 1d4 penalty to saving throws
    - [Gloves of Power](../../equipment/handwear/gloves-of-power.md): Bane
    - [Harold](../../equipment/weapons/harold.md): Bane
    - [Helmet of Arcane Acuity](../../equipment/headwear/helmet-of-arcane-acuity.md): Arcane Acuity
    - [Radiating Orb](../../conditions/radiating-orb.md)
    - [Ring of Spiteful Thunder](../../equipment/rings/ring-of-spiteful-thunder.md): Daze
    - [Titanstring Bow](../../equipment/weapons/titanstring-bow.md): Additional damage
  - A list of some useful properties which are applied only to a single creature:
    - The following [Coatings](../../items/consumables/coatings.md): [Oil of Diminution](../../items/consumables/oil-of-diminution.md) (only one creature Reduced, -1 Weapon Enchantment still applies to every roll), [Oil of Bane](../../items/consumables/oil-of-bane.md), and all toxins
    - [Hat of Fire Acuity](../../equipment/headwear/hat-of-fire-acuity.md): Arcane Acuity
    - [Hat of Storm Scion's Power](../../equipment/headwear/hat-of-storm-scions-power.md): Arcane Acuity
    - [Reverberation](../../conditions/reverberation.md)
    - [Snowburst Ring](../../equipment/rings/snowburst-ring.md): Ice surface
- During the beta, the description was "Fire a cascade of arrows upon nearby enemies." After release (Patch #2), the description for this action was blank, and in Patch #8, it was finally updated to the current description.
