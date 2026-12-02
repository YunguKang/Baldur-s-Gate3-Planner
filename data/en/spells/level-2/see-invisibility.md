---
id: see-invisibility
title_en: See Invisibility
section: spells/level-2
source_url: https://bg3.wiki/wiki/See_Invisibility
source_revision: 439615
source_lastmod: '2026-11-28T13:23:49Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 2 Spells
- Divination spells
- Spells that can be transcribed
- Dexterity saving throws
- Actions
- Bugs
uids:
- Shout_SeeInvisibility
properties:
  Cost: Action + Level 2 Spell Slot
  Details:
  - DEX Save (Spell save DC)
  - 'Range: Self'
  - 'AoE: 9 m (30 ft) Radius'
---

# See Invisibility

> This article is about the spell. For other uses, see [See Invisibility (disambiguation)](https://bg3.wiki/wiki/See_Invisibility_(disambiguation)).

**See Invisibility** is a [level 2 divination spell](../spells.md). It allows spellcasters to see [Invisible](../../conditions/invisible.md) objects and creatures within range while not [Incapacitated](../../conditions/incapacitated-condition.md). Creatures within range which fail a Dexterity Saving Throw lose their [invisibility](../../conditions/invisible.md).

## Description

Become able to see [Invisible](../../conditions/invisible.md) creatures, and possibly reveal them to others.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 2 Spell Slot](../spells.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: Self
  - AoE: 9 m (30 ft) Radius

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Shout_SeeInvisibility`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: See Invisibility

**[See Invisibility](../../conditions/see-invisibility-condition.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Can see [Invisible](../../conditions/invisible.md) creatures within 9 m (30 ft).
- Creatures must succeed a [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throw](../../core-rules/saving-throws.md) or lose their Invisibility.

## Condition: Revealed

**[Revealed](https://bg3.wiki/wiki/Revealed)**

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

Affected entity lost its [Invisibility](../../conditions/invisible.md) due to the effects of [See Invisibility](../../conditions/see-invisibility-condition.md).

## How to learn

Classes:

- Class level 3: [Bard](../../classes/bard.md), [Sorcerer](../../classes/sorcerer.md), and [Wizard](../../classes/wizard.md)
- Class level 8: [Arcane Trickster](../../classes/subclasses/arcane-trickster.md) and [Eldritch Knight](../../classes/subclasses/eldritch-knight.md)

Granted by items:

- [Assassin of Bhaal Cowl](../../equipment/headwear/assassin-of-bhaal-cowl.md) (Recharge: [Short rest](../../core-rules/resting.md))

Other ways to learn:

- [Wizards](../../classes/wizard.md) with a [Level 2 Spell Slot](../spells.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of See Invisibility](https://bg3.wiki/wiki/Scroll_of_See_Invisibility) to their spellbooks.

## Notes

- If cast by a [wizard](../../classes/wizard.md), this spell must remain [prepared](../spells.md); removing it from the caster's Prepared Spells list removes the buff. If applied by using a [scroll](https://bg3.wiki/wiki/Scroll_of_See_Invisibility) directly, instead of [transcribing](../../core-rules/transcribing-scrolls.md) it into the wizard's spellbook, then the caster need not keep the spell prepared to maintain the buff.

## Bugs

- This incorrectly costs a [Level 2 Spell Slot](../spells.md) when upcast to spell level 5 and 6.
