---
id: improved-bardic-inspiration-condition
title_en: Improved Bardic Inspiration (condition)
title_ko: 향상된 바드의 고양감 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Improved_Bardic_Inspiration_(condition)
source_revision: 446894
source_lastmod: '2026-11-28T13:57:12Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- No status properties (temp)
- Has stack priority
- Bugs
- Conditions with shared stack IDs
- Conditions
uids:
- SCE_TIEFLINGFOLLOWUP_BARDIC_INSPIRATION
- BARDIC_INSPIRATION
- Interrupt_BardicInspiration_Attack
- Interrupt_BardicInspiration_Attack
---

# 향상된 바드의 고양감 (상태) (Improved Bardic Inspiration (condition))

> 참고: [향상된 바드의 고양감 (동음이의)](https://bg3.wiki/wiki/Improved_Bardic_Inspiration_(disambiguation))

**향상된 바드의 고양감**

- 바드의 고양감을 사용해 다음 [명중 굴림](../core-rules/attacks.md), [능력 판정](../core-rules/abilities.md), [내성 굴림](../core-rules/saving-throws.md)에 +1d12 보너스를 더할 수 있다.

## 기술 정보

UID

`SCE_TIEFLINGFOLLOWUP_BARDIC_INSPIRATION`

[중첩 ID](../core-rules/conditions.md): `BARDIC_INSPIRATION`

[중첩 우선순위](../core-rules/conditions.md): 0

## 지속 효과: 향상된 바드의 고양감: 명중 굴림 또는 능력 판정

[향상된 바드의 고양감: 명중 굴림 또는 능력 판정](../features/passive/improved-bardic-inspiration-attack-roll-or-ability-check.md)

다음 [명중 굴림](../core-rules/attacks.md) 또는 [능력 판정](../core-rules/abilities.md)에 +1d12 보너스를 더한다.

- 켜고 끌 수 있음

## 지속 효과: 향상된 바드의 고양감: 내성 굴림

[향상된 바드의 고양감: 내성 굴림](../features/passive/improved-bardic-inspiration-saving-throw.md)

다음 [내성 굴림](../core-rules/saving-throws.md)에 +1d12 보너스를 더한다.

- 켜고 끌 수 있음

## 반응: 바드의 공격

[바드의 공격](../features/actions/bardic-attack.md) (바드의 고양감)

[명중 굴림](../core-rules/attacks.md)에 +1d6 보너스를 더한다.

[바드의 고양감](https://bg3.wiki/wiki/Bardic_Inspiration_(Condition))을 소모한다.

- UID `Interrupt_BardicInspiration_Attack`

## 반응: 바드의 공격

[바드의 공격](../features/actions/bardic-attack.md) (바드의 고양감)

[명중 굴림](../core-rules/attacks.md)에 +1d6 보너스를 더한다.

[바드의 고양감](https://bg3.wiki/wiki/Bardic_Inspiration_(Condition))을 소모한다.

- UID `Interrupt_BardicInspiration_Attack`

## 버그

- 코딩 오류로 인해 이 상태는 d6 바드의 고양감의 자원과 반응도 함께 부여한다. 그 반응 중 하나를 사용하면 바드의 고양감 충전은 소모되지만 향상된 바드의 고양감 상태는 제거되지 않아, 바드가 아닌 캐릭터에게는 이 상태가 소모될 때까지 비어 있고 다시 채울 수 없는 바드의 고양감 충전 슬롯이 남는다.

## 향상된 바드의 고양감의 출처

- [향상된 바드의 고양감 (클래스 행동)](../features/actions/improved-bardic-inspiration-class-action.md)

## 중첩 ID가 같은 상태

[중첩 ID](../core-rules/conditions.md)가 `BARDIC_INSPIRATION`인 상태는 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [바드의 고양감](bardic-inspiration-condition.md) | • 바드의 고양감을 사용해 다음 [명중 굴림](../core-rules/attacks.md), [능력 판정](../core-rules/abilities.md), [내성 굴림](../core-rules/saving-throws.md)에 +1d6 보너스를 더할 수 있다.<br>• 보너스는 고양감을 준 [바드의](../classes/bard.md) 레벨에 따라 달라진다 |
| [전투 고양감](combat-inspiration-condition.md) | • 바드의 고양감을 사용해 자신의 다음 [명중 굴림](../core-rules/attacks.md), [능력 판정](../core-rules/abilities.md), [내성 굴림](../core-rules/saving-throws.md)에 +1d6 보너스를 더할 수 있다.<br>• 다음 무기 공격의 피해에, 또는 공격 한 번에 대한 [방어력](../core-rules/armour-class.md)에 +1d6 보너스를 더하는 것도 선택할 수 있다<br>• 보너스는 고양감을 준 [바드의](../classes/bard.md) 레벨에 따라 달라진다 |
| 향상된 바드의 고양감 | • 바드의 고양감을 사용해 다음 [명중 굴림](../core-rules/attacks.md), [능력 판정](../core-rules/abilities.md), [내성 굴림](../core-rules/saving-throws.md)에 +1d12 보너스를 더할 수 있다. |
