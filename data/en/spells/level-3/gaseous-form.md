---
id: gaseous-form
title_en: Gaseous Form
section: spells/level-3
source_url: https://bg3.wiki/wiki/Gaseous_Form
source_revision: 418809
source_lastmod: '2026-11-28T13:23:26Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Transmutation spells
- Spells that can be transcribed
- Actions
uids:
- Target_GaseousForm
properties:
  Cost: Action + Level 3 Spell Slot
  Details:
  - 'Melee: 1.5 m (5 ft)'
  - Concentration
---

# Gaseous Form

> For the equivalent [Way of the Four Elements](../../classes/subclasses/way-of-the-four-elements.md) Monk spell, see [Mist Stance](../../features/actions/mist-stance.md).

**Gaseous Form** is a [level 3 transmutation spell](../spells.md). It allows spellcasters to transform themselves or an ally into a cloud of mist to avoid attacks, reduce size, and gain Advantage on some Saving Throws.

## Description

Transform yourself or an ally into a tiny gas cloud. It can't fall, and fits through small openings. It is very hard to damage.

The cloud has [Advantage](../../core-rules/advantage.md) on [Constitution](../../core-rules/abilities/constitution.md), [Dexterity](../../core-rules/abilities/dexterity.md), and [Strength](../../core-rules/abilities/strength.md) [Saving Throws](../../core-rules/saving-throws.md).

While transformed, the target won't be able to attack, cast spells, or talk.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 3 Spell Slot](../spells.md)
- **Details**
  - Melee: 1.5 m (5 ft)
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_GaseousForm`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), UnavailableInDialogs

## Condition: Gaseous Form

**[Gaseous Form](../../conditions/gaseous-form-condition.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Transformed into a cloud of mist.
- [Resistant](../../core-rules/damage.md) to all non-magical damage.
- Has [Advantage](../../core-rules/advantage.md) on [Constitution](../../core-rules/abilities/constitution.md), [Dexterity](../../core-rules/abilities/dexterity.md), and [Strength](../../core-rules/abilities/strength.md) [Saving Throws](../../core-rules/saving-throws.md).
- Becomes [Tiny](https://bg3.wiki/wiki/Creature_Size) in size.
- Cannot attack, cast spells, or speak.
- The target's Strength and Dexterity scores are set to 10 while in this form.
- Immune to [Bleeding](../../conditions/bleeding.md).

### Creature: Gaseous Form (creature)

| [STR](../../core-rules/abilities/strength.md) **10** | [DEX](../../core-rules/abilities/dexterity.md) **10** | [CON](../../core-rules/abilities/constitution.md) **10** |
|---|---|---|
| Armour Class | Armour Class | 10 |
| Size | Size | Tiny |

- **[Dismiss Gaseous Form](https://bg3.wiki/wiki/Dismiss_Gaseous_Form)**: Dismiss your gaseous shape and turn back into your original form.

- **[Fly](../../features/actions/fly-class-action.md) (Movement Speed (Half cost))**: Fly to a target position

- **[Ethereal](https://bg3.wiki/wiki/Ethereal)**: Affected entity is incorporeal and can't be [Shoved](../../features/actions/shove.md), [Thrown](../../features/actions/throw.md), or used as an [Improvised Melee Weapon](../../features/actions/improvised-melee-weapon.md)

## How to learn

Classes:

- Class level 5: [Sorcerer](../../classes/sorcerer.md), [Warlock](../../classes/warlock.md), [Wizard](../../classes/wizard.md), [Circle of the Spores](../../classes/subclasses/circle-of-the-spores.md) (Circle Spell), and [Circle of the Land](../../classes/subclasses/circle-of-the-land.md) (Underdark)
- Class level 6: [College of Lore](../../classes/subclasses/college-of-lore.md) (via [Magical Secrets](../../features/other/magical-secrets.md))
- Class level 9: [Swarmkeeper](../../classes/subclasses/swarmkeeper.md)
- Class level 10: [Bard](../../classes/bard.md) (via [Magical Secrets](../../features/other/magical-secrets.md))

Other ways to learn:

- [Wizards](../../classes/wizard.md) with a [Level 3 Spell Slot](../spells.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Gaseous Form](https://bg3.wiki/wiki/Scroll_of_Gaseous_Form) to their spellbooks.

## Notes

- The description "fits through small openings" includes traveling to different regions by going through small openings (pipes, animal burrows, cat holes, etc.), but also includes moving through 'walls' with openings in them like prison bars and gates.
- While in [Gaseous Form](../../conditions/gaseous-form-condition.md), the user can [fly](../../disambiguation/fly.md).
