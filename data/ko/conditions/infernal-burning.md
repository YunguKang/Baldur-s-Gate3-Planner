---
id: infernal-burning
title_en: Infernal Burning
title_ko: 지옥의 연소
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Infernal_Burning
source_revision: 446481
source_lastmod: '2026-11-28T13:54:41Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Has status groups
- Has tick type
- No stack type
- No stack priority
- Has status properties
- Conditions
uids:
- HAV_MAG_INFERNAL_FIRE
- HAV_MAG_INFERNAL_FIRE
---

# 지옥의 연소 (Infernal Burning)

> [연소](burning.md) 및 [연소 (오르손)](burning-orthonic.md)과 혼동하지 말 것

**지옥의 연소**

- 영향을 받은 개체는 자신의 턴에 1d4 [화염](../core-rules/damage-types/fire.md) 피해를 받으며 [생명력](../core-rules/hit-points.md)을 회복할 수 없다.

## 기술 정보

UID

`HAV_MAG_INFERNAL_FIRE`

[중첩 ID](../core-rules/conditions.md): `HAV_MAG_INFERNAL_FIRE`

[상태 그룹](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md), [SG_Light](technical/sg-light.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[추가 속성](../core-rules/conditions.md): [Burning](technical/status-properties-burning.md), [DisableOverhead](technical/status-properties-disableoverhead.md), [IgnoreResting](technical/status-properties-ignoreresting.md), [InitiateCombat](technical/status-properties-initiatecombat.md)

## 비고

- 이 상태는 [돕기](../features/actions/help.md) 행동, [치유 물약](../items/consumables/potion-of-healing.md) 사용, [젖음](wet.md) 상태로는 제거할 수 없다.
- 이 상태의 출처인 `Projectile_HAV_InfernalFire`의 주문 설명은 이 상태를 "악마의 불"이라고 부른다.

## 지옥의 연소의 출처

- [오르손 폭발물](../items/consumables/orthon-explosive.md)
- [지옥의 용광로](../features/actions/hells-furnace.md)
