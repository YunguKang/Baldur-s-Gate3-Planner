---
id: calm-emotions
title_en: Calm Emotions
section: spells/level-2
source_url: https://bg3.wiki/wiki/Calm_Emotions
source_revision: 447330
source_lastmod: '2026-11-30T03:35:41Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Enchantment spells
- Actions
- Bugs
uids:
- Target_CalmEmotions
properties:
  Cost: Action + Level 2 Spell Slot
  Details:
  - 'Range: 18 m (60 ft)'
  - 'AoE: 6 m (20 ft) Radius'
  - Concentration
---

# Calm Emotions

**Calm Emotions** is a [level 2 enchantment spell](../spells.md). It allows spellcasters to magically subdue intense emotions in targeted creatures. The affected target becomes neutral to the creatures it was [hostile](https://bg3.wiki/wiki/Hostile) toward. It also cannot be Charmed or Frightened during the duration of the spell.

## Description

[Humanoids](https://bg3.wiki/wiki/Humanoids) can't be [Charmed](../../conditions/charmed.md), [Frightened](../../conditions/frightened.md), or become enraged.*[See: Bugs]*

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 2 Spell Slot](../spells.md)
- **Details**
  - Range: 18 m (60 ft)
  - AoE: 6 m (20 ft) Radius
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_CalmEmotions`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Calmed

**[Calmed](https://bg3.wiki/wiki/Calmed)**

Duration: 10 turns

- Can't be [Charmed](../../conditions/technical/charmed-status-group.md) or [Frightened](../../conditions/technical/frightened-status-group.md), and can't [Rage](../../features/actions/rage.md).

## How to learn

Classes:

- Class level 3: [Bard](../../classes/bard.md), [Cleric](../../classes/cleric.md), and [The Archfey](../../classes/subclasses/the-archfey.md)

## Notes

- When used on targets who are already Charmed, Frightened, or Enraged, this spell ends those mind-affecting conditions immediately.
- A number of enemies have unique rage-like affects that can be removed with Calm Emotions. This includes any effect in the [Rage status group](https://bg3.wiki/wiki/SG_Rage) such as:
  - [Owlbear's Rage](https://bg3.wiki/wiki/Owlbear's_Rage) used by [Owlbears](../../creatures/owlbear.md). Note that Calm Emotions also removes the debuff [Distressed](https://bg3.wiki/wiki/Distressed) from the Owlbear mother.
  - [Spider Queen's Wrath](https://bg3.wiki/wiki/Spider_Queen's_Wrath_(condition)) used by the [Phase Spider Matriarch](../../creatures/phase-spider-matriarch.md)
  - [Frenzied Fury](https://bg3.wiki/wiki/Frenzied_Fury_(condition)) used by [Flind](../../creatures/flind.md)
  - [Bloodlust](https://bg3.wiki/wiki/Bloodlust_(condition)) used by [Redcaps](https://bg3.wiki/wiki/Redcap_(creature))
  - [Berserk](../../conditions/berserk-condition.md) from [Flesh](https://bg3.wiki/wiki/Flesh)
  - [Deathbringer's Legacy](https://bg3.wiki/wiki/Deathbringer's_Legacy_(condition,_Sarevok)) from [Sarevok Anchev](../../creatures/sarevok-anchev.md)
  - [Deathbringer's Legacy](https://bg3.wiki/wiki/Deathbringer's_Legacy_(condition,_Orin)) from [Orin](../../creatures/orin.md)
  - [A Mist Most Scarlet](https://bg3.wiki/wiki/A_Mist_Most_Scarlet) from Orin

## Bugs

- Despite the description, there are no Humanoid-only targeting restrictions.
