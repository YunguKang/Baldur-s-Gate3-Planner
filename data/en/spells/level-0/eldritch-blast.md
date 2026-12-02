---
id: eldritch-blast
title_en: Eldritch Blast
section: spells/level-0
source_url: https://bg3.wiki/wiki/Eldritch_Blast
source_revision: 431000
source_lastmod: '2026-11-28T13:21:47Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Cantrips
- Evocation spells
- Spells that gain benefits at higher levels
- Actions
- Sources of Force damage
- Actions that push or pull
uids:
- Projectile_EldritchBlast
properties:
  Cost: Action
  'Damage: 1~10': 1d10 Force
  Details:
  - Attack Roll
  - 'Range: 18 m (60 ft)'
  - 'Pushes: 4.5 m (15 ft) (with Repelling Blast)'
---

# Eldritch Blast

**Eldritch Blast** is a [cantrip (Evocation)](../spells.md). It allows the spellcaster to shoot out an energy beam that deals [Force](../../core-rules/damage-types/force.md) damage, and can be upgraded with Warlock abilities.

## Description

Conjure a beam of crackling energy. Deals 1d10 [Force](../../core-rules/damage-types/force.md) damage to a target.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~10**: 1d10 [Force](../../core-rules/damage-types/force.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Range: 18 m (60 ft)
  - Pushes: 4.5 m (15 ft) (with [Repelling Blast](../../features/passive/repelling-blast.md))

## At higher levels

Unlike other cantrips whose damage increases at certain character levels, Eldritch Blast, instead, creates multiple beams at higher levels:

1d10 (1~10) [Force](../../core-rules/damage-types/force.md) per ray

- **2** beams at [character level](../../core-rules/character-level.md) 5
- **3** beams at character level 10

You can either target a single creature or multiple creatures with the beams. Each beam rolls a separate [Attack Roll](../../core-rules/attacks.md) and is affected by the selected [Eldritch Invocations](../../features/other/eldritch-invocation.md) (see notes for further details).

## Technical details

UID

`Projectile_EldritchBlast`

Spell flags

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), DisplayDamageModifiers, [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## How to learn

Classes:

- Class level 1: [Warlock](../../classes/warlock.md)
- Class level 6: [College of Lore](../../classes/subclasses/college-of-lore.md) (via [Magical Secrets](../../features/other/magical-secrets.md))
- Class level 10: [Bard](../../classes/bard.md) (via [Magical Secrets](../../features/other/magical-secrets.md))

Granted by feats: [Magic Initiate: Warlock](../../features/passive/magic-initiate-warlock.md) and [Spell Sniper](../../features/passive/spell-sniper.md)

Used by creatures: [Absolute Questioner](https://bg3.wiki/wiki/Absolute_Questioner), [Bolt](https://bg3.wiki/wiki/Bolt), [Delverdenn](../../creatures/delverdenn.md), [Goblin Warlock](https://bg3.wiki/wiki/Goblin_Warlock), [Greez](../../creatures/greez.md), [Gurk](https://bg3.wiki/wiki/Gurk), [Helsik](../../creatures/helsik.md), [Jasin](https://bg3.wiki/wiki/Jasin), [Jivin Mizzrym](https://bg3.wiki/wiki/Jivin_Mizzrym), [Pactsplitter](https://bg3.wiki/wiki/Pactsplitter), [Sumera](https://bg3.wiki/wiki/Sumera), [Tska'an](../../creatures/tskaan.md), [Tud](https://bg3.wiki/wiki/Tud), and [Z'rell](../../creatures/zrell.md)

Other ways to learn:

- There are no scrolls available for [wizards](../../classes/wizard.md) to [transcribe](../../core-rules/transcribing-scrolls.md) to their spellbooks.

## Notes

- The benefits of [Potent Robe](../../equipment/armour/potent-robe.md), as well as various effects like [Lightning Charges](../../conditions/lightning-charges.md) and [Eldritch Invocations](../../features/other/eldritch-invocation.md) (such as [Agonising Blast](../../features/passive/agonising-blast.md) or [Repelling Blast](../../features/passive/repelling-blast.md)), are applied to each beam.
  - While [Repelling Blast](../../features/passive/repelling-blast.md) applies to each beam, it can only knock back a creature once per cast.
- A target afflicted by [Hex](../level-1/hex.md) takes additional 1d6 [Necrotic](../../core-rules/damage-types/necrotic.md) damage from *each* beam.
- Can be subject to [Counterspell](../level-3/counterspell.md).
- When interacting with effects like [Death Ward](../level-4/death-ward.md) and dealing multiple beam attacks to the same creature, assuming the 1st attack is sufficient to [down](../../conditions/downed.md) the creature with Death Ward active, the 2nd attack appears to apply before Death Ward activates. This means that after 2 beam attacks the creature loses Death Ward but remains with 1HP:
  - If the initial attack has 3 beams the creature is downed on the 2nd attack and again for an actual kill on the 3rd attack.
  - In the case of party members with Death Ward applied, they would need to receive 6 (beam) attacks to actually die: 2 to break down the ward, 1 to get downed and 3 more to fail 3 [Death Saving Throws](../../core-rules/death-saving-throw.md). This effect appears to apply to all multi-application attacks such [Magic Missile](../level-1/magic-missile.md) and [Scorching Ray](../level-2/scorching-ray.md) (as of [4.1.1.3669438](../../meta/patch-notes.md)).
- The incantation for Eldritch Blast is **Dolor**, Latin for *"pain/anguish"*.
