---
id: bardic-inspiration-condition
title_en: Bardic Inspiration (condition)
title_ko: 바드의 고양감 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Bardic_Inspiration_(condition)
source_revision: 446241
source_lastmod: '2026-11-28T13:54:37Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- No status properties (temp)
- Has stack priority
- Conditions with shared stack IDs
- Conditions
uids:
- BARDIC_INSPIRATION
- BARDIC_INSPIRATION_D8
- BARDIC_INSPIRATION_D10
- BARDIC_INSPIRATION
- Interrupt_BardicInspiration_Attack
- Interrupt_BardicInspiration_SavingThrow
---

# 바드의 고양감 (상태) (Bardic Inspiration (condition))

> 이 문서는 상태를 다룬다. 이 상태와 상호작용하는 아이템에 대해서는 [바드 세트](../equipment/sets/bard-set.md) 문서를 참조. 다른 뜻에 대해서는 [바드의 고양감 (동음이의)](https://bg3.wiki/wiki/Bardic_Inspiration_(disambiguation)) 문서를 참조.

**바드의 고양감**

- 바드의 고양감을 사용해 다음 [명중 굴림](../core-rules/attacks.md), [능력 판정](../core-rules/abilities.md), [내성 굴림](../core-rules/saving-throws.md)에 +1d6 보너스를 더할 수 있다.
- 보너스는 고양감을 준 [바드의](../classes/bard.md) 레벨에 따라 달라진다

## 기술 정보

UIDs

`BARDIC_INSPIRATION`

`BARDIC_INSPIRATION_D8`

`BARDIC_INSPIRATION_D10`

[중첩 ID](../core-rules/conditions.md): `BARDIC_INSPIRATION`

[중첩 우선순위](../core-rules/conditions.md): 0

## 지속 효과: 바드의 굴림

[바드의 굴림](../features/passive/bardic-roll.md)

다음 [능력 판정](../core-rules/abilities.md)에 +1d6 보너스를 더한다.

효과가 발동하면 바드의 고양감을 소모한다.

- 켜고 끌 수 있음

## 반응: 바드의 공격

[바드의 공격](../features/actions/bardic-attack.md) (바드의 고양감)

[명중 굴림](../core-rules/attacks.md)에 +1d6 보너스를 더한다.

[바드의 고양감](https://bg3.wiki/wiki/Bardic_Inspiration_(Condition))을 소모한다.

- UID `Interrupt_BardicInspiration_Attack`

## 반응: 바드의 방어

[바드의 방어](../features/actions/bardic-defence.md) (바드의 고양감)

[내성 굴림](../core-rules/saving-throws.md)에 +1d6 보너스를 더한다.

[바드의 고양감](https://bg3.wiki/wiki/Bardic_Inspiration_(Condition))을 소모한다.

- UID `Interrupt_BardicInspiration_SavingThrow`

## 바드의 고양감의 출처

- [바드의 고양감 (클래스 행동)](../features/actions/bardic-inspiration-class-action.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `BARDIC_INSPIRATION`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 바드의 고양감 | • 바드의 고양감을 사용해 다음 [명중 굴림](../core-rules/attacks.md), [능력 판정](../core-rules/abilities.md), [내성 굴림](../core-rules/saving-throws.md)에 +1d6 보너스를 더할 수 있다.<br>• 보너스는 고양감을 준 [바드의](../classes/bard.md) 레벨에 따라 달라진다 |
| [전투 고양감](combat-inspiration-condition.md) | • 바드의 고양감을 사용해 자신의 다음 [명중 굴림](../core-rules/attacks.md), [능력 판정](../core-rules/abilities.md), [내성 굴림](../core-rules/saving-throws.md)에 +1d6 보너스를 더할 수 있다.<br>• 다음 무기 공격의 피해나, 공격 한 번에 대한 [방어력](../core-rules/armour-class.md)에 +1d6 보너스를 받는 것을 선택할 수도 있다<br>• 보너스는 고양감을 준 [바드의](../classes/bard.md) 레벨에 따라 달라진다 |
| [향상된 바드의 고양감](improved-bardic-inspiration-condition.md) | • 바드의 고양감을 사용해 다음 [명중 굴림](../core-rules/attacks.md), [능력 판정](../core-rules/abilities.md), [내성 굴림](../core-rules/saving-throws.md)에 +1d12 보너스를 더할 수 있다. |
