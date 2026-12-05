---
id: dash-condition
title_en: Dash (condition)
title_ko: 질주 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Dash_(condition)
source_revision: 435037
source_lastmod: '2026-11-28T13:54:08Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No stack type (temp)
- No stack priority (temp)
- Has tick type
- Has status properties
- Conditions
uids:
- DASH
- DASH
---

# 질주 (상태) (Dash (condition))

**질주**

- [이동 속도](../core-rules/resources.md)가 두 배가 된다.

## 기술 정보

UID

`DASH`

[중첩 ID](../core-rules/conditions.md): `DASH`

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[추가 속성](../core-rules/conditions.md): [NonExtendable](technical/status-properties-nonextendable.md)

## 비고

- 이 상태는 중첩되지 않는다. 다만:
  - 한 턴에 질주를 두 번 하면 이 상태가 `DASH_STACKED`로 대체되어 크리처의 기본 이동 속도가 세 배가 된다.
  - 한 턴에 질주를 세 번 하면 이 상태가 `DASH_STACKED_2`로 대체되어 크리처의 기본 이동 속도가 네 배가 된다.
  - 그 이상 질주해도 추가 이득은 없다

## 질주의 출처

- [교활한 행동: 질주](../features/actions/cunning-action-dash.md)
- [질주](../features/actions/dash.md)
- [질주 (추가 행동)](../features/actions/dash-bonus-action.md)
- [바람의 걸음: 질주](../features/actions/step-of-the-wind-dash.md)
