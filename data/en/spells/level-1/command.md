---
id: command
title_en: Command
section: spells/level-1
source_url: https://bg3.wiki/wiki/Command
source_revision: 444655
source_lastmod: '2026-11-28T13:23:27Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Enchantment spells
- Spells that gain benefits at higher levels
- Wisdom saving throws
- Actions
uids:
- Target_Command_Container
properties:
  Cost: Action + Level 1 Spell Slot
  Details:
  - WIS Save
  - 'Range: 18 m (60 ft)'
---

# Command

**Command** is a [level 1 enchantment spell](../spells.md). It allows spellcasters to order their target to flee, move closer, freeze, drop to the ground, or drop their weapon.

## Description

Command a creature to flee, move closer, freeze, drop to the ground or drop its weapon. The target must succeed on a [Wisdom](../../core-rules/abilities/wisdom.md) [Saving Throw](../../core-rules/saving-throws.md) in order to resist the effects.

No effect on undead.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 1 Spell Slot](../spells.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md)
  - Range: 18 m (60 ft)

## At higher levels

[Upcasting](../../core-rules/upcasting.md): Affects an additional target for each spell slot level above 1st.

## Technical details

UID

`Target_Command_Container`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Variants

- [Command: Approach](https://bg3.wiki/wiki/Command:_Approach)
- [Command: Drop](https://bg3.wiki/wiki/Command:_Drop)
- [Command: Flee](https://bg3.wiki/wiki/Command:_Flee)
- [Command: Grovel](https://bg3.wiki/wiki/Command:_Grovel)
- [Command: Halt](https://bg3.wiki/wiki/Command:_Halt)

## How to learn

Classes:

- Class level 1: [Cleric](../../classes/cleric.md), [The Fiend](../../classes/subclasses/the-fiend.md), and [Knowledge Domain](../../classes/subclasses/knowledge-domain.md) (Domain Spell)
- Class level 2: [Paladin](../../classes/paladin.md)
- Class level 3: [Oath of the Crown](../../classes/subclasses/oath-of-the-crown.md) (Oath Spell)
- Class level 6: [College of Lore](../../classes/subclasses/college-of-lore.md) (via [Magical Secrets](../../features/other/magical-secrets.md))
- Class level 10: [Bard](../../classes/bard.md) (via [Magical Secrets](../../features/other/magical-secrets.md))

Granted by feats: [Magic Initiate: Cleric](../../features/passive/magic-initiate-cleric.md)

Granted by items:

- [Gauntlet of the Tyrant](https://bg3.wiki/wiki/Gauntlet_of_the_Tyrant) (Recharge: [Long rest](../../core-rules/resting.md))
- [Salty Scimitar(rrr)](../../equipment/weapons/salty-scimitar-rrr.md) (Recharge: [Long rest](../../core-rules/resting.md))

## Notes

- A creature will not obey a command that is directly harmful, such as [Command: Approach](https://bg3.wiki/wiki/Command:_Approach) through a damaging surface. However, a creature will obey *indirectly* harmful commands, such as [Command: Approach](https://bg3.wiki/wiki/Command:_Approach) causing [Opportunity Attacks](../../features/passive/opportunity-attack.md) as the creature leaves the threat range of melee creatures. This can cause a creature to take massive damage when surrounded.
- Arguably one of the most useful spells in the game, this spell does not require [concentration](../../core-rules/concentration.md) and can be used immediately, while on the [Nautiloid](../../locations/nautiloid.md) in the [Prologue](../../quests/escape-the-nautiloid.md) – and throughout all three Acts of the game – to temporarily disable (most) opponents or force them to [drop](https://bg3.wiki/wiki/Command:_Drop) their weapon, often to highly advantageous effect.
- A [sorcerer](../../classes/sorcerer.md) can double the length of Command using [Metamagic: Extended Spell](../../features/passive/metamagic-extended-spell.md). Notably, targets are only given the chance to roll a saving throw when the spell is initially cast; if they fail, they are effectively disabled for two turns without the opportunity to roll again.
