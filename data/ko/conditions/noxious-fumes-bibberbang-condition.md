---
id: noxious-fumes-bibberbang-condition
title_en: Noxious Fumes (Bibberbang, condition)
title_ko: '유독 연기 (비버뱅, 상태)'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Noxious_Fumes_(Bibberbang,_condition)
source_revision: 447185
source_lastmod: '2026-11-28T13:55:43Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has tick type
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- BIBBERBANG_FUMES
- POISONED
---

# 유독 연기 (비버뱅, 상태) (Noxious Fumes (Bibberbang, condition))

> [산성](../core-rules/damage-types/acid.md) 피해를 주는 비슷한 상태는 [유독 연기](noxious-fumes-acid-condition.md)를 참고

**유독 연기**

- 영향을 받은 개체는 턴마다 1d4의 [독](../core-rules/damage-types/poison.md) 피해를 받는다. [난이도](../core-rules/dice-rolls.md) 15의 [건강](../core-rules/abilities/constitution.md) [내성 굴림](../core-rules/saving-throws.md)에 성공하지 못하면 2d4의 [독](../core-rules/damage-types/poison.md) 피해를 추가로 받으며, 성공하면 절반의 피해를 받는다.

[중독](technical/poisoned-status-group.md)

## 기술 정보

UID

`BIBBERBANG_FUMES`

[중첩 ID](../core-rules/conditions.md): `POISONED`

[상태 그룹](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md), [SG_Poisoned](https://bg3.wiki/wiki/SG_Poisoned), [SG_Condition](technical/sg-condition.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[추가 속성](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md)

## 유독 연기의 출처

- [유독 연기](../core-rules/surfaces/noxious-fumes.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `POISONED`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [암살자의 피](assassins-blood-condition.md) | • 크리처는 건강 [내성 굴림](../core-rules/saving-throws.md)에 성공하지 못하면 1d12의 [독](../core-rules/damage-types/poison.md) 피해를 받고 다음 긴 휴식까지 중독된다.<br>• 내성 굴림에 성공해도 절반의 피해를 받는다. |
| 유독 연기 | • 영향을 받은 개체는 턴마다 1d4의 [독](../core-rules/damage-types/poison.md) 피해를 받는다. [난이도](../core-rules/dice-rolls.md) 15의 [건강](../core-rules/abilities/constitution.md) [내성 굴림](../core-rules/saving-throws.md)에 성공하지 못하면 2d4의 [독](../core-rules/damage-types/poison.md) 피해를 추가로 받으며, 성공하면 절반의 피해를 받는다. |
| [중독](poisoned.md) | • [명중 굴림](../core-rules/attacks.md)과 [능력 판정](../core-rules/abilities.md)에 [불리점](../core-rules/advantage.md)을 받는다. |
| [독성 연기](poisonous-fumes.md) | • 턴마다 1d4 [독](../core-rules/damage-types/poison.md) 피해를 받는다.<br>• [명중 굴림](../core-rules/attacks.md)과 [능력 판정](../core-rules/abilities.md)에 [불리점](../core-rules/advantage.md)을 받는다. |
| [병약함](sickly.md) | • 몸 상태가 몹시 좋지 않다 - 수상할 정도로. |
