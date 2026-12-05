---
id: onus-of-battle
title_en: Onus of Battle
title_ko: 전투의 책무
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Onus_of_Battle
source_revision: 447540
source_lastmod: '2026-11-28T13:54:37Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- Has status groups
- Has tick type
- Has stack priority
- Has status properties
- Conditions
uids:
- COMMANDERS_STRIKE_D8
- COMMANDERS_STRIKE_D10
- COMMANDERS_STRIKE
---

# 전투의 책무 (Onus of Battle)

**전투의 책무**

- 영향을 받은 개체는 즉시 [반응](../core-rules/resources.md)을 사용해 무기 공격을 할 수 있다.

## 기술 정보

UIDs

`COMMANDERS_STRIKE_D8`

d8 버전

`COMMANDERS_STRIKE_D10`

d10 버전

[중첩 ID](../core-rules/conditions.md): `COMMANDERS_STRIKE`

[상태 그룹](../core-rules/status-groups.md): [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[중첩 우선순위](../core-rules/conditions.md): 20

[추가 속성](../core-rules/conditions.md): [ApplyToDead](technical/status-properties-applytodead.md), [DisableCombatlog](technical/status-properties-disablecombatlog.md)

## 부여:

- **[지휘관의 일격 (공격)](../features/actions/commanders-strike-attack.md) (반응)**: 아군의 지시를 받았다. [반응](../core-rules/resources.md)을 사용해 [전투 우위 주사위](../features/other/superiority-die.md) 피해가 추가된 무기 공격을 한다.

## 비고

- 영향을 받은 개체의 턴에 그 개체의 무기 공격이 하얗게 빛나고, 비용이 [반응](../core-rules/resources.md) 점수 하나로 바뀐다.
  - 그중 하나를 사용하면 원래대로 돌아간다.

## 전투의 책무의 출처

- [지휘관의 일격](../features/actions/commanders-strike.md)
