---
id: phantasmal-killer
title_en: Phantasmal Killer
section: spells/level-4
source_url: https://bg3.wiki/wiki/Phantasmal_Killer
source_revision: 441495
source_lastmod: '2026-11-28T13:24:19Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Illusion spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Wisdom saving throws
- Actions
- Sources of Psychic damage
- Bugs
uids:
- Target_PhantasmalKiller
properties:
  Cost: Action + Level 4 Spell Slot
  'Damage: 4~40': 4d10 Psychic (Per turn)
  Details:
  - WIS Save
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# Phantasmal Killer

**Phantasmal Killer** is a [level 4 illusion spell](../spells.md). It allows spellcasters to temporarily haunt a creatures mind with illusions, dealing damage, preventing movement, and imposing Disadvantage on Ability Checks and Attack Rolls.

## Description

Haunt a creature with illusions of its greatest fears. It takes 4d10 [Psychic](../../core-rules/damage-types/psychic.md) damage per turn, cannot move, has [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 4 Spell Slot](../spells.md)
- **Damage: 4~40**: 4d10 [Psychic](../../core-rules/damage-types/psychic.md) (Per turn)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md)
  - Range: 18 m (60 ft)
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

[Upcast](../../core-rules/upcasting.md): When this spell is cast at 5th level or higher, it deals an additional 1d10 [Psychic](../../core-rules/damage-types/psychic.md) damage per level per turn.

## Technical details

UID

`Target_PhantasmalKiller`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Phantasmal Killer

**[Phantasmal Killer](https://bg3.wiki/wiki/Phantasmal_Killer_(condition))**

Duration: 10 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Affected entity is haunted by its worst nightmares.

- It takes 4d10 [Psychic](../../core-rules/damage-types/psychic.md) damage per turn, cannot move, and has [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md).

## How to learn

Classes:

- Class level 7: [Wizard](../../classes/wizard.md) and [The Hexblade](../../classes/subclasses/the-hexblade.md)

Other ways to learn:

- [Wizards](../../classes/wizard.md) with a [Level 4 Spell Slot](../spells.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Phantasmal Killer](https://bg3.wiki/wiki/Scroll_of_Phantasmal_Killer) to their spellbooks.

## Notes

- This ability is not affected by effects providing [Advantage](../../core-rules/advantage.md) or [Disadvantage](../../core-rules/advantage.md) on [saving throws](../../core-rules/saving-throws.md) against being [Frightened](../../conditions/frightened.md), such as [Countercharm](../../features/actions/countercharm.md) or [Shield of the Undevout](https://bg3.wiki/wiki/Shield_of_the_Undevout).

## Bugs

- The game-internal effect that applies the damage from Phantasmal Killer lacks the [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)) flag, although the spell itself has it. This means, for example, that the recurring damage does not break the [Charmed](../../conditions/charmed.md) condition. One can cast Phantasmal Killer on a creature, then charm it, to keep it charmed while taking damage.
