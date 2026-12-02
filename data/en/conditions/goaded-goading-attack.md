---
id: goaded-goading-attack
title_en: Goaded (Goading Attack)
section: conditions
source_url: https://bg3.wiki/wiki/Goaded_(Goading_Attack)
source_revision: 446790
source_lastmod: '2026-11-28T13:57:18Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has tick type
- Has status properties
- Bugs
- Conditions
uids:
- GOADING_ATTACK
---

# Goaded (Goading Attack)

**Goaded**

- [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on Attack Rolls against targets other than the spellcaster.

## Technical details

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `GOADING_ATTACK`

[Status groups](https://bg3.wiki/wiki/Status_groups): [SG_Taunted](https://bg3.wiki/wiki/SG_Taunted)

[Loses duration](https://bg3.wiki/wiki/Conditions#Duration): end of turn

[More properties](https://bg3.wiki/wiki/Status_properties): [LoseControl](https://bg3.wiki/wiki/Status_properties/LoseControl), [LoseControlFriendly](https://bg3.wiki/wiki/Status_properties/LoseControlFriendly), [OverheadOnTurn](https://bg3.wiki/wiki/Status_properties/OverheadOnTurn)

## Notes

- An affected party member is fully controlled by the game's AI, which may behave in unexpected ways.
- Goaded does not clear if the creature that inflicts it is killed. A goaded party member remains under the AI's control until it naturally expires.

## Bugs

- Despite being stated that the goaded enemy will attack the caster, the enemy's AI does not change at all and may not prioritize attacking the goading creature if they leave the attacking range.
- The tooltip for this condition states it has a Wisdom save, but no such on-turn saving throw exists.
- A character under the effects of this condition has Disadvantage on *all* attack rolls, even against the source of the condition.

## Sources of Goaded

- [Goading Attack (Melee)](https://bg3.wiki/wiki/Goading_Attack_(Melee))
- [Goading Attack (Ranged)](https://bg3.wiki/wiki/Goading_Attack_(Ranged))
