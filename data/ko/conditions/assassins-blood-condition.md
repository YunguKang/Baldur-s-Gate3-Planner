---
id: assassins-blood-condition
title_en: Assassin's Blood (condition)
title_ko: '암살자의 피 (상태)'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Assassin's_Blood_(condition)
source_revision: 446210
source_lastmod: '2026-11-28T13:57:04Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Conditions without sources
- Has status groups
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- POISON_ASSASSINS_BLOOD
- POISONED
---

# 암살자의 피 (상태) (Assassin's Blood (condition))

**암살자의 피**

- 크리처는 건강 [내성 굴림](../core-rules/saving-throws.md)에 성공하지 못하면 1d12 [독](../core-rules/damage-types/poison.md) 피해를 받고 다음 긴 휴식까지 중독 상태가 된다.
- 내성 굴림에 성공해도 절반의 피해를 받는다.

[중독](technical/poisoned-status-group.md)

## 기술 정보

UID

`POISON_ASSASSINS_BLOOD`

[중첩 ID](../core-rules/conditions.md): `POISONED`

[상태 그룹](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md), [SG_Poisoned](https://bg3.wiki/wiki/SG_Poisoned), [SG_Condition](technical/sg-condition.md)

[추가 속성](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md)

## 비고

- 설명이 상태의 실제 효과와 일치하지 않는다. 이 상태는 실제로는 모든 능력 판정과 명중 굴림에 불리점을 준다.
- 현재 이 상태를 얻는 유일한 방법은 [민타라](../creatures/minthara.md)와 키스한 뒤 100분의 1 확률에 걸리고, 여러 독 가운데 이 독이 무작위로 선택되는 것이다.

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `POISONED`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 암살자의 피 | • 크리처는 건강 [내성 굴림](../core-rules/saving-throws.md)에 성공하지 못하면 1d12 [독](../core-rules/damage-types/poison.md) 피해를 받고 다음 긴 휴식까지 중독 상태가 된다.<br>• 내성 굴림에 성공해도 절반의 피해를 받는다. |
| [유독 연기](noxious-fumes-bibberbang-condition.md) | • 영향을 받은 개체는 턴마다 1d4 [독](../core-rules/damage-types/poison.md) 피해를 받는다. [난이도](../core-rules/dice-rolls.md) 15 [건강](../core-rules/abilities/constitution.md) [내성 굴림](../core-rules/saving-throws.md)에 성공하지 못하면 2d4 [독](../core-rules/damage-types/poison.md) 피해를 추가로 받으며, 성공하면 절반의 피해를 받는다. |
| [중독](poisoned.md) | • [명중 굴림](../core-rules/attacks.md)과 [능력 판정](../core-rules/abilities.md)에 [불리점](../core-rules/advantage.md)을 받는다. |
| [독성 연기](poisonous-fumes.md) | • 턴마다 1d4 [독](../core-rules/damage-types/poison.md) 피해를 받는다.<br>• [명중 굴림](../core-rules/attacks.md)과 [능력 판정](../core-rules/abilities.md)에 [불리점](../core-rules/advantage.md)을 받는다. |
| [병약함](sickly.md) | • 몸 상태가 몹시 좋지 않다. 수상할 정도로. |
