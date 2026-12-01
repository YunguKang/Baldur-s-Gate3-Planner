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

**Eldritch Blast** is a [cantrip (Evocation)](../spells.md). It allows the spellcaster to shoot out an energy beam that deals [Force](https://bg3.wiki/wiki/Force) damage, and can be upgraded with Warlock abilities.

## Description

Conjure a beam of crackling energy. Deals 1d10 [Force](https://bg3.wiki/wiki/Force) damage to a target.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~10**: 1d10 [Force](https://bg3.wiki/wiki/Force)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Range: 18 m (60 ft)
  - Pushes: 4.5 m (15 ft) (with [Repelling Blast](https://bg3.wiki/wiki/Repelling_Blast))

## At higher levels

Unlike other cantrips whose damage increases at certain character levels, Eldritch Blast, instead, creates multiple beams at higher levels:

1d10 (1~10) [Force](https://bg3.wiki/wiki/Force) per ray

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
- Class level 6: [College of Lore](https://bg3.wiki/wiki/College_of_Lore) (via [Magical Secrets](https://bg3.wiki/wiki/Magical_Secrets))
- Class level 10: [Bard](../../classes/bard.md) (via [Magical Secrets](https://bg3.wiki/wiki/Magical_Secrets))

Granted by feats: [Magic Initiate: Warlock](https://bg3.wiki/wiki/Magic_Initiate:_Warlock) and [Spell Sniper](https://bg3.wiki/wiki/Spell_Sniper)

Used by creatures: [Absolute Questioner](https://bg3.wiki/wiki/Absolute_Questioner), [Bolt](https://bg3.wiki/wiki/Bolt), [Delverdenn](https://bg3.wiki/wiki/Delverdenn), [Goblin Warlock](https://bg3.wiki/wiki/Goblin_Warlock), [Greez](https://bg3.wiki/wiki/Greez), [Gurk](https://bg3.wiki/wiki/Gurk), [Helsik](https://bg3.wiki/wiki/Helsik), [Jasin](https://bg3.wiki/wiki/Jasin), [Jivin Mizzrym](https://bg3.wiki/wiki/Jivin_Mizzrym), [Pactsplitter](https://bg3.wiki/wiki/Pactsplitter), [Sumera](https://bg3.wiki/wiki/Sumera), [Tska'an](https://bg3.wiki/wiki/Tska'an), [Tud](https://bg3.wiki/wiki/Tud), and [Z'rell](https://bg3.wiki/wiki/Z'rell)

Other ways to learn:

- There are no scrolls available for [wizards](../../classes/wizard.md) to [transcribe](../../core-rules/transcribing-scrolls.md) to their spellbooks.

## Notes

- The benefits of [Potent Robe](https://bg3.wiki/wiki/Potent_Robe), as well as various effects like [Lightning Charges](https://bg3.wiki/wiki/Lightning_Charges) and [Eldritch Invocations](../../features/other/eldritch-invocation.md) (such as [Agonising Blast](https://bg3.wiki/wiki/Agonising_Blast) or [Repelling Blast](https://bg3.wiki/wiki/Repelling_Blast)), are applied to each beam.
  - While [Repelling Blast](https://bg3.wiki/wiki/Repelling_Blast) applies to each beam, it can only knock back a creature once per cast.
- A target afflicted by [Hex](https://bg3.wiki/wiki/Hex) takes additional 1d6 [Necrotic](https://bg3.wiki/wiki/Necrotic) damage from *each* beam.
- Can be subject to [Counterspell](https://bg3.wiki/wiki/Counterspell).
- When interacting with effects like [Death Ward](https://bg3.wiki/wiki/Death_Ward) and dealing multiple beam attacks to the same creature, assuming the 1st attack is sufficient to [down](../../conditions/downed.md) the creature with Death Ward active, the 2nd attack appears to apply before Death Ward activates. This means that after 2 beam attacks the creature loses Death Ward but remains with 1HP:
  - If the initial attack has 3 beams the creature is downed on the 2nd attack and again for an actual kill on the 3rd attack.
  - In the case of party members with Death Ward applied, they would need to receive 6 (beam) attacks to actually die: 2 to break down the ward, 1 to get downed and 3 more to fail 3 [Death Saving Throws](../../core-rules/death-saving-throw.md). This effect appears to apply to all multi-application attacks such [Magic Missile](../level-1/magic-missile.md) and [Scorching Ray](https://bg3.wiki/wiki/Scorching_Ray) (as of [4.1.1.3669438](https://bg3.wiki/wiki/Patch_notes)).
- The incantation for Eldritch Blast is **Dolor**, Latin for *"pain/anguish"*.
