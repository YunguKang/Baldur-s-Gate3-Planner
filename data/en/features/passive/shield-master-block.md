---
id: shield-master-block
title_en: 'Shield Master: Block'
section: features/passive
source_url: https://bg3.wiki/wiki/Shield_Master:_Block
source_revision: 444796
source_lastmod: '2026-11-28T13:22:52Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Bugs
- Passive features
uids:
- ShieldMaster_Block
- Interrupt_ShieldMaster
---

# Shield Master: Block

**Shield Master: Block** is a [passive feature](https://bg3.wiki/wiki/Passive_feature)/reaction granted by the [Shield Master](https://bg3.wiki/wiki/Shield_Master_(feat)) feat. It negates damage from many area of effect attacks on a successful [Saving Throw](https://bg3.wiki/wiki/Saving_Throw).

## Description

If a [spell](https://bg3.wiki/wiki/Spells) forces you to make a [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw),*[See Notes]* you can use a [reaction](https://bg3.wiki/wiki/Reaction) to shield yourself.

On a failed Saving Throw, you only take half damage.*[See: Bugs]* On a successful Saving Throw, you don't take any damage.

## Technical details

UID

`ShieldMaster_Block`

Property flags: Highlighted

## Reaction: Shield Master: Block

Shield Master: Block (Reaction)

Shield yourself from a spell attack: when you fail a Dexterity [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) on a spell, you only take half damage. When you succeed, you take no damage.

- Targets: Self
- Ask
- UID `Interrupt_ShieldMaster`

## How to learn

Granted by the feats: [Shield Master (feat)](https://bg3.wiki/wiki/Shield_Master_(feat))

## Notes

- Despite the description of this feature, it does not matter whether an action has a Dexterity saving throw or whether it is a spell. As a rule of thumb, explosions which involve a Dexterity saving throw can be blocked, such as [Fireball](https://bg3.wiki/wiki/Fireball), but not single-target actions, such as [Sacred Flame](https://bg3.wiki/wiki/Sacred_Flame), even though it imposes a Dexterity saving throw. However, this is not true of every such explosion, and there are actions without Dexterity saving throws which can also be blocked, such as [Frost Breath](https://bg3.wiki/wiki/Frost_Breath), which uses a Constitution saving throw. Refer to [this table](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)#List_of_actions_with_CanAreaDamageEvade) for a comprehensive list of actions which can be blocked with this feature.

## Bugs

- This passive provides no effect on a failed save.
