---
id: arabellas-shadow-entangle
title_en: Arabella's Shadow Entangle
section: spells/level-1
source_url: https://bg3.wiki/wiki/Arabella's_Shadow_Entangle
source_revision: 401647
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Conjuration spells
- Strength saving throws
- Actions
- Bugs
uids:
- Target_TWN_ArabellaPowers_ShadowEnsnare
properties:
  Cost: Action
  Details:
  - STR Save
  - 'Range: 18 m (60 ft)'
  - 'Targets: Shadow or Undead creatures'
  - 'Creates Area: Twisting Vines'
---

# Arabella's Shadow Entangle

**Arabella's Shadow Entangle** is a [level 1 conjuration spell](../spells.md). It allows a character to entangle [Undead](../../races/undead.md) and [shadow](../../races/shadow.md) creatures.

## Description

Cast this upon shadow and undead creatures to [Entangle](../../conditions/entangled.md) them.

The entangling surface can affect any creatures who move through it.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md)
  - Range: 18 m (60 ft)
  - Targets: [Shadow](../../races/shadow.md) or [Undead](../../races/undead.md) creatures
  - Creates Area: Twisting Vines

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_TWN_ArabellaPowers_ShadowEnsnare`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Area: Twisting Vines

**[Twisting Vines](https://bg3.wiki/wiki/Twisting_Vines)**Duration: 10 turnsAoE: 3 m (10 ft) Radius Difficult terrain - movement speed is halved and creatures may become Entangled. Entangled creatures cannot move. Type: [Surface](../../core-rules/areas.md) Condition: Entangled **[Entangled](../../conditions/entangled.md)**Duration: 1 turn[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) • Cannot move.<br>• [Attack Rolls](../../core-rules/attacks.md) against the creature have [Advantage](../../core-rules/advantage.md), while the creature's Attack Rolls and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md) have [Disadvantage](../../core-rules/advantage.md). Condition: Difficult Terrain: Vines **[Difficult Terrain: Vines](../../conditions/difficult-terrain-vines.md)**Duration: Whilst on surface • [Movement speed](../../core-rules/resources.md) halved.

## How to learn

Other ways to learn:

- Save [Arabella](../../creatures/arabella.md) and the [tiefling refugees](../../lore/tiefling-refugees.md), then after meeting her in the [Shadow-Cursed Lands](../../locations/shadow-cursed-lands.md), agree to shelter her in the camp and tell her about her parents' fate during the quest [Find Arabella's Parents](../../quests/find-arabellas-parents.md).
- The spell is granted to the party member who triggers the corresponding cutscene with Arabella and Withers.

## Bugs

- Although this spell's tooltip states it applies [Weavebound Vines](https://bg3.wiki/wiki/Weavebound_Vines) until long rest, it behaves identically to [Entangle](entangle.md).
