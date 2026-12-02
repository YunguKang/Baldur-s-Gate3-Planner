---
id: protection-from-poison
title_en: Protection from Poison
section: spells/level-2
source_url: https://bg3.wiki/wiki/Protection_from_Poison
source_revision: 444820
source_lastmod: '2026-11-28T13:23:20Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 2 Spells
- Abjuration spells
- Actions
- Bugs
uids:
- Target_ProtectionFromPoison
properties:
  Cost: Action + Level 2 Spell Slot
  Details: 'Melee: 1.5 m (5 ft)'
---

# Protection from Poison

**Protection from Poison** is a [level 2 abjuration spell](../spells.md). It allows spellcasters to grant the creature they touch protection from Poison and poisonous effects.

## Description

Touch a creature to neutralise all poisons affecting it, and grant it protection against poisonous influences.

Grants [Advantage](../../core-rules/advantage.md) on [Saving Throws](../../core-rules/saving-throws.md) against being [Poisoned](../../conditions/poisoned.md), and [Resistance](../../core-rules/resistances.md) to [Poison](../../core-rules/damage-types/poison.md) damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 2 Spell Slot](../spells.md)
- **Details**: Melee: 1.5 m (5 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_ProtectionFromPoison`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Protection from Poison

**[Protection from Poison](https://bg3.wiki/wiki/Protection_from_Poison_(condition))**

Duration: Until [long rest](../../core-rules/resting.md)

- All previous Poisonous effects afflicting the target are neutralized
- Target gains [Advantage](../../core-rules/advantage.md) on [Saving Throws](../../core-rules/saving-throws.md) against being Poisoned
- Target gains [Resistance](../../core-rules/damage.md) to [Poison](../../core-rules/damage-types/poison.md) damage

## How to learn

Classes:

- Class level 3: [Cleric](../../classes/cleric.md) and [Druid](../../classes/druid.md)
- Class level 5: [Paladin](../../classes/paladin.md) and [Ranger](../../classes/ranger.md)

Other ways to learn:

- There are no scrolls available for [wizards](../../classes/wizard.md) to [transcribe](../../core-rules/transcribing-scrolls.md) to their spellbooks. [Scroll of Protection from Poison](https://bg3.wiki/wiki/Scroll_of_Protection_from_Poison) has been entirely removed from the game.

## Notes

- If cast by a [Cleric](../../classes/cleric.md), [Druid](../../classes/druid.md), or [Paladin](../../classes/paladin.md), this spell must remain [Prepared](../spells.md); removing Protection from Poison from the caster's Prepared Spells list removes the buff from all party members whom the caster applied it to.
- In addition to [Poisoned](../../conditions/poisoned.md), this spell also grants [Advantage](../../core-rules/advantage.md) on [Saving Throws](../../core-rules/saving-throws.md) against [Cloudkill](../level-5/cloudkill.md), [Nauseous](https://bg3.wiki/wiki/Nauseous), [Poisonous Slime Bomb](https://bg3.wiki/wiki/Poisonous_Slime_Bomb), and poison coatings.

## Bugs

- Due to an incorrect line of code, this passive does not grant [Advantage](../../core-rules/advantage.md) on [Saving Throws](../../core-rules/saving-throws.md) against [Simple](../../items/consumables/simple-toxin.md), [Serpent Fang](../../items/consumables/serpent-fang-toxin.md), [Wyvern](../../items/consumables/wyvern-toxin.md), and [Purple Worm](../../items/consumables/purple-worm-toxin.md) toxins.
