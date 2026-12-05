---
id: bound-weapon
title_en: Bound Weapon
title_ko: 결속된 무기
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Bound_Weapon
source_revision: 446313
source_lastmod: '2026-11-28T13:54:27Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Has status groups
- Bugs
- Conditions
uids:
- WEAPON_BOND
- MAG_WEAPON_BOND
- MAG_THE_THORNS_WEAPON_BOND
- WEAPON_BOND
---

# 결속된 무기 (Bound Weapon)

**결속된 무기**

- 의식을 통해 사용자에게 결속되어 있다.
- 이 무기는 사용자의 손에서 떨어뜨릴 수 없으며, [던지면](../features/actions/throw.md) 자동으로 사용자에게 돌아온다.

## 기술 정보

UIDs

`WEAPON_BOND`

`MAG_WEAPON_BOND`

`MAG_THE_THORNS_WEAPON_BOND`

[중첩 ID](../core-rules/conditions.md): `WEAPON_BOND`

[상태 그룹](../core-rules/status-groups.md): [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

## 버그

- 이 상태에는 [계약 무기 결속](../features/actions/bind-pact-weapon.md)과 [주술 무기 결속](../features/actions/bind-hexed-weapon.md)에는 있는 `Attributed(InventoryBound)` 코드가 없다. 결속된 무기를 [투척](../equipment/weapon-properties/thrown.md)할 수 있게 하려는 조치로 보이지만, 그 부작용으로 [비술 기사](../classes/subclasses/eldritch-knight.md)가 자신의 결속된 무기를 다른 캐릭터에게 넘겨 같은 효과로 쓰게 할 수도 있다. 따라서 다른 캐릭터도 비술 기사가 아니더라도 결속된 무기를 장착해 자신이 직접 결속한 것처럼 쓸 수 있다. 예를 들어 비술 기사 [용병](../core-rules/hirelings.md)이 무기에 [무기 결속](../features/actions/weapon-bond.md)을 시전하게 한 뒤 그 무기를 다른 캐릭터에게 주고, 용병을 활동 중인 파티에서 빼거나 해고할 수 있다. 이렇게 하면 어느 파티원이든 다음 [긴 휴식](../core-rules/resting.md)까지 결속된 무기를 쓸 수 있다.

## 결속된 무기의 출처

- [피의 갈증](../equipment/weapons/bloodthirst.md)
- [네더스톤이 박힌 피의 갈증](../equipment/weapons/netherstone-pommelled-bloodthirst.md)
- [귀환의 방패](../equipment/shields/shield-of-returning.md)
- [비통](../equipment/weapons/woe.md)
- [무기 결속](../features/actions/weapon-bond.md)
