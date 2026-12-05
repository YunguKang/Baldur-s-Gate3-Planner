---
id: regeneration-condition
title_en: Regeneration (condition)
title_ko: 재생 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Regeneration_(condition)
source_revision: 447696
source_lastmod: '2026-11-28T13:54:38Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No stack type (temp)
- Has status groups
- Has tick type
- Has stack priority
- Has status properties
- Conditions
uids:
- WOOD_WOAD_REGENERATION, WOOD_WOAD_REGENERATION_SUMMON:Used by player summons
---

# 재생 (상태) (Regeneration (condition))

**재생**

- [우드 워드](../creatures/wood-woad.md)는 덩굴 지면 효과를 지나가면 [생명력](../core-rules/hit-points.md)을 10 회복한다. 단, 최근에 [화염](../core-rules/damage-types/fire.md) 피해를 받았다면 회복하지 않는다.

## 기술 정보

[중첩 ID](../core-rules/conditions.md): `WOOD_WOAD_REGENERATION, WOOD_WOAD_REGENERATION_SUMMON:Used by player summons`

[상태 그룹](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[중첩 우선순위](../core-rules/conditions.md): 0

[추가 속성](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md), [ForceOverhead](technical/status-properties-forceoverhead.md), [TickingWithSource](technical/status-properties-tickingwithsource.md)

## 재생의 출처

- [재생](../features/passive/regeneration.md)

## 재생을 가진 크리처

- [우드 워드](../creatures/wood-woad.md)
