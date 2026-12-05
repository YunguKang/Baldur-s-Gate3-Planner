---
id: burning-orthonic
title_en: Burning (Orthonic)
title_ko: 연소 (오르손)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Burning_(Orthonic)
source_revision: 446483
source_lastmod: '2026-11-28T13:57:12Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Has status groups
- Has tick type
- No stack type
- No stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- MAG_INFERNAL_BURNING
- BURNING
---

# 연소 (오르손) (Burning (Orthonic))

> [연소](burning.md) 및 [지옥의 연소](infernal-burning.md)와 혼동하지 말 것

**연소**

- 턴마다 1d4 [화염](../core-rules/damage-types/fire.md) 피해를 받는다.

## 기술 정보

UID

`MAG_INFERNAL_BURNING`

[중첩 ID](../core-rules/conditions.md): `BURNING`

[상태 그룹](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md), [SG_Light](technical/sg-light.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[추가 속성](../core-rules/conditions.md): [Burning](technical/status-properties-burning.md), [DisableOverhead](technical/status-properties-disableoverhead.md), [IgnoreResting](technical/status-properties-ignoreresting.md), [InitiateCombat](technical/status-properties-initiatecombat.md)

## 비고

- [연소](burning.md)와 달리 이 상태는 [돕기](../features/actions/help.md) 행동, [치유 물약](../items/consumables/potion-of-healing.md) 사용, [젖음](wet.md) 상태가 되는 것으로 제거할 수 없다.
- 게임 내에서 이 상태는 연소와 똑같이 표시된다. 이 위키 문서에서 "오르손"이라는 표기를 붙인 것은, 이 상태를 거는 두 폭발물이 모두 폭발할 때 내부 이름이 `Projectile_MineExplosion_Orthon`인 [악마의 화염 폭발](../features/actions/fiendish-flameblast.md)을 사용하기 때문이다. 이 상태 자체의 내부 이름 `MAG_INFERNAL_BURNING`에서 딴 "지옥"이라는 표기는 별개의 상태인 [지옥의 연소](infernal-burning.md)와 너무 비슷하다.

## 연소의 출처

- [지옥의 응보](../features/passive/infernal-retribution.md)
- [악마의 화염 폭발](../features/actions/fiendish-flameblast.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `BURNING`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [연소](burning.md) | • 턴마다 1d4 [화염](../core-rules/damage-types/fire.md) 피해를 받는다. |
| 연소 | • 턴마다 1d4 [화염](../core-rules/damage-types/fire.md) 피해를 받는다. |
| [맹렬한 연소](burning-fiercely.md) | • 턴마다 1d10 [화염](../core-rules/damage-types/fire.md) 피해를 받는다. |
| [성스러운 불](holy-fire-condition.md) | • 턴마다 1~4 [광휘](../core-rules/damage-types/radiant.md) 피해를 받는다. |
| [녹아내림](melting.md) | • 턴마다 10d6 [화염](../core-rules/damage-types/fire.md) 피해를 받는다. |
| [들끓는 지옥불](roiling-hellfire.md) | • 아베르누스 심장부의 불길이 이 개체를 휘감아 턴마다 6d6 [화염](../core-rules/damage-types/fire.md) 피해를 준다. |
| [작열 오라](scorching-aura.md) | • 이 개체의 공격은 [젖음](wet.md) 상태가 되지 않는 한 1d6의 추가 [화염](../core-rules/damage-types/fire.md) 피해를 준다. |
