---
id: flesh-to-gold
title_en: Flesh to Gold
title_ko: 살점을 황금으로
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-6
source_url: https://bg3.wiki/wiki/Flesh_to_Gold
source_revision: 442893
source_lastmod: '2026-11-28T13:24:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 6 Spells
- Transmutation spells
- Constitution saving throws
- Actions
- Bugs
uids:
- Target_TWN_Tollhouse_FleshToGold
properties:
  Cost: Action + Level 6 Spell Slot
  Details:
  - CON Save
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# 살점을 황금으로 (Flesh to Gold)

> 참고: [살점을 돌로](flesh-to-stone.md)

**살점을 황금으로**는 [6레벨 변환술 주문](../spells.md)이다. 대상을 포박하고 3턴 뒤에 황금으로 바꾼다.

## 설명

대상을 [포박](../../conditions/restrained.md)한다. 3라운드 뒤 대상은 주문이 끝날 때까지 움직이지 못하는 순금 덩어리가 된다.

대상은 3턴 안에 [내성 굴림](../../core-rules/saving-throws.md)에 성공하지 못하면 [석화](../../conditions/petrified.md)된다.*[참고 사항 참조]*

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [6레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)
  - 사거리: 18 m (60 ft)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Target_TWN_Tollhouse_FleshToGold`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 살점을 황금으로: 1단계

**[살점을 황금으로: 1단계](https://bg3.wiki/wiki/Flesh_to_Gold:_Stage_1)**

지속 시간: 3턴

[건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- 영향을 받는 개체는 3턴에 걸쳐 몸이 황금으로 변하기 시작하면서 이동할 수 없다.
- 이 개체를 대상으로 한 [명중 굴림](../../core-rules/attacks.md)은 [이점](../../core-rules/advantage.md)을 받고, 이 개체의 명중 굴림과 민첩 [내성 굴림](../../core-rules/saving-throws.md)은 [불리점](../../core-rules/advantage.md)을 받는다.

## 습득 방법

아이템으로 부여:

- [서명된 무역 허가증](https://bg3.wiki/wiki/Signed_Trade_Visa)

## 비고

- 이 주문은 [서명된 무역 허가증](https://bg3.wiki/wiki/Signed_Trade_Visa)을 소모해 한 번만 시전할 수 있다. 죽으면 안 되는 특정 캐릭터에게 사용하면 예상치 못한 (플레이를 끝내는) 결과를 부를 수 있다. 이 주문은 [위저드의](../../classes/wizard.md) 주문책에 옮겨 적을 수 없다. 다만 기능이 동일한 주문인 [살점을 돌로](flesh-to-stone.md)는 11레벨 [위저드](../../classes/wizard.md)와 [워락](../../classes/warlock.md)이 배울 수 있다.
- 모든 두루마리와 마찬가지로, 이 주문을 시전할 때는 주문 슬롯을 소모하지 않고 두루마리 자체와 [행동](../../core-rules/resources.md)만 소모한다.
- 대상이 황금으로 변하려면 [내성 굴림](../../core-rules/saving-throws.md)에 총 *네 번* 실패해야 한다. 대상은 내성 굴림에 실패하는 턴마다 **살점을 황금으로** 디버프의 새 단계로 넘어가며, 모든 단계의 효과는 [포박](../../conditions/restrained.md)과 동일하다.
  - [살점을 황금으로: 1단계](https://bg3.wiki/wiki/Flesh_to_Gold:_Stage_1): 영향을 받는 개체는 3턴에 걸쳐 몸이 황금으로 변하기 시작하면서 이동할 수 없다.
  - [살점을 황금으로: 2단계](https://bg3.wiki/wiki/Flesh_to_Gold:_Stage_2): 영향을 받는 개체는 몸이 황금으로 변하고 있어 이동할 수 없다.
  - [살점을 황금으로: 3단계](https://bg3.wiki/wiki/Flesh_to_Gold:_Stage_3): 영향을 받는 개체는 몸이 황금화의 마지막 단계에 접어들어 이동할 수 없다.
  - 네 번째 턴에 대상은 [황금으로 변함](https://bg3.wiki/wiki/Turned_to_Gold) 상태가 된다.

## 버그

- 설명에는 효과가 '주문이 끝날 때까지' 지속된다고 적혀 있지만, 이 주문으로 인한 석화는 대상이 [바실리스크 기름](../../items/consumables/basilisk-oil.md)이나 [상급 회복](../level-5/greater-restoration.md) 같은 주문으로 치료되기 전까지 사실상 영구적이다.
- 살점을 황금으로는 부모 주문으로 사용하는 살점을 돌로의 아이콘을 잘못 사용한다.
- 시전에 집중이 필요하지만, 살점을 황금으로의 집중은 대상이 살점을 황금으로: 2단계로 넘어가는 즉시 끝나며 그 뒤로는 더 필요하지 않다.
- `HasFleshToSToneCheck()`라는 `khn` 함수 때문에, 살점을 돌로와 살점을 황금으로는 이 두 주문 중 하나에 이미 걸린 대상에게는 시전할 수 없어야 한다. 그러나 이 함수는 살점을 돌로의 상태만 검사하므로, 살점을 황금으로에 이미 걸린 크리처에게 살점을 돌로를 시전할 수 있다.
