---
id: veil-of-the-weird
title_en: Veil of the Weird
section: spells/level-0
source_url: https://bg3.wiki/wiki/Veil_of_the_Weird
source_revision: 448751
source_lastmod: '2026-11-28T13:27:20Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Cantrips
- Illusion spells
- Actions
uids:
- Target_END_AllyAbility_HagInvisibility
properties:
  Cost: Action
  Details:
  - 'Range: 24 m (80 ft)'
  - 'Targets: 5 allies'
---

# Veil of the Weird

**Veil of the Weird** is a [cantrip (Illusion)](../spells.md). It is an unique spell only available during the [Confront the Elder Brain](../../quests/confront-the-elder-brain.md) quest which allows the caster to apply [Greater Invisibility](../../conditions/greater-invisibility-condition.md) on up to five creatures.

## Description

Channel Auntie Ethel's hag magic to render 5 creatures within range Invisible.

Available only in combat.<br>The caster can only use this feature once in their adventure.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Range: 24 m (80 ft)
  - Targets: 5 allies

## Technical details

UID

`Target_END_AllyAbility_HagInvisibility`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Greater Invisibility

**[Greater Invisibility](../../conditions/greater-invisibility-condition.md)**

Duration: 2 turns

- Entity has [Advantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md). Attack Rolls against it have [Disadvantage](../../core-rules/advantage.md)
- When interacting with items, casting spells, or attacking, the entity needs to succeed on a [Stealth](../../core-rules/skills/stealth.md) [Check](../../core-rules/abilities.md) to maintain Invisibility. The Check becomes harder with each successful attempt.

## How to learn

This spell is a variation of:<br>[Gather Your Allies (class action)](../../features/actions/gather-your-allies-class-action.md)

Other ways to learn:<br>By siding with [Auntie Ethel](../../creatures/auntie-ethel.md) during [Gather Your Allies](../../quests/gather-your-allies-quest.md).

## Notes

- Unlike other [Gather Your Allies](../../features/actions/gather-your-allies-class-action.md) abilities, this is actually classified as a spell. This has a number of implications:
  - Numerous enemies in the finale have [Counterspell](../level-3/counterspell.md) including [The Emperor](../../creatures/the-emperor.md) and [Spellplague](../../creatures/spellplague.md) and will counterspell this action if possible. If this happens, the action is not used and can be attempted again.
  - Metamagic can be used with this action, most notably [Metamagic: Extended Spell](../../features/passive/metamagic-extended-spell.md) which doubles the duration to 4 turns.
  - It can be cast as a bonus action with [Illusion Quickening](../../features/passive/illusion-quickening.md).
