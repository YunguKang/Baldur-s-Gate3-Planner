---
id: scorching-ray
title_en: Scorching Ray
section: spells/level-2
source_url: https://bg3.wiki/wiki/Scorching_Ray
source_revision: 444867
source_lastmod: '2026-11-28T13:23:16Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Evocation spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Actions
- Sources of Fire damage
- Bugs
uids:
- Projectile_ScorchingRay
properties:
  Cost: Action + Level 2 Spell Slot
  'Damage: 6~36': 2d6 Fire + 2d6 Fire + 2d6 Fire
  Details:
  - Ranged Spell Attack Roll
  - 'Range: 18 m (60 ft)'
---

# Scorching Ray

> For the equivalent [Way of the Four Elements](../../classes/subclasses/way-of-the-four-elements.md) [Monk](../../classes/monk.md) spell, see [Embrace of the Inferno](../../features/actions/embrace-of-the-inferno.md).

**Scorching Ray** is a [level 2 evocation spell](../spells.md). It allows spellcasters to hurl 3 rays of fire at one or more targets within range. Each ray has a separate [Attack Roll](../../core-rules/attacks.md) and deals [Fire](../../core-rules/damage-types/fire.md) damage.

## Description

Hurl **3** rays of fire. Each ray deals 2d6 [Fire](../../core-rules/damage-types/fire.md) damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 2 Spell Slot](../spells.md)
- **Damage: 6~36**: 2d6 [Fire](../../core-rules/damage-types/fire.md)+ 2d6 [Fire](../../core-rules/damage-types/fire.md)+ 2d6 [Fire](../../core-rules/damage-types/fire.md)
- **Details**
  - Ranged Spell [Attack Roll](../../core-rules/attacks.md)
  - Range: 18 m (60 ft)

## At higher levels

[Upcasting](../../core-rules/upcasting.md): Casting this spell at a higher level hurls an additional ray for each spell slot level above 2nd.

## Technical details

UID

`Projectile_ScorchingRay`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## How to learn

Classes:

- Class level 3: [Light Domain](../../classes/subclasses/light-domain.md) (Domain Spell), [Sorcerer](../../classes/sorcerer.md), [The Fiend](../../classes/subclasses/the-fiend.md), and [Wizard](../../classes/wizard.md)
- Class level 6: [College of Lore](../../classes/subclasses/college-of-lore.md) (via [Magical Secrets](../../features/other/magical-secrets.md))
- Class level 7: [Eldritch Knight](../../classes/subclasses/eldritch-knight.md)
- Class level 8: [Arcane Trickster](../../classes/subclasses/arcane-trickster.md)
- Class level 10: [Bard](../../classes/bard.md) (via [Magical Secrets](../../features/other/magical-secrets.md))

Granted by items:

- [Circlet of Blasting](../../equipment/headwear/circlet-of-blasting.md) (Recharge: [Long rest](../../core-rules/resting.md))
- [Gloves of Cinder and Sizzle](https://bg3.wiki/wiki/Gloves_of_Cinder_and_Sizzle) (Recharge: [Long rest](../../core-rules/resting.md))
- [Hellfire Hand Crossbow](../../equipment/weapons/hellfire-hand-crossbow.md) (Recharge: [Short rest](../../core-rules/resting.md))
- [Scroll of Scorching Ray](https://bg3.wiki/wiki/Scroll_of_Scorching_Ray)

Other ways to learn:

- [Wizards](../../classes/wizard.md) with a [Level 2 Spell Slot](../spells.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Scorching Ray](https://bg3.wiki/wiki/Scroll_of_Scorching_Ray) to their spellbooks.

## Notes

- Any bonus damage provided by passives and conditions is applied to *each* ray. Examples include [Hex](../level-1/hex.md), [Elemental Affinity: Damage](../../features/passive/elemental-affinity-damage.md), [Hexblade's Curse](../../conditions/hexblades-curse-condition.md) and the [Callous Glow Ring](../../equipment/rings/callous-glow-ring.md).
- When interacting with effects like [Death Ward](../level-4/death-ward.md) and dealing multiple ray attacks to the same creature, assuming the 1st attack was sufficient to [down](../../conditions/downed.md) the creature with Death Ward active, the 2nd attack appears to apply before Death Ward activates. This means that after 2 ray attacks the creature loses Death Ward but remains with 1HP:
  - If the initial attack has 3 rays the creature is downed on the 2nd ray attack and again for an actual kill on the 3rd ray attack.
  - In the case of party members with Death Ward applied, they need to receive 6 ray attacks to actually die: 2 to break down the ward, 1 to get downed and 3 more to fail 3 [Death Saving Throws](../../core-rules/death-saving-throw.md). This effect appears to apply to all multi-application attacks such as [Eldritch Blast](../level-0/eldritch-blast.md) and [Magic Missile](../level-1/magic-missile.md) (as of [4.1.1.3669438](../../meta/patch-notes.md)).
- The incantation for Scorching Ray is *Ardē*, the Latin command "Burn/blaze!"

## Bugs

- When using upcast Scorching Ray against enemies with reactions that deal damage or impose saving throws on the caster (e.g., many [legendary actions](../../unsorted/legendary-actions.md) and the [Netherbrain's](../../creatures/the-netherbrain.md) [Retributive Brainquake](https://bg3.wiki/wiki/Retributive_Brainquake)), only the first few rays of Scorching Ray actually fire before the caster is interrupted, usually 2 or 3 depending on the distance between the caster and the target.
