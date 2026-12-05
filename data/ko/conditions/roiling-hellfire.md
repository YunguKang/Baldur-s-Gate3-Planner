---
id: roiling-hellfire
title_en: Roiling Hellfire
title_ko: '들끓는 지옥불'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Roiling_Hellfire
source_revision: 446488
source_lastmod: '2026-11-28T13:54:31Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Has status groups
- Has tick type
- No stack type
- Has stack priority
- Has status properties
- Bugs
- Conditions with shared stack IDs
- Conditions
uids:
- BURNING_HELLFIRE
- BURNING
---

# 들끓는 지옥불 (Roiling Hellfire)

**들끓는 지옥불**

- 아베르누스 심장부의 불길이 이 개체를 집어삼켜 턴마다 6d6의 [화염](../core-rules/damage-types/fire.md) 피해를 준다.

지옥불은 [화염](../core-rules/damage-types/fire.md) 피해에 대한 [저항](../core-rules/resistances.md)과 [면역](../core-rules/resistances.md)을 무시한다.

## 기술 정보

UID

`BURNING_HELLFIRE`

[중첩 ID](../core-rules/conditions.md): `BURNING`

[상태 그룹](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md), [SG_Light](technical/sg-light.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[중첩 우선순위](../core-rules/conditions.md): 1

[추가 속성](../core-rules/conditions.md): [Burning](technical/status-properties-burning.md), [DisableOverhead](technical/status-properties-disableoverhead.md), [IgnoreResting](technical/status-properties-ignoreresting.md), [InitiateCombat](technical/status-properties-initiatecombat.md)

## 버그

- 이 상태는 상태의 출처에 따라 저항과 면역을 자체적으로 무시하지 않는다.

## 들끓는 지옥불의 출처

- [지옥불](../core-rules/surfaces/hellfire.md)
- [지옥불 배기](../features/actions/hellfire-exhaust.md)
- [지옥화염 가르기](../spells/level-0/hellflame-cleave.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `BURNING`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [연소](burning.md) | • 턴마다 1d4 [화염](../core-rules/damage-types/fire.md) 피해를 받는다. |
| [연소](burning-orthonic.md) | • 턴마다 1d4 [화염](../core-rules/damage-types/fire.md) 피해를 받는다. |
| [맹렬한 연소](burning-fiercely.md) | • 턴마다 1d10 [화염](../core-rules/damage-types/fire.md) 피해를 받는다. |
| [성스러운 불](holy-fire-condition.md) | • 턴마다 1~4 [광휘](../core-rules/damage-types/radiant.md) 피해를 받는다. |
| [녹아내림](melting.md) | • 턴마다 10d6 [화염](../core-rules/damage-types/fire.md) 피해를 받는다. |
| 들끓는 지옥불 | • 아베르누스 심장부의 불길이 이 개체를 집어삼켜 턴마다 6d6의 [화염](../core-rules/damage-types/fire.md) 피해를 준다. |
| [작열 오라](scorching-aura.md) | • 이 개체의 공격은 [젖음](wet.md) 상태가 되지 않는 한 1d6의 [화염](../core-rules/damage-types/fire.md) 피해를 추가로 준다. |
