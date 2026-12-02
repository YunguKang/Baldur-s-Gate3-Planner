---
id: magic-missile
title_en: Magic Missile
section: spells/level-1
source_url: https://bg3.wiki/wiki/Magic_Missile
source_revision: 444868
source_lastmod: '2026-11-28T13:23:15Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Evocation spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Actions
- Sources of Force damage
- Bugs
uids:
- Projectile_MagicMissile
properties:
  Cost: Action + Level 1 Spell Slot
  'Damage: 6~15': 1d4 + 1 Force + 1d4 + 1 Force + 1d4 + 1 Force
  Details: 'Range: 18 m (60 ft)'
---

# Magic Missile

**Magic Missile** is a [level 1 evocation spell](../spells.md). It allows spellcasters to hit enemies with multiple projectiles that deal [Force](../../core-rules/damage-types/force.md) damage.

## Description

Shoot 3 magical darts, each dealing 1d4 + 1 [Force](../../core-rules/damage-types/force.md) damage. They always hit their target.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 1 Spell Slot](../spells.md)
- **Damage: 6~15**: 1d4 + 1 [Force](../../core-rules/damage-types/force.md)+ 1d4 + 1 [Force](../../core-rules/damage-types/force.md)+ 1d4 + 1 [Force](../../core-rules/damage-types/force.md)
- **Details**: Range: 18 m (60 ft)

## At higher levels

[Upcasting](../../core-rules/upcasting.md): Creates one additional dart per level also dealing 1d4 + 1 [Force](../../core-rules/damage-types/force.md).

## Technical details

UID

`Projectile_MagicMissile`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## How to learn

Classes:

- Class level 1: [Sorcerer](../../classes/sorcerer.md) and [Wizard](../../classes/wizard.md)
- Class level 3: [Arcane Trickster](../../classes/subclasses/arcane-trickster.md) and [Eldritch Knight](../../classes/subclasses/eldritch-knight.md)
- Class level 6: [College of Lore](../../classes/subclasses/college-of-lore.md) (via [Magical Secrets](../../features/other/magical-secrets.md))
- Class level 10: [Bard](../../classes/bard.md) (via [Magical Secrets](../../features/other/magical-secrets.md))

Granted by features:

- [Magic Initiate: Sorcerer](../../features/passive/magic-initiate-sorcerer.md)
- [Magic Initiate: Wizard](../../features/passive/magic-initiate-wizard.md)

Granted by items:

- [Psychic Spark](../../equipment/amulets/psychic-spark.md) (Recharge: [Long rest](../../core-rules/resting.md))
- [Ne'er Misser](../../equipment/weapons/neer-misser.md) (Recharge: [Short rest](../../core-rules/resting.md))

Other ways to learn:

- [Wizards](../../classes/wizard.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Magic Missile](https://bg3.wiki/wiki/Scroll_of_Magic_Missile) to their spellbooks.

## Notes

- Each dart can be targeted individually, but all targets must be chosen before the spell is cast.
- [Shield](shield-spell.md) renders its recipient immune to Magic Missile.
- The level 10 [Evocation School](../../classes/subclasses/evocation-school.md) [Wizard](../../classes/wizard.md) feature [Empowered Evocation](../../features/passive/empowered-evocation.md) add the wizard's [Intelligence](../../core-rules/abilities/intelligence.md) modifier to each missile.
- [Psychic Spark](../../equipment/amulets/psychic-spark.md) adds an extra dart to each casting of Magic Missile (e.g., four total at spell level 1).
- [Callous Glow Ring](../../equipment/rings/callous-glow-ring.md) adds 2 points of [Radiant](../../core-rules/damage-types/radiant.md) damage to each missile if the target is [illuminated](../../conditions/light-condition.md).
- [Coruscation Ring](../../equipment/rings/coruscation-ring.md) provided that the caster is illuminated, inflicts 2 rounds of [Radiating Orb](../../conditions/radiating-orb.md) on the target for each missile.
- [The Spellsparkler](../../equipment/weapons/the-spellsparkler.md) adds 2 [Lightning Charges](../../conditions/lightning-charges.md) to the caster for each missile.
- When interacting with effects like [Death Ward](../level-4/death-ward.md) and dealing multiple missile attacks to the same creature, assuming the 1st attack was sufficient to [down](../../conditions/downed.md) the creature with Death Ward active, the 2nd attack appears to apply before Death Ward activates. This means that after 2 missile attacks the creature loses Death Ward but remains with 1HP:
  - If the initial attack has 3 missiles the creature is downed on the 2nd attack and again for an actual kill on the 3rd attack.
  - In the case of party members with Death Ward applied, they need to receive 6 missile attacks to actually die: 2 to break down the ward, 1 to get downed and 3 more to fail 3 [Death Saving Throws](../../core-rules/death-saving-throw.md). This effect appears to apply to all multi-application attacks such [Scorching Ray](../level-2/scorching-ray.md) and [Eldritch Blast](../level-0/eldritch-blast.md) (as of [4.1.1.3669438](../../meta/patch-notes.md)).
- The incantation for Magic Missile is *Tormentum*, Latin for "Catapult", "Missile", and "Torment".

## Bugs

- When using upcast Magic Missile against enemies with reactions that deal damage or impose saving throws on the caster (e.g., many [legendary actions](../../unsorted/legendary-actions.md) and the [Netherbrain's](../../creatures/the-netherbrain.md) [Retributive Brainquake](https://bg3.wiki/wiki/Retributive_Brainquake)), it's possible that not all of the missiles actually fire before the caster is interrupted, depending on the distance between the caster and the target. When standing in melee with such an enemy, as few as 2 missiles might fire, but because of the missiles' slow travel animation, a full volley of 8 or 9 missiles can be fired from max range.
