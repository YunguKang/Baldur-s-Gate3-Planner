---
id: within-the-mind-sanctuary
title_en: Within the Mind Sanctuary
title_ko: 정신 성역 내부
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Within_the_Mind_Sanctuary
source_revision: 445703
source_lastmod: '2026-11-28T13:55:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Condition pages with honour properties
- No status groups
- Has tick type
- No stack type
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- TAD_MIND_SANCTUARY
- TAD_MIND_SANCTUARY
---

# 정신 성역 내부 (Within the Mind Sanctuary)

**정신 성역 내부**

- 영향을 받은 개체는 정신 성역 안에 머무는 동안 행동과 추가 행동을 서로 바꿔 쓸 수 있다.
- 행동과 추가 행동을 모두 사용하면 이 상태가 끝나고, 영향을 받은 개체는 [정신 성역: 고갈됨](mind-sanctuary-depleted.md) 상태를 얻는다.

### 명예 모드

- 정신 성역 내부는 대신 [정신 성역: 가속](mind-sanctuary-haste.md)을 부여하며, 다른 출처의 [신속](hastened-condition.md)이나 [감속](slowed.md)이 그 안의 크리처에게 영향을 주지 못하게 한다.

## 기술 정보

UID

`TAD_MIND_SANCTUARY`

[중첩 ID](../core-rules/conditions.md): `TAD_MIND_SANCTUARY`

[지속 시간 감소](../core-rules/conditions.md): N/A

[중첩 우선순위](../core-rules/conditions.md): 1

[추가 속성](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md)

### 명예 모드

[중첩 우선순위](../core-rules/conditions.md): 15

## 상태: 정신 성역: 고갈됨

**[정신 성역: 고갈됨](mind-sanctuary-depleted.md)**

지속 시간: 1턴

- 이번 턴에는 정신 성역의 효과를 더 받을 수 없다.

## 상태: 정신 성역: 가속

**[정신 성역: 가속](mind-sanctuary-haste.md)**

지속 시간: 1턴

- 영향을 받은 개체는 [방어력](../core-rules/armour-class.md)에 +2 보너스를 받고 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻으며, [이동 속도](../core-rules/resources.md)가 9 m (30 ft) 증가하고,*[[참고: 버그](mind-sanctuary-haste.md)]* 턴마다 [행동](../core-rules/resources.md)을 하나 더 할 수 있다.
- 상태가 끝나면 크리처는 [무기력](lethargic.md) 상태가 된다.*[[참고: 버그](mind-sanctuary-haste.md)]*
- 신속 상태인 크리처는 추가로 얻은 행동으로 [추가 공격](../features/passive/extra-attack.md)을 사용할 수 없다.

## 정신 성역 내부의 출처

- [정신 성역](../spells/areas/mind-sanctuary-area.md)

## 중첩 ID가 같은 상태

다음은 [중첩 ID가](../core-rules/conditions.md) `TAD_MIND_SANCTUARY`인 상태로, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [정신 성역: 고갈됨](mind-sanctuary-depleted.md) | • 이번 턴에는 정신 성역의 효과를 더 받을 수 없다. |
| 정신 성역 내부 | • 영향을 받은 개체는 정신 성역 안에 머무는 동안 행동과 추가 행동을 서로 바꿔 쓸 수 있다.<br>• 행동과 추가 행동을 모두 사용하면 이 상태가 끝나고, 영향을 받은 개체는 [정신 성역: 고갈됨](mind-sanctuary-depleted.md) 상태를 얻는다. |
