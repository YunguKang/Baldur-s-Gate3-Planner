---
id: ice-knife
title_en: Ice Knife
section: spells/level-1
source_url: https://bg3.wiki/wiki/Ice_Knife
source_revision: 419656
source_lastmod: '2026-11-28T13:23:49Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Level 1 Spells
- Conjuration spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Dexterity saving throws
- Actions
- Sources of Piercing damage
- Sources of Cold damage
- Spells that can be cast while silenced
uids:
- Projectile_IceKnife
- Projectile_IceKnife_2
- Projectile_IceKnife_3
- Projectile_IceKnife_4
- Projectile_IceKnife_5
- Projectile_IceKnife_6
- Projectile_MAG_IceKnife
- Projectile_MAG_IceKnife_MonkGloves
- Projectile_WYR_SmugglersCave_IceKnife_3
- Projectile_LOW_BhaalCultist_IceKnife
properties:
  Cost: Action + Level 1 Spell Slot
  'Damage: 3~22': 1d10 Piercing + 2d6 Cold
  Details:
  - 'Attack Roll (On Miss: The shard of ice still explodes.)'
  - 'DEX Save (On Save: The damage from the explosion is negated)'
  - 'Range: 18 m (60 ft)'
  - 'AoE: 2 m (7 ft) Radius'
  - 'Creates Area: Ice'
---

# Ice Knife

> For the equivalent [Way of the Four Elements](../../classes/subclasses/way-of-the-four-elements.md) Monk spell, see [Blade of Rime](../../features/actions/blade-of-rime.md).

**Ice Knife** is a [level 1 conjuration spell](../spells.md). It allows the caster to throw a shard of ice, which explodes and leaves behind an icy surface.

## Description

Throw a shard of ice that deals 1d10 [Piercing](../../core-rules/damage-types/piercing.md) damage. It explodes and deals 2d6 [Cold](../../core-rules/damage-types/cold.md) damage to anyone nearby. It leaves an [Ice](../../core-rules/surfaces/ice.md) surface. On miss, the shard of ice still explodes.

This spell can be cast while you are [Silenced](../../conditions/silenced.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 1 Spell Slot](../spells.md)
- **Damage: 3~22**: 1d10 [Piercing](../../core-rules/damage-types/piercing.md)+ 2d6 [Cold](../../core-rules/damage-types/cold.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md) (On Miss: The shard of ice still explodes.)
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) (On Save: The damage from the explosion is negated)
  - Range: 18 m (60 ft)
  - AoE: 2 m (7 ft) Radius
  - Creates Area: Ice

## At higher levels

[Upcast](../spells.md): Casting this spell at a higher level deals an extra 1d6 [Cold](../../core-rules/damage-types/cold.md) damage for each [Spell Slot Level](../spells.md) above 1st.

## Technical details

UIDs

`Projectile_IceKnife`

Normal level 1 variant

`Projectile_IceKnife_2`

Upcasted level 2 variant

`Projectile_IceKnife_3`

Upcasted level 3 variant

`Projectile_IceKnife_4`

Upcasted level 4 variant

`Projectile_IceKnife_5`

Upcasted level 5 variant

`Projectile_IceKnife_6`

Upcasted level 6 variant

`Projectile_MAG_IceKnife`

Once per rest variant available through Frost Prince

`Projectile_MAG_IceKnife_MonkGloves`

Once per rest variant available through Snow-Dusted Monastery Gloves

`Projectile_WYR_SmugglersCave_IceKnife_3`

NPC-only variant used by Charming Latham

`Projectile_LOW_BhaalCultist_IceKnife`

NPC-only variant used by Invokers of Bhaal

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Area: Ice

**[Ice](../../core-rules/surfaces/ice.md)**Duration: 2 turnsAoE: 2 m (7 ft) Radius Difficult terrain - [movement speed](../../core-rules/resources.md) is halved and creatures may fall Prone. Type: [Surface](../../core-rules/areas.md) Condition: Prone **[Prone](../../conditions/prone.md)**Duration: 1 turn[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) • Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).<br>• Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.<br>• A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.<br>• Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).<br>• If a creatures falls Prone on its turn, the turn immediately ends. Condition: Difficult Terrain **[Difficult Terrain](../../conditions/difficult-terrain.md)**Duration: Whilst on surface • [Movement Speed](../../core-rules/resources.md) halved

## How to learn

Classes:

- Class level 1: [Druid](../../classes/druid.md), [Sorcerer](../../classes/sorcerer.md), and [Wizard](../../classes/wizard.md)
- Class level 3: [Arcane Trickster](../../classes/subclasses/arcane-trickster.md) and [Eldritch Knight](../../classes/subclasses/eldritch-knight.md)
- Class level 6: [College of Lore](../../classes/subclasses/college-of-lore.md) (via [Magical Secrets](../../features/other/magical-secrets.md))
- Class level 10: [Bard](../../classes/bard.md) (via [Magical Secrets](../../features/other/magical-secrets.md))

Granted by features:

- [Magic Initiate: Druid](../../features/passive/magic-initiate-druid.md)
- [Magic Initiate: Sorcerer](../../features/passive/magic-initiate-sorcerer.md)
- [Magic Initiate: Wizard](../../features/passive/magic-initiate-wizard.md)

Granted by items:

- [Frost Prince](../../equipment/amulets/frost-prince.md) (Recharge: [Long rest](../../core-rules/resting.md))
- [Snow-Dusted Monastery Gloves](https://bg3.wiki/wiki/Snow-Dusted_Monastery_Gloves) (Recharge: [Long rest](../../core-rules/resting.md))

Other ways to learn:

- [Wizards](../../classes/wizard.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Ice Knife](https://bg3.wiki/wiki/Scroll_of_Ice_Knife) to their spellbooks.

## Notes

- Creatures on [Ice](../../core-rules/surfaces/ice.md) fall [Prone](../../conditions/prone.md) if they fail a [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throw](../../core-rules/saving-throws.md).
