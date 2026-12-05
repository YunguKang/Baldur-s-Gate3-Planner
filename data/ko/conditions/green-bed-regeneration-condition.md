---
id: green-bed-regeneration-condition
title_en: Green Bed Regeneration (condition)
title_ko: 녹색 침대 재생 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Green_Bed_Regeneration_(condition)
source_revision: 435604
source_lastmod: '2026-11-28T13:56:25Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Has status groups
- Has tick type
- No stack type
- Has stack priority
- Has status properties
- Conditions
uids:
- MAG_DRUID_FOREST_REGENERATION
- MAG_DRUID_FOREST_REGENERATION
---

# 녹색 침대 재생 (상태) (Green Bed Regeneration (condition))

**녹색 침대 재생**

- [식물 성장 지면 효과](overgrown-foliage.md)나 [덩굴 지면 효과](difficult-terrain-vines.md) 위에서 턴을 시작하면 [생명력](../core-rules/hit-points.md)을 1d4 회복한다.

## 기술 정보

UID

`MAG_DRUID_FOREST_REGENERATION`

[중첩 ID](../core-rules/conditions.md): `MAG_DRUID_FOREST_REGENERATION`

[상태 그룹](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[중첩 우선순위](../core-rules/conditions.md): 0

[추가 속성](../core-rules/conditions.md): [ApplyToDead](technical/status-properties-applytodead.md), [DisableCombatlog](technical/status-properties-disablecombatlog.md), [DisablePortraitIndicator](technical/status-properties-disableportraitindicator.md), [IgnoreResting](technical/status-properties-ignoreresting.md)

## 비고

설명이 다소 오해를 부를 수 있다. 치유가 발동하려면 [휘감는 덩굴](../core-rules/surfaces/twisting-vines.md)이나 [식물 성장](../core-rules/surfaces/plant-growth-surface.md) 지면 효과 위에 서 있기만 하면 되고, 그 지면 효과에 딸린 이동 감속 상태에 걸려 있을 필요는 없다. [험지](technical/difficult-terrain-status-group.md)에 면역을 주는 수단으로 그 상태들을 무효화해도 이 상태의 치유 효과는 그대로 유지된다.

## 녹색 침대 재생의 출처

- [녹색 침대 재생](../features/passive/green-bed-regeneration.md)
