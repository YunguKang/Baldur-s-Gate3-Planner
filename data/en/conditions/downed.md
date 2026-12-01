---
id: downed
title_en: Downed
section: conditions
source_url: https://bg3.wiki/wiki/Downed
source_revision: 442709
source_lastmod: '2026-11-28T13:54:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Legacy condition section
- Has status groups
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- DOWNED
---

# Downed

**Downed**

- If you reach 0 hit points, you fall Unconscious and must make [Death Saving Throws](https://bg3.wiki/wiki/Death_Saving_Throw). On 3 successes, you stop bleeding out and become Stable. On 3 failures, you [Die](https://bg3.wiki/wiki/Dead).
- Any damage you receive while unconscious counts as one failure.
- If you regain any [Hit Points](https://bg3.wiki/wiki/Hit_Points), the condition is removed. If an ally [helps](../features/actions/help.md) you, you regain 1 hit point.

[Unconscious](https://bg3.wiki/wiki/Unconscious_(status_group)), [Incapacitated](https://bg3.wiki/wiki/Incapacitated_(status_group))

## Technical details

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `DOWNED`

[Status groups](https://bg3.wiki/wiki/Status_groups): [SG_Unconscious](https://bg3.wiki/wiki/SG_Unconscious), [SG_Incapacitated](https://bg3.wiki/wiki/SG_Incapacitated)

[More properties](https://bg3.wiki/wiki/Status_properties): [DisableOverhead](https://bg3.wiki/wiki/Status_properties/DisableOverhead)

## Sources of Downed

- If a companion or playable character reaches zero [hit points](../core-rules/hit-points.md) they will be Downed.

## Conditions with the same stack ID

Conditions with the

stack ID

DOWNED

, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Coerced](https://bg3.wiki/wiki/Coerced) | • Forced to fight for Nere and takes 1d6 [Psychic](https://bg3.wiki/wiki/Psychic) each turn.<br>• Ends upon taking any non-Psychic damage. |
| Downed | • If you reach 0 hit points, you fall Unconscious and must make [Death Saving Throws](https://bg3.wiki/wiki/Death_Saving_Throw). On 3 successes, you stop bleeding out and become Stable. On 3 failures, you [Die](https://bg3.wiki/wiki/Dead).<br>• Any damage you receive while unconscious counts as one failure.<br>• If you regain any [Hit Points](https://bg3.wiki/wiki/Hit_Points), the condition is removed. If an ally [helps](../features/actions/help.md) you, you regain 1 hit point. |

## Removal

Removing **Downed** via one of the following methods will cause the character to stand back up, and be able to act during their regular turn in the initiative order, though they may not have access to their full range of [Resources](../core-rules/resources.md) for the remainder of the round. [*verify*]

- Being [Helped](../features/actions/help.md) by an ally.
- Any form of [Healing](../core-rules/healing.md).

## Prevention

Instead of being Downed, one can "cheat death" via the effects in the chart below.

- When the character would normally hit 0 hit points, the "prevention" effect will end, and grant the character healing instead.
- While multiple effects can be active at once, the order of priority and stacking (or lack thereof) is not fully understood.
- When a character is "revived" this way, they fully restore their [Resources](../core-rules/resources.md) ([Action](../core-rules/resources.md)(s), [Bonus Action](../core-rules/resources.md)(s), [Reaction](../core-rules/resources.md)(s), and [Movement Speed](../core-rules/resources.md)).
- This even applies if the character would be downed during their turn (such as from being in range of an explosion that they caused).

| Condition | Source | Replacement Effect | Condition Duration | Limitation |
|---|---|---|---|---|
| [After Death Do Us Part](https://bg3.wiki/wiki/After_Death_Do_Us_Part_(passive_feature)) | [After Death Do Us Part](https://bg3.wiki/wiki/After_Death_Do_Us_Part) Passive | 12 max [Hit Points](../core-rules/hit-points.md) | Duration: Permanent | Applies [Shadow Possession](https://bg3.wiki/wiki/Shadow_Possession)<br> Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest) |
| [Death Ward](https://bg3.wiki/wiki/Death_Ward_(condition)) | [Death Ward](https://bg3.wiki/wiki/Death_Ward) Spell | 1 [Hit Point](../core-rules/hit-points.md) | Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest) |  |
| [Death Ward](https://bg3.wiki/wiki/Death_Ward_(condition)) | [Aegis Palms](https://bg3.wiki/wiki/Aegis_Palms) Passive | 1 [Hit Point](../core-rules/hit-points.md) | Duration: 2 turns | Applies to targets [Healed](../core-rules/healing.md) |
| [Lathander's Blessing](https://bg3.wiki/wiki/Lathander's_Blessing) | [The Blood of Lathander](https://bg3.wiki/wiki/The_Blood_of_Lathander) Passive | 2d6 [Hit Points](../core-rules/hit-points.md) <br> +1d6 [Hit Points](../core-rules/hit-points.md) to allies within 9 m (30 ft) | Duration: Permanent | Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest) |
| [Relentless Endurance](https://bg3.wiki/wiki/Relentless_Endurance) | Level 1 [Half-Orc](../races/half-orc.md) Passive | 1 [Hit Point](../core-rules/hit-points.md) | Duration: Permanent | Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest) |
| [Relentless Rage](https://bg3.wiki/wiki/Relentless_Rage) | Level 11 [Barbarian](../classes/barbarian.md) Passive | 1 [Hit Point](../core-rules/hit-points.md) | Duration: Permanent | If [Enraged](https://bg3.wiki/wiki/Rage_(condition)) <br> Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest) |
| [Strength of the Grave](https://bg3.wiki/wiki/Strength_of_the_Grave) | Level 1 [Shadow Magic](https://bg3.wiki/wiki/Shadow_Magic) [Sorcerer](../classes/sorcerer.md) Passive | 1 [Hit Point](../core-rules/hit-points.md) | Duration: Permanent | Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest) |
| [Survival Instinct](https://bg3.wiki/wiki/Survival_Instinct_(condition)) | [Survival Instinct](https://bg3.wiki/wiki/Survival_Instinct) Action | 3d4 [Hit Points](../core-rules/hit-points.md) | Duration: 3 turns | Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest) |
