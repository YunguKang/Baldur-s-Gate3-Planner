---
id: plant-growth-condition
title_en: Plant Growth (condition)
title_ko: 식물 성장 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Plant_Growth_(condition)
source_revision: 447580
source_lastmod: '2026-11-28T13:54:22Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- DIFFICULT_TERRAIN_OVERGROWTH
- DIFFICULT_TERRAIN
---

# 식물 성장 (상태) (Plant Growth (condition))

**식물 성장**

- 땅이 식물과 잡초로 뒤덮여 있다. [이동 속도](../core-rules/resources.md)가 사분의 일로 줄어든다.

## 기술 정보

UID

`DIFFICULT_TERRAIN_OVERGROWTH`

[중첩 ID](../core-rules/conditions.md): `DIFFICULT_TERRAIN`

[상태 그룹](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md), [SG_DifficultTerrain](technical/difficult-terrain-status-group.md)

[추가 속성](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md), [DisableOverhead](technical/status-properties-disableoverhead.md)

## 식물 성장의 출처

- [식물 성장](../core-rules/surfaces/plant-growth-surface.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `DIFFICULT_TERRAIN`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [험지](difficult-terrain.md) | • [이동 속도](../core-rules/resources.md) 절반 |
| [험지: 깊은 물](difficult-terrain-deep-water.md) | • [이동 속도](../core-rules/resources.md) 절반. |
| [험지: 용암](difficult-terrain-lava.md) | • [이동 속도](../core-rules/resources.md) 절반. |
| [험지: 진흙](difficult-terrain-mud.md) | • [이동 속도](../core-rules/resources.md) 절반. |
| [험지: 덩굴](difficult-terrain-vines.md) | • [이동 속도](../core-rules/resources.md) 절반. |
| [험지: 거미줄](difficult-terrain-web.md) | • [이동 속도](../core-rules/resources.md) 절반. |
| 식물 성장 | • 땅이 식물과 잡초로 뒤덮여 있다. [이동 속도](../core-rules/resources.md)가 사분의 일로 줄어든다. |
