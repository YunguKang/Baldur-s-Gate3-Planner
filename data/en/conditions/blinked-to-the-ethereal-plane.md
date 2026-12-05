---
id: blinked-to-the-ethereal-plane
title_en: Blinked to the Ethereal Plane
section: conditions
source_url: https://bg3.wiki/wiki/Blinked_to_the_Ethereal_Plane
source_revision: 444875
source_lastmod: '2026-11-28T13:54:59Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Has status groups
- Has tick type
- No stack type
- No stack priority
- No status properties
- Conditions with shared stack IDs
- Conditions
uids:
- GASEOUSFORM_BLINK
- GASEOUS_FORM
---

# Blinked to the Ethereal Plane

**Blinked to the Ethereal Plane**

- Affected entity is in the [Ethereal Plane](https://forgottenrealms.fandom.com/wiki/Ethereal_Plane), where it can't be harmed, seen, or affected.
- While in the Ethereal Plane, the entity can't move or interact with anything in the world. It can choose to teleport up to 6 m (20 ft).
- At the end of each turn, there is a chance it reappears in the Material Plane. When combat ends, so does this effect.

[Polymorphed](technical/polymorphed-status-group.md)

## Technical details

UID

`GASEOUSFORM_BLINK`

[Stack ID](../core-rules/conditions.md): `GASEOUS_FORM`

[Status groups](../core-rules/status-groups.md): [SG_Polymorph](https://bg3.wiki/wiki/SG_Polymorph), [SG_DropForNonMutingDialog](technical/sg-dropfornonmutingdialog.md), [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

[Loses duration](../core-rules/conditions.md): end of turn

## Grants:

- **[Blink: Teleport](../features/actions/blink-teleport.md)**: Teleport for an instant through the Ethereal Plane and reappear in the physical world up to 6 m / 20 ft from your original position.

- **[Leave Ethereal Plane](../features/actions/leave-ethereal-plane.md)**: Return to the Material Plane.

## Notes

- This condition makes a character immune to [Bleeding](bleeding.md).
- Technically, this condition transforms a character into a gas 'creature' which has the Blink: Teleport and Leave Ethereal Plane actions.

## Sources of Blinked to the Ethereal Plane

- [Blink](blink-condition.md)
- [Blink](../spells/level-3/blink.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `GASEOUS_FORM`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| Blinked to the Ethereal Plane | • Affected entity is in the [Ethereal Plane](https://forgottenrealms.fandom.com/wiki/Ethereal_Plane), where it can't be harmed, seen, or affected.<br>• While in the Ethereal Plane, the entity can't move or interact with anything in the world. It can choose to teleport up to 6 m (20 ft).<br>• At the end of each turn, there is a chance it reappears in the Material Plane. When combat ends, so does this effect. |
| [Gaseous Form](gaseous-form-condition.md) | • Transformed into a cloud of mist.<br>• [Resistant](../core-rules/damage.md) to all non-magical damage.<br>• Has [Advantage](../core-rules/advantage.md) on [Constitution](../core-rules/abilities/constitution.md), [Dexterity](../core-rules/abilities/dexterity.md), and [Strength](../core-rules/abilities/strength.md) [Saving Throws](../core-rules/saving-throws.md).<br>• Becomes [Tiny](https://bg3.wiki/wiki/Creature_Size) in size.<br>• Cannot attack, cast spells, or speak.<br>• The target's Strength and Dexterity scores are set to 10 while in this form.<br>• Immune to [Bleeding](bleeding.md). |
