---
id: deathbringers-legacy-condition-sarevok
title_en: Deathbringer's Legacy (condition, Sarevok)
title_ko: 죽음을 부르는 자의 유산 (상태, 사레복)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Deathbringer's_Legacy_(condition,_Sarevok)
source_revision: 447159
source_lastmod: '2026-11-28T13:55:11Z'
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
- Conditions with shared stack IDs
- Conditions
uids:
- LOW_ORIN_DEATHBRINGER_COUNTER
---

# 죽음을 부르는 자의 유산 (상태, 사레복) (Deathbringer's Legacy (condition, Sarevok))

> 이 문서는 사레복 안체프가 사용하는 상태를 다룬다. 오린이 사용하는 버전에 대해서는 [죽음을 부르는 자의 유산 (상태, 오린)](deathbringers-legacy-condition-orin.md) 문서를 참조.

**죽음을 부르는 자의 유산**

- 사레복은 자신의 다음 턴이 끝날 때까지 [죽음을 부르는 자의 습격](../features/actions/deathbringer-assault-sarevok.md)을 사용할 수 있다.

## 기술 정보

[중첩 ID](../core-rules/conditions.md): `LOW_ORIN_DEATHBRINGER_COUNTER`

[상태 그룹](../core-rules/status-groups.md): [SG_Rage](technical/sg-rage.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[추가 속성](../core-rules/conditions.md): [ForceOverhead](technical/status-properties-forceoverhead.md)

## 부여:

- **[죽음을 부르는 자의 습격](../features/actions/deathbringer-assault-sarevok.md) (행동)**: 공포의 군주의 분노를 대상에게 쏟아붓는다. 바알 신도는 살인을 숭배하고, 죽음을 부르는 자는 살인 그 자체가 된다. (재충전: 턴마다.)

## 죽음을 부르는 자의 유산의 출처

- [죽음을 부르는 자의 유산](../features/actions/deathbringers-legacy.md)

## 중첩 ID가 같은 상태

[중첩 ID](../core-rules/conditions.md)가 `LOW_ORIN_DEATHBRINGER_COUNTER`인 상태로, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 죽음을 부르는 자의 유산 | • 사레복은 자신의 다음 턴이 끝날 때까지 [죽음을 부르는 자의 습격](../features/actions/deathbringer-assault-sarevok.md)을 사용할 수 있다. |
| [죽음을 부르는 자의 유산](deathbringers-legacy-condition-orin.md) | • 오린은 자신의 다음 턴이 끝날 때까지 [죽음을 부르는 자의 습격](../features/actions/deathbringer-assault-orin.md)을 사용할 수 있다. |
| [살인적인 타격](murderous-strikes-sarevok.md) | • 공격을 네 번 하고 나면 사레복은 [죽음을 부르는 자의 습격](../features/actions/deathbringer-assault-sarevok.md)을 사용할 수 있을 만큼 바알을 체현하게 된다. |
| [살인적인 타격](murderous-strikes-orin.md) | • 공격을 다섯 번 하고 나면 오린은 [죽음을 부르는 자의 습격](../features/actions/deathbringer-assault-orin.md)을 사용할 수 있을 만큼 바알을 체현하게 된다 |
