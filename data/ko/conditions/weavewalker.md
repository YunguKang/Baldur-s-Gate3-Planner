---
id: weavewalker
title_en: Weavewalker
title_ko: '위브를 걷는 자'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Weavewalker
source_revision: 445684
source_lastmod: '2026-11-28T13:55:31Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Conditions without sources
- Has status groups
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- FREEDOM_OF_MOVEMENT
---

# 위브를 걷는 자 (Weavewalker)

**위브를 걷는 자**

- 운명을 따르려면 모든 장애물을 치워야 한다 - [아라벨라의](../creatures/arabella.md) 호의가 영향을 받은 크리처에게 [이동의 자유](freedom-of-movement-condition.md)의 혜택을 부여한다.
- 영향을 받은 크리처의 [이동 속도](../core-rules/resources.md)는 [험지](difficult-terrain.md), 주문, 마법 효과로 줄어들지 않는다.
- 영향을 받은 크리처는 [마비](paralysed.md)되거나 [포박](restrained.md)되지 않는다.

## 기술 정보

[중첩 ID](../core-rules/conditions.md): `FREEDOM_OF_MOVEMENT`

[상태 그룹](../core-rules/status-groups.md): [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

[추가 속성](../core-rules/conditions.md): [ApplyToDead](technical/status-properties-applytodead.md)

## 비고

- 이 상태는 [동맹 규합](../quests/gather-your-allies-quest.md)에서 아라벨라를 아군으로 얻은 보상으로, 퀘스트 [엘더 브레인과 맞서기](../quests/confront-the-elder-brain.md)의 마지막 단계에서 [높은 전당 안뜰](https://bg3.wiki/wiki/High_Hall_Courtyard)에 도착하면 파티 전체에게 부여된다.

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `FREEDOM_OF_MOVEMENT`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [이동의 자유](freedom-of-movement-condition.md) | • 영향을 받은 크리처의 [이동 속도](../core-rules/resources.md)는 [험지](technical/difficult-terrain-status-group.md), 주문, 마법 효과로 줄어들지 않는다.<br>• 영향을 받은 크리처는 [마비](technical/paralyzed-status-group.md)되거나 [포박](technical/restrained-status-group.md)되지 않는다. |
| 위브를 걷는 자 | • 운명을 따르려면 모든 장애물을 치워야 한다 - [아라벨라의](../creatures/arabella.md) 호의가 영향을 받은 크리처에게 [이동의 자유](freedom-of-movement-condition.md)의 혜택을 부여한다.<br>• 영향을 받은 크리처의 [이동 속도](../core-rules/resources.md)는 [험지](difficult-terrain.md), 주문, 마법 효과로 줄어들지 않는다.<br>• 영향을 받은 크리처는 [마비](paralysed.md)되거나 [포박](restrained.md)되지 않는다. |
