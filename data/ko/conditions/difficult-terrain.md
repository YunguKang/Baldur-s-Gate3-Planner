---
id: difficult-terrain
title_en: Difficult Terrain
title_ko: 험지
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Difficult_Terrain
source_revision: 442637
source_lastmod: '2026-11-28T13:54:08Z'
retrieved: '2026-12-01'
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

# 험지 (Difficult Terrain)

**험지**

- [이동 속도](../core-rules/resources.md) 절반

## 기술 정보

[중첩 ID](../core-rules/conditions.md): `DIFFICULT_TERRAIN`

[상태 그룹](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md), [SG_DifficultTerrain](technical/difficult-terrain-status-group.md)

[추가 속성](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md), [DisableOverhead](technical/status-properties-disableoverhead.md)

## 비고

- 실제로는 이동 속도가 절반이 되는 것이 아니라, 험지 안에서 이동 속도 비용이 두 배가 된다. 크리처가 **험지** 범위를 1 m (3 ft) 이동하려면 이동 2 m (7 ft)를 소모해야 한다.
  - 이동 속도 비용은 이동할 때뿐 아니라 [대비 (근접)](../features/actions/brace-melee.md), [대비 (원거리)](../features/actions/brace-ranged.md), [준비](../features/actions/prepare.md) 같은 행동에도 두 배가 된다.
  - 지면 효과를 벗어나는 즉시 이동 속도 비용은 원래대로 돌아온다.
- 험지 위로 비행할 수 있다.
- 다음을 통해 **험지** 효과에 대한 면역을 얻을 수 있다: [온화한 걸음의 장화](../equipment/footwear/boots-of-genial-striding.md), [헬더스크 장화](../equipment/footwear/helldusk-boots.md), [자유 행동의 반지](../equipment/rings/ring-of-free-action.md), [이동의 자유](../spells/level-4/freedom-of-movement.md), [대지의 발걸음: 험지](../features/passive/lands-stride-difficult-terrain.md), [상급 무갑 이동](../features/passive/advanced-unarmoured-movement.md), [기동성: 험지 회피](../features/passive/mobile-evade-difficult-terrain.md).
  - 많은 지면 효과에는 [넘어짐](prone.md) 같은 다른 효과도 있으며, 이런 효과에는 면역이 되지 **않는다**는 점에 유의

## 험지의 출처

- [검은 촉수](../core-rules/surfaces/black-tentacles.md)
- [기름칠](../core-rules/surfaces/grease-surface.md)
- [얼음](../core-rules/surfaces/ice.md)
- [하수](../core-rules/surfaces/sewage.md)
- [가시](../core-rules/surfaces/spikes.md)
- [공허](../core-rules/surfaces/void.md)
- [가시 벽](../spells/areas/wall-of-thorns-area.md)
- [하다르의 굶주림](hunger-of-hadar-aura.md)
- [곤충 떼](insect-plague-aura.md)
- [성벽 오라](rampart-aura-condition.md)
- [야생 마법: 덩굴 성장](wild-magic-vine-growth-condition.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `DIFFICULT_TERRAIN`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 험지 | • [이동 속도](../core-rules/resources.md) 절반 |
| [험지: 깊은 물](difficult-terrain-deep-water.md) | • [이동 속도](../core-rules/resources.md) 절반. |
| [험지: 용암](difficult-terrain-lava.md) | • [이동 속도](../core-rules/resources.md) 절반. |
| [험지: 진흙](difficult-terrain-mud.md) | • [이동 속도](../core-rules/resources.md) 절반. |
| [험지: 덩굴](difficult-terrain-vines.md) | • [이동 속도](../core-rules/resources.md) 절반. |
| [험지: 거미줄](difficult-terrain-web.md) | • [이동 속도](../core-rules/resources.md) 절반. |
| [식물 성장](plant-growth-condition.md) | • 땅이 식물과 잡초로 뒤덮였다. [이동 속도](../core-rules/resources.md)가 4분의 1이 된다. |
