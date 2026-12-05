---
id: difficult-terrain-deep-water
title_en: 'Difficult Terrain: Deep Water'
title_ko: '험지: 깊은 물'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Difficult_Terrain:_Deep_Water
source_revision: 442627
source_lastmod: '2026-11-28T13:57:11Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- DIFFICULT_TERRAIN
---

# 험지: 깊은 물 (Difficult Terrain: Deep Water)

**험지: 깊은 물**

- [이동 속도](../core-rules/resources.md)가 절반이 된다.

## 기술 정보

[중첩 ID](../core-rules/conditions.md): `DIFFICULT_TERRAIN`

[상태 그룹](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md), [SG_DifficultTerrain](technical/difficult-terrain-status-group.md)

[추가 속성](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md), [DisableOverhead](technical/status-properties-disableoverhead.md)

## 험지: 깊은 물의 출처

- [깊은 물](../core-rules/surfaces/deep-water.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `DIFFICULT_TERRAIN`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [험지](difficult-terrain.md) | • [이동 속도](../core-rules/resources.md)가 절반이 된다 |
| 험지: 깊은 물 | • [이동 속도](../core-rules/resources.md)가 절반이 된다. |
| [험지: 용암](difficult-terrain-lava.md) | • [이동 속도](../core-rules/resources.md)가 절반이 된다. |
| [험지: 진흙](difficult-terrain-mud.md) | • [이동 속도](../core-rules/resources.md)가 절반이 된다. |
| [험지: 덩굴](difficult-terrain-vines.md) | • [이동 속도](../core-rules/resources.md)가 절반이 된다. |
| [험지: 거미줄](difficult-terrain-web.md) | • [이동 속도](../core-rules/resources.md)가 절반이 된다. |
| [식물 성장](plant-growth-condition.md) | • 땅이 식물과 잡초로 덮여 있다. [이동 속도](../core-rules/resources.md)가 사분의 일이 된다. |
