---
id: restore-vitality
title_en: Restore Vitality
section: spells/level-3
source_url: https://bg3.wiki/wiki/Restore_Vitality
source_revision: 449076
source_lastmod: '2026-11-28T13:25:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Evocation spells
- Bonus actions
- Sources of healing
uids:
- Target_AuraOfVitality_Activate
properties:
  Cost: Bonus Action
  'Healing: 2~12': 2d6 Healing
  Details: 'Range: 9 m (30 ft)'
---

# Restore Vitality

**Restore Vitality** is a [level 3 evocation spell](https://bg3.wiki/wiki/Spells). It is a situational spell granted upon casting [Warden of Vitality](https://bg3.wiki/wiki/Warden_of_Vitality) that heals the caster or an ally with just the use of a [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action).

## Description

Use a bonus action to heal yourself or a nearby ally.

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action)
- **Healing: 2~12**: 2d6 [Healing](https://bg3.wiki/wiki/Healing)
- **Details**: Range: 9 m (30 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_AuraOfVitality_Activate`

Spell flags

[Temporary](https://bg3.wiki/wiki/Temporary_(spell_flag))

## How to learn

Granted by spells:

- [Warden of Vitality](https://bg3.wiki/wiki/Warden_of_Vitality)

## Notes

- This action is not technically a spell as it lacks the [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)) flag. As such, it will not interact with spell-specific effects such as [Counterspell](https://bg3.wiki/wiki/Counterspell), [Metamagic](https://bg3.wiki/wiki/Metamagic), [Wild Magic](https://bg3.wiki/wiki/Wild_Magic_(passive_feature)), etc. However, [Disciple of Life](https://bg3.wiki/wiki/Disciple_of_Life) (which normally only works with spells) is coded to specifically work with this action as well.
