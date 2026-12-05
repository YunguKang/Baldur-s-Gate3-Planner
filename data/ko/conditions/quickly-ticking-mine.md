---
id: quickly-ticking-mine
title_en: Quickly Ticking Mine
title_ko: 빠르게 째깍거리는 지뢰
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Quickly_Ticking_Mine
source_revision: 447653
source_lastmod: '2026-11-28T13:56:15Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No stack type (temp)
- Conditions without sources
- Has tick type
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- EXPLOSIVE_MINE_ORTHON_DETONATE
- EXPLOSIVE_MINE_ORTHON
---

# 빠르게 째깍거리는 지뢰 (Quickly Ticking Mine)

**빠르게 째깍거리는 지뢰**

- 이 수류탄은 자신의 턴이 끝날 때 폭발한다!

## 기술 정보

UID

`EXPLOSIVE_MINE_ORTHON_DETONATE`

[중첩 ID](../core-rules/conditions.md): `EXPLOSIVE_MINE_ORTHON`

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[중첩 우선순위](../core-rules/conditions.md): 2

[추가 속성](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md), [IgnoreResting](technical/status-properties-ignoreresting.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `EXPLOSIVE_MINE_ORTHON`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 빠르게 째깍거리는 지뢰 | • 이 수류탄은 자신의 턴이 끝날 때 폭발한다! |
| [째깍거리는 지뢰](ticking-mine.md) | • 근처 함정에서 희미하게 째깍거리는 소리가 들린다... |
