---
id: ticking-mine
title_en: Ticking Mine
title_ko: 째깍거리는 지뢰
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Ticking_Mine
source_revision: 445560
source_lastmod: '2026-11-28T13:57:15Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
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
- EXPLOSIVE_MINE_ORTHON
---

# 째깍거리는 지뢰 (Ticking Mine)

**째깍거리는 지뢰**

- 근처 함정에서 희미하게 째깍거리는 소리가 들린다...

## 기술 정보

[중첩 ID](../core-rules/conditions.md): `EXPLOSIVE_MINE_ORTHON`

[지속 시간 감소](../core-rules/conditions.md): 라운드 시작 시

[중첩 우선순위](../core-rules/conditions.md): 1

[추가 속성](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md), [DisableOverhead](technical/status-properties-disableoverhead.md)

## 비고

- [오르손 수류탄](../items/consumables/orthonic-handbomb.md)을 던지면 수류탄에 적용된다. 그 라운드가 끝나면 이 상태는 [빠르게 째깍거리는 지뢰](quickly-ticking-mine.md)로 바뀐다.

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `EXPLOSIVE_MINE_ORTHON`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [빠르게 째깍거리는 지뢰](quickly-ticking-mine.md) | • 이 수류탄은 자신의 턴 종료 시 폭발한다! |
| 째깍거리는 지뢰 | • 근처 함정에서 희미하게 째깍거리는 소리가 들린다... |
