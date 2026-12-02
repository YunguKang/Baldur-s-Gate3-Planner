---
id: vampiric-touch
title_en: Vampiric Touch
section: spells/level-3
source_url: https://bg3.wiki/wiki/Vampiric_Touch
source_revision: 379776
source_lastmod: '2026-11-28T13:23:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Necromancy spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Melee spell attacks
- Actions
- Sources of Necrotic damage
- Bugs
- Recastable spells
- Sources of healing
uids:
- Target_VampiricTouch
properties:
  Cost: Action + Level 3 Spell Slot
  'Damage: 3~18': 3d6 Necrotic
  Details:
  - Melee Spell Attack Roll
  - 'Melee: 1.5 m (5 ft)'
  - Concentration
---

# Vampiric Touch

**Vampiric Touch** is a [level 3 necromancy spell](../spells.md). It allows spellcasters at melee range to siphon the life force of their target.

## Description

Touch an enemy to siphon their life force and regain half as many [Hit Points](../../core-rules/hit-points.md).

For 10 turns, you can use **Vampiric Touch** again without expending an additional [Spell Slot](../spells.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 3 Spell Slot](../spells.md)
- **Damage: 3~18**: 3d6 [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - Melee Spell [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

[Upcasting](../../core-rules/upcasting.md): Casting this spell at a higher level deals an extra 1d6 [Necrotic](../../core-rules/damage-types/necrotic.md) damage for each spell slot level above 3rd.

## Technical details

UID

`Target_VampiricTouch`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Vampiric Touch

**[Vampiric Touch](https://bg3.wiki/wiki/Vampiric_Touch_(condition))**

Duration: 10 turns

- Each turn, using an [Action](../../core-rules/resources.md), can recast Vampiric Touch without expending a [Spell Slot](../spells.md).

## How to learn

Classes:

- Class level 5: [Warlock](../../classes/warlock.md), [Wizard](../../classes/wizard.md), [Circle of the Land](../../classes/subclasses/circle-of-the-land.md) (Swamp), and [Death Domain](../../classes/subclasses/death-domain.md) (Domain Spell)
- Class level 6: [College of Lore](../../classes/subclasses/college-of-lore.md) (via [Magical Secrets](../../features/other/magical-secrets.md))
- Class level 10: [Bard](../../classes/bard.md) (via [Magical Secrets](../../features/other/magical-secrets.md))

Other ways to learn:

- [Wizards](../../classes/wizard.md) with a [Level 3 Spell Slot](../spells.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Vampiric Touch](https://bg3.wiki/wiki/Scroll_of_Vampiric_Touch) to their spellbooks.

## Notes

- While active, [Vampiric Touch](https://bg3.wiki/wiki/Vampiric_Touch_(condition)) provides the caster with a *Granted* Vampiric Touch spell of the same level. *Granted spells* are issued to the caster after using the original, and can be recast without spending another spell slot as long as [Concentration](../../core-rules/concentration.md) is not broken. Granted spells are not directly tied to the casters' repertoire of known spells (i.e., their spellbook icon in the game). Therefore, if a granted spell is used when multiclassing, subsequent re-uses use the spellcasting modifier of the most recently acquired spellcasting class rather than the spellcasting modifier that was used for the initial casting of Vampiric Touch. In this case, it may result in an unexpectedly low spell save DC.

## Bugs

- The [Level 4 Spell Slot](../spells.md), [Level 5 Spell Slot](../spells.md), and [Level 6 Spell Slot](../spells.md) versions of the recastable spell lack `PowerLevel` entries which leads to these spell versions appearing on the UI to be the [Level 3 Spell Slot](../spells.md) version, most notably when using a controller. However, these spell versions *do* cast at the correct level.
