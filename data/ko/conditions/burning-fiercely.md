---
id: burning-fiercely
title_en: Burning Fiercely
title_ko: 맹렬한 연소
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Burning_Fiercely
source_revision: 446485
source_lastmod: '2026-11-28T13:54:33Z'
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
- BURNING_AZER
- BURNING
---

# 맹렬한 연소 (Burning Fiercely)

**맹렬한 연소**

- 턴마다 1d10의 [화염](../core-rules/damage-types/fire.md) 피해를 받는다.

## 기술 정보

UID

`BURNING_AZER`

[중첩 ID](../core-rules/conditions.md): `BURNING`

[상태 그룹](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md), [SG_Light](technical/sg-light.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[추가 속성](../core-rules/conditions.md): [Burning](technical/status-properties-burning.md), [DisableOverhead](technical/status-properties-disableoverhead.md), [IgnoreResting](technical/status-properties-ignoreresting.md), [InitiateCombat](technical/status-properties-initiatecombat.md)

## 맹렬한 연소의 출처

- [과열](../features/actions/overheat.md)

## 중첩 ID가 같은 상태

다음은 [중첩 ID가](../core-rules/conditions.md) `BURNING`인 상태로, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [연소](burning.md) | • 턴마다 1d4의 [화염](../core-rules/damage-types/fire.md) 피해를 받는다. |
| [연소](burning-orthonic.md) | • 턴마다 1d4의 [화염](../core-rules/damage-types/fire.md) 피해를 받는다. |
| 맹렬한 연소 | • 턴마다 1d10의 [화염](../core-rules/damage-types/fire.md) 피해를 받는다. |
| [성스러운 불](holy-fire-condition.md) | • 턴마다 1~4의 [광휘](../core-rules/damage-types/radiant.md) 피해를 받는다. |
| [녹아내림](melting.md) | • 턴마다 10d6의 [화염](../core-rules/damage-types/fire.md) 피해를 받는다. |
| [들끓는 지옥불](roiling-hellfire.md) | • 아베르누스 심장부의 불길이 이 개체를 휩싸 턴마다 6d6의 [화염](../core-rules/damage-types/fire.md) 피해를 준다. |
| [작열 오라](scorching-aura.md) | • 이 개체의 공격은 [젖음](wet.md) 상태가 되지 않는 한 1d6의 [화염](../core-rules/damage-types/fire.md) 피해를 추가로 준다. |
