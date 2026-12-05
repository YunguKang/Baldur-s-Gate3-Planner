---
id: burning-acid
title_en: Burning Acid
title_ko: 타오르는 산
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Burning_Acid
source_revision: 442330
source_lastmod: '2026-11-28T13:56:38Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Conditions without sources
- Has status groups
- Conditions with shared stack IDs
- Conditions
uids:
- CRE_HATCHERY_ACIDPOOL
- CAUSTIC_BRINE
---

# 타오르는 산 (Burning Acid)

**타오르는 산**

- 부화장의 물은 침입하려는 모든 자를 태워 녹인다.

## 기술 정보

UID

`CRE_HATCHERY_ACIDPOOL`

[중첩 ID](../core-rules/conditions.md): `CAUSTIC_BRINE`

[상태 그룹](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md)

## 중첩 ID가 같은 상태

[중첩 ID](../core-rules/conditions.md)가 `CAUSTIC_BRINE`인 상태로, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 타오르는 산 | • 부화장의 물은 침입하려는 모든 자를 태워 녹인다. |
| [부식성 소금물](caustic-brine-condition.md) | • 턴마다 1d4 [산성](../core-rules/damage-types/acid.md) 피해를 받는다. |
