---
id: shadowsoaked-blow
title_en: Shadowsoaked Blow
section: features/actions
source_url: https://bg3.wiki/wiki/Shadowsoaked_Blow
source_revision: 410620
source_lastmod: '2026-11-28T13:24:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Weapon actions
- Melee weapon attacks
- Actions
- Sources of Piercing damage
- Sources of Psychic damage
uids:
- Target_MAG_WeaponAction_ShadowBlade
properties:
  Cost: Action
  'Damage: 1~6 + modifiers': Normal weapon damage + Proficiency bonus Piercing + 1d6 Psychic
  Details:
  - Melee Weapon Attack Roll
  - 'Range: Normal weapon range'
  - 'Recharge: Short rest'
  - Must be proficient with weapon
---

# Shadowsoaked Blow

**Shadowsoaked Blow** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [Sword of Clutching Umbra](../../equipment/weapons/sword-of-clutching-umbra.md) and [Justiciar's Scimitar](../../equipment/weapons/justiciars-scimitar.md).

## Description

Strike an enemy, adding your [proficiency bonus](../../core-rules/proficiency.md) to the damage. Moreover, if the attack hits, it deals an additional 1d6 [Psychic](../../core-rules/damage-types/psychic.md)[DRS](../../core-rules/damage-mechanics.md) damage. This attack doesn't break concealment.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~6 + modifiers**: Normal weapon damage+ [Proficiency bonus](../../core-rules/proficiency.md) [Piercing](../../core-rules/damage-types/piercing.md)+ 1d6 [Psychic](../../core-rules/damage-types/psychic.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - Range: Normal weapon range
  - Recharge: [Short rest](../../core-rules/resting.md)
  - Must be [proficient](../../core-rules/proficiency.md) with weapon

## Technical details

UID

`Target_MAG_WeaponAction_ShadowBlade`

Spell flags

IsDefaultWeaponAction, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md), [Stealth](../../spells/technical/stealth-spell-flag.md)

## How to learn

Granted by items:

- [Sword of Clutching Umbra](../../equipment/weapons/sword-of-clutching-umbra.md)
- [Justiciar's Scimitar](../../equipment/weapons/justiciars-scimitar.md)

## Notes

- "Not breaking concealment" means that the attacker can remain [Hidden](hide.md) after performing the attack, though it still ends [Invisibility](../../conditions/invisible.md).
  - A solo character can use this attack while hidden without entering combat. This lets them get two attacks off before their opponent is aware of them, making it an excellent candidate for use in assassinating isolated NPCs.
- The psychic damage of Shadowsoaked blow works as DRS even in honor mode.
