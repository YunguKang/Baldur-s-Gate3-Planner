---
id: wild-magic-dark-tendrils
title_en: 'Wild Magic: Dark Tendrils'
section: features/actions
source_url: https://bg3.wiki/wiki/Wild_Magic:_Dark_Tendrils
source_revision: 439225
source_lastmod: '2026-11-28T13:25:26Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Bugs
uids:
- Shout_WildMagicBarbarian_ShadowyTendrils
properties:
  Details:
  - CON Save (DC 12)
  - 'Range: Self'
  - 'AoE: 9 m (30 ft) Radius'
---

# Wild Magic: Dark Tendrils

**Wild Magic: Dark Tendrils** is a [Wild Magic barbarian](https://bg3.wiki/wiki/Wild_Magic_(barbarian_subclass)) free action which is randomly used when triggered by a [Rage: Wild Magic](https://bg3.wiki/wiki/Rage:_Wild_Magic) roll. Every turn, it deals [Necrotic](https://bg3.wiki/wiki/Necrotic) damage to all nearby creatures and heals the barbarian.

## Description

Shadowy tendrils lash outwards from you. Each creature within 9 m (30 ft) of you must succeed a [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) or take 1d12 [Necrotic](https://bg3.wiki/wiki/Necrotic) damage. Additionally, you gain 1d12 [temporary hit points](https://bg3.wiki/wiki/Temporary_Hit_Points).

Can only have temporary hit points from one source.

## Properties

- **Details**
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 12)
  - Range: Self
  - AoE: 9 m (30 ft) Radius

## Technical details

UID

`Shout_WildMagicBarbarian_ShadowyTendrils`

## Condition: Wild Magic: Dark Tendrils

**[Wild Magic: Dark Tendrils](https://bg3.wiki/wiki/Wild_Magic:_Dark_Tendrils_(condition))**

Duration: 10 turns

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 12)

- Each creature within 9 m (30 ft) of you must succeed a [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) or take 1d12 [Necrotic](https://bg3.wiki/wiki/Necrotic) damage. Additionally, you gain 1d12 [temporary hit points](https://bg3.wiki/wiki/Temporary_Hit_Points).

## How to learn

Classes:

- Class level 3: [Wild Magic (barbarian subclass)](https://bg3.wiki/wiki/Wild_Magic_(barbarian_subclass))

## Bugs

- Despite the tooltip warning, the condition which grants the temporary hit points does not use the "TEMPORARY_HP" `StackId` and thus may be active on a character in addition to other sources of temporary hit points. In this case, the character will receive the temporary hit points from the highest source, while any lower sources will be used to replenish any lost temporary hit points from the highest source.
