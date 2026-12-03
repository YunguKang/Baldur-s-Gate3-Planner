---
id: invigorating-flame
title_en: Invigorating Flame
section: spells/level-4
source_url: https://bg3.wiki/wiki/Invigorating_Flame
source_revision: 280007
source_lastmod: '2026-11-28T13:28:21Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Conjuration spells
- Actions
- Summoning actions
uids:
- Target_LOW_GreaseWizard_ConvertCorpse
properties:
  Cost: Action + Level 4 Spell Slot
  Details:
  - 'Range: 18 m (60 ft)'
  - 'AoE: 30 m (100 ft) Radius'
---

# Invigorating Flame

**Invigorating Flame** is a [level 4 conjuration spell](../spells.md). This spell allows [Aelis Siryasius](../../creatures/aelis-siryasius.md) to revive grease elementals as lava elementals and grease mephits as magma mephits. It cannot be learned by party members.

## Description

Ignite the corpses of nearby grease elementals with revitalising flame, resurrecting them as lava elementals to fight beside you.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 4 Spell Slot](../spells.md)
- **Details**
  - Range: 18 m (60 ft)
  - AoE: 30 m (100 ft) Radius

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_LOW_GreaseWizard_ConvertCorpse`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IgnoreVisionBlock](../technical/ignorevisionblock-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Creature: Magma Mephit

| [STR](../../core-rules/abilities/strength.md) **8** (-1) | [DEX](../../core-rules/abilities/dexterity.md) **12** (+1) | [CON](../../core-rules/abilities/constitution.md) **12** (+1) | [INT](../../core-rules/abilities/intelligence.md) **7** (-2) | [WIS](../../core-rules/abilities/wisdom.md) **10** | [CHA](../../core-rules/abilities/charisma.md) **10** |
|---|---|---|---|---|---|
| Hit Points | Hit Points | Hit Points | 12 | 12 | 12 |
| Armour Class | Armour Class | Armour Class | 11 | 11 | 11 |
| Size | Size | Size | Tiny | Tiny | Tiny |

Summoned from a grease mephit, either dead or alive.

## Creature: Lava Elemental

| [STR](../../core-rules/abilities/strength.md) **19** (+4) | [DEX](../../core-rules/abilities/dexterity.md) **8** (-1) | [CON](../../core-rules/abilities/constitution.md) **18** (+4) | [INT](../../core-rules/abilities/intelligence.md) **5** (-3) | [WIS](../../core-rules/abilities/wisdom.md) **10** | [CHA](../../core-rules/abilities/charisma.md) **5** (-3) |
|---|---|---|---|---|---|
| Hit Points | Hit Points | Hit Points | 95 | 95 | 95 |
| Armour Class | Armour Class | Armour Class | 12 | 12 | 12 |

Summoned from a mud elemental, either dead or alive.

## Condition: Invigorated Thrall

**[Invigorated Thrall](../../conditions/invigorated-thrall.md)**

- Creatures created by Invigorating Flame will gain additional hit points based on summoner's wizard level and additional damage based on summoner's profiency bonus.

## How to learn

Used by creatures: [Aelis Siryasius](../../creatures/aelis-siryasius.md)
