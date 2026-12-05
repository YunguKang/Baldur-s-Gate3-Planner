---
id: impaled
title_en: Impaled
title_ko: 꿰뚫림
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Impaled
source_revision: 443778
source_lastmod: '2026-11-28T13:56:15Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- HAV_GHOULSPIKED
- KNOCKED_OUT_SURRENDER
---

# 꿰뚫림 (Impaled)

**꿰뚫림**

- 구울의 가시에 박혀 이 크리처는 이동할 수 없다.

## 기술 정보

UID

`HAV_GHOULSPIKED`

[중첩 ID](../core-rules/conditions.md): `KNOCKED_OUT_SURRENDER`

[중첩 우선순위](../core-rules/conditions.md): 3

[추가 속성](../core-rules/conditions.md): [AllowLeaveCombat](technical/status-properties-allowleavecombat.md)

## 꿰뚫림의 출처

- [최후의 빛 여관](../locations/last-light-inn.md)이 [날개 달린 공포](../creatures/winged-horror.md)에게 습격당할 때, 여러 NPC가 D20 [건강](../core-rules/abilities/constitution.md) 판정에 실패하면 이 상태를 받는다.

## 비고

- 이 상태는 해당 전투가 끝날 때까지 지속된다.

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `KNOCKED_OUT_SURRENDER`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 꿰뚫림 | • 구울의 가시에 박혀 이 크리처는 이동할 수 없다. |
| [기력 소진](sapped-condition.md) | 대상이 사이오닉으로 기력을 빼앗겼다. |
