---
id: hexed-weapon
title_en: Hexed Weapon
section: conditions
source_url: https://bg3.wiki/wiki/Hexed_Weapon
source_revision: 443689
source_lastmod: '2026-11-28T13:57:05Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has status properties
- Conditions with shared stack IDs
- Conditions
- Patch 8 content
uids:
- HEXBLADE_BIND
- PACT_BLADE
---

# Hexed Weapon

**Hexed Weapon**

- The warlock bound to this weapon is always [Proficient](../core-rules/proficiency.md) with it.
- The weapon's damage is magical and uses the warlock's [Charisma](../core-rules/abilities/charisma.md) modifier.
- When the warlock attacks with this weapon, there is a chance that [Hexblade's Curse](hexblades-curse-condition.md) will be applied to the target.

## Technical details

UID

`HEXBLADE_BIND`

[Stack ID](../core-rules/conditions.md): `PACT_BLADE`

[Status groups](../core-rules/status-groups.md): [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

[More properties](../core-rules/conditions.md): [IgnoreResting](technical/status-properties-ignoreresting.md)

## Condition: Hexblade's Curse

**[Hexblade's Curse](hexblades-curse-condition.md)**

- Cursed by a Hexblade warlock. The warlock who cursed this entity adds their [proficiency bonus](../core-rules/proficiency.md) to damage rolls against them. The number they need to [roll](../core-rules/attacks.md) a [Critical Hit](../core-rules/critical-hit.md) while attacking this entity is also reduced by 1.

## Notes

- The roll to apply Hexblade's Curse is a d20 with no modifiers which must roll at least 17. This means it has a fixed 20% chance to apply and is unaffected by anything that adjusts dice rolls such as [Advantage](../core-rules/advantage.md).
- The duration for Hexblade's Curse cannot be refreshed by attacking with a Hexed Weapon. It can only be applied to targets that are not currently cursed.

## Sources of Hexed Weapon

- [Pactbound Flail](../equipment/weapons/pactbound-flail.md)
- [Pactbound Maul](../equipment/weapons/pactbound-maul.md)
- [Pactbound Sickle](../equipment/weapons/pactbound-sickle.md)
- [Bind Hexed Weapon](../features/actions/bind-hexed-weapon.md)
- [Pact of the Blade: Flail](../features/actions/pact-of-the-blade-flail.md)
- [Pact of the Blade: Maul](../features/actions/pact-of-the-blade-maul.md)
- [Pact of the Blade: Sickle](../features/actions/pact-of-the-blade-sickle.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `PACT_BLADE`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| Hexed Weapon | • The warlock bound to this weapon is always [Proficient](../core-rules/proficiency.md) with it.<br>• The weapon's damage is magical and uses the warlock's [Charisma](../core-rules/abilities/charisma.md) modifier.<br>• When the warlock attacks with this weapon, there is a chance that [Hexblade's Curse](hexblades-curse-condition.md) will be applied to the target. |
| [Pact Weapon](pact-weapon.md) | • The warlock bound to this weapon is always [Proficient](../core-rules/proficiency.md) with it. The weapon's damage is magical.<br>• The weapon uses the caster's [Charisma modifier](../core-rules/abilities.md) for [Attack Rolls](../core-rules/attacks.md) and damage rolls.<br>• Prevents the weapon from being dropped or otherwise disarmed. |
