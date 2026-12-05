---
id: exposing-bite-condition
title_en: Exposing Bite (condition)
title_ko: 약점 노출 물기 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Exposing_Bite_(condition)
source_revision: 446678
source_lastmod: '2026-11-28T13:54:15Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No stack type (temp)
- No stack priority (temp)
- Has tick type
- Has status properties
- Bugs
- Conditions
uids:
- EXPOSING_BITE
- EXPOSING_BITE
---

# 약점 노출 물기 (상태) (Exposing Bite (condition))

**약점 노출 물기**

- 크리처의 주의가 분산되었다. 2 m (7 ft) 이내에서 이 크리처에게 가하는 다음 공격은 반드시 치명타가 된다.

## 기술 정보

UID

`EXPOSING_BITE`

[중첩 ID](../core-rules/conditions.md): `EXPOSING_BITE`

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[추가 속성](../core-rules/conditions.md): [TickingWithSource](technical/status-properties-tickingwithsource.md)

## 버그

- 이 상태는 3 m (10 ft) 이내에서 영향받은 크리처에게 명중 굴림을 하면 제거되지만, 치명타는 2 m (7 ft) 이내에서 공격했을 때만 적용된다. 따라서 [추가 긴 간격](../equipment/weapon-properties/extra-reach.md) 무기로 최대 거리에서 영향받은 크리처를 공격하면 효과가 낭비된다.

## 약점 노출 물기의 출처

- [약점 노출 물기](../features/actions/exposing-bite.md)
