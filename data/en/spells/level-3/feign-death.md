---
id: feign-death
title_en: Feign Death
section: spells/level-3
source_url: https://bg3.wiki/wiki/Feign_Death
source_revision: 385685
source_lastmod: '2026-11-28T13:23:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Necromancy spells
- Spells that can be transcribed
- Actions
uids:
- Target_FeignDeath
properties:
  Cost: Action + Level 3 Spell Slot
  Details: 'Range: 1.5 m (5 ft)'
---

# Feign Death

**Feign Death** is a [level 3 necromancy spell](../spells.md). It allows spellcasters to put their allies into a magical, protective coma, feigning death.

## Description

Put an ally in a protective coma. They become [Resistant](../../core-rules/resistances.md) to all damage except [Psychic](../../core-rules/damage-types/psychic.md). [Disease](../../conditions/technical/diseased-status-group.md) and [poison](../../conditions/technical/poisoned-status-group.md) no longer have any effect.

Removed when [Helped](../../features/actions/help.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 3 Spell Slot](../spells.md)
- **Details**: Range: 1.5 m (5 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_FeignDeath`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Feigning Death

**[Feigning Death](https://bg3.wiki/wiki/Feigning_Death)**

Duration: 10 turns

- Has sunk into a magical coma deep enough to imitate death
- [Resistant](../../core-rules/damage.md) to all damage except [Psychic](../../core-rules/damage-types/psychic.md) damage, and Disease and Poison no longer have any effect
- Removed when [Helped](../../features/actions/help.md)

## How to learn

Classes:

- Class level 5: [Bard](../../classes/bard.md), [Cleric](../../classes/cleric.md), [Druid](../../classes/druid.md), and [Wizard](../../classes/wizard.md)

Granted by items:

- [Boots of Apparent Death](../../equipment/footwear/boots-of-apparent-death.md) (Recharge: [Short rest](../../core-rules/resting.md))

Other ways to learn:

- [Wizards](../../classes/wizard.md) with a [Level 3 Spell Slot](../spells.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Feign Death](https://bg3.wiki/wiki/Scroll_of_Feign_Death) to their spellbooks.

## Notes

- If the party committs a crime and guards are called on the party, it is possible to cast Feign Death on the party member who committed the crime to avoid being interrogated. The guards typically leave before the spell runs out, and the party can then keep all the stolen goods.
- Depending on the severity of the crime, the other party members might be interrogated as well and need to roll a Charisma Check. In light of this, use of **Feign Death** is advised for petty crimes like [pickpocketing](../../core-rules/skills/sleight-of-hand.md) or for more serious crimes if the other party members are nowhere near.
- Despite the flavoring of the spell, in combat enemies may not treat someone with this buff as if they were dead and will typically continue to attack them. So it cannot be used to reset or escape fights.
- Prior to Patch 7, Applying Feign Death on an allied NPC (denoted by a green outline when moused-over) was not considered a hostile action and did not offend the target or nearby NPCs. Moreover, [Stealing](../../core-rules/stealing.md) from an NPC under the effect of [Feigning Death](https://bg3.wiki/wiki/Feigning_Death) did not trigger hostility, provided no other NPCs witnessed the crime and the target NPC did not notice anything had been stolen upon waking. Failing a pickpocket attempt, however, terminated the current pickpocketing session, which could not be resumed until the next [turn](../../core-rules/turn-based-mode.md), yet not wake the NPC. This was particularly effective when used on [Traders](../../core-rules/traders.md). However, with the application of Patch 7, only allies can be targeted by Feign Death.
  - Feign Death when cast from a scroll does not appear to have been patched with this limitation.
