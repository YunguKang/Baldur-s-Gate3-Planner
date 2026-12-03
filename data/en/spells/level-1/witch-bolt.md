---
id: witch-bolt
title_en: Witch Bolt
section: spells/level-1
source_url: https://bg3.wiki/wiki/Witch_Bolt
source_revision: 413364
source_lastmod: '2026-11-28T13:23:15Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Level 1 Spells
- Evocation spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Actions
- Sources of Lightning damage
- Recastable spells
uids:
- Projectile_WitchBolt
properties:
  Cost: Action + Level 1 Spell Slot
  'Damage: 1~12': 1d12 Lightning
  Details:
  - Attack Roll
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# Witch Bolt

**Witch Bolt** is a [level 1 evocation spell](../spells.md). It allows spellcasters to hit enemies with a blue ray of electrifying energy that deals [Lightning](../../core-rules/damage-types/lightning.md) damage to them initially and also on subsequent turns.

## Description

Link yourself to a target with a bolt of lightning. Deal an additional 1d12 [Lightning](../../core-rules/damage-types/lightning.md) damage each turn by activating it.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 1 Spell Slot](../spells.md)
- **Damage: 1~12**: 1d12 [Lightning](../../core-rules/damage-types/lightning.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Range: 18 m (60 ft)
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

The initial damage increases by 1d12 [Lightning](../../core-rules/damage-types/lightning.md) per level; damage on subsequent turns is always 1d12 [Lightning](../../core-rules/damage-types/lightning.md).

## Technical details

UID

`Projectile_WitchBolt`

Spell flags

[HasHighGroundRangeExtension](../technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsConcentration](../technical/isconcentration-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md), [RangeIgnoreVerticalThreshold](../technical/rangeignoreverticalthreshold-spell-flag.md)

## Grants:

- [Activate Witch Bolt](../level-0/activate-witch-bolt.md)

## Condition: Witch Bolt

**[Witch Bolt](../../conditions/witch-bolt-condition.md)**

Duration: 10 turns

- The spellcaster can use an [Action](../../core-rules/resources.md) each turn to activate the arc linking it to this creature to automatically deal 1d12 [Lightning](../../core-rules/damage-types/lightning.md) damage.

## How to learn

Classes:

- Class level 1: [Sorcerer](../../classes/sorcerer.md), [Warlock](../../classes/warlock.md), [Wizard](../../classes/wizard.md), and [Draconic Bloodline](../../classes/subclasses/draconic-bloodline.md) (Blue/Lightning Ancestry)
- Class level 3: [Arcane Trickster](../../classes/subclasses/arcane-trickster.md) and [Eldritch Knight](../../classes/subclasses/eldritch-knight.md)

Granted by features:

- [Magic Initiate: Sorcerer](../../features/passive/magic-initiate-sorcerer.md)
- [Magic Initiate: Warlock](../../features/passive/magic-initiate-warlock.md)
- [Magic Initiate: Wizard](../../features/passive/magic-initiate-wizard.md)

Other ways to learn:

- [Wizards](../../classes/wizard.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Witch Bolt](../../items/consumables/scroll-of-witch-bolt.md) to their spellbooks.

## Notes

- The spell ends at the start of the next round if the caster doesn't use [Activate Witch Bolt](../level-0/activate-witch-bolt.md) on their turn.
- Witch Bolt cannot be used with [Metamagic: Twinned Spell](../../features/passive/metamagic-twinned-spell.md).
- The incantation for Witch Bolt is **Perurē**, the Latin command *"Burn/scorch!"*
