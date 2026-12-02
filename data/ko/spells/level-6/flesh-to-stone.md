---
id: flesh-to-stone
title_en: Flesh to Stone
title_ko: 살점을 돌로
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-6
source_url: https://bg3.wiki/wiki/Flesh_to_Stone
source_revision: 442886
source_lastmod: '2026-11-28T13:24:36Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 6 Spells
- Transmutation spells
- Spells that can be transcribed
- Constitution saving throws
- Actions
- Bugs
uids:
- Target_FleshToStone
properties:
  Cost: Action + Level 6 Spell Slot
  Details:
  - CON Save (Spell save DC)
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# 살점을 돌로 (Flesh to Stone)

> 참고: [살점을 황금으로](flesh-to-gold.md)

**살점을 돌로**는 [6레벨 변환술 주문](../spells.md)이다. 시전자가 적을 위축시켜, 일시적으로 돌로 변할 때까지 [포박 중](https://bg3.wiki/wiki/Flesh_to_Stone:_Restrained_Stage_1) 상태로 둘 수 있다.

## 설명

적을 위축시켜, 일시적으로 돌로 변할 때까지 [포박 중](https://bg3.wiki/wiki/Flesh_to_Stone:_Restrained_Stage_1) 상태로 둔다.

대상은 3턴 안에 [내성 굴림](../../core-rules/saving-throws.md)에 성공하지 못하면 [석화](../../conditions/petrified.md)된다.*[참고 사항 참조]*

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [6레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))
  - 사거리: 18 m (60 ft)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Target_FleshToStone`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 살점을 돌로: 포박 1단계

**[살점을 돌로: 포박 1단계](https://bg3.wiki/wiki/Flesh_to_Stone:_Restrained_Stage_1)**

지속 시간: 3턴

[건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- 영향을 받은 개체는 3턴에 걸쳐 몸이 석화되기 시작하면서 이동할 수 없다.
- 이 개체에 대한 [명중 굴림](../../core-rules/attacks.md)은 [이점](../../core-rules/advantage.md)을 얻고, 이 개체의 명중 굴림과 민첩 [내성 굴림](../../core-rules/saving-throws.md)은 [불리점](../../core-rules/advantage.md)을 받는다.

## 습득 방법

클래스:

- 클래스 레벨 11: [위저드](../../classes/wizard.md), [워락](../../classes/warlock.md)

그 밖의 습득 방법:

- [6레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [살점을 돌로 두루마리](https://bg3.wiki/wiki/Scroll_of_Flesh_to_Stone)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 대상이 돌로 변하려면 [내성 굴림](../../core-rules/saving-throws.md)에 모두 *네 번* 실패해야 한다. 대상이 내성 굴림에 실패하는 턴마다 **살점을 돌로** 디버프가 새 단계로 넘어가며, 모든 단계는 효과가 [포박](../../conditions/restrained.md)과 같다.
  - **[살점을 돌로: 포박 1단계](https://bg3.wiki/wiki/Flesh_to_Stone:_Restrained_Stage_1):** 영향을 받은 개체는 3턴에 걸쳐 몸이 석화되기 시작하면서 이동할 수 없다.
  - **[살점을 돌로: 포박 2단계](https://bg3.wiki/wiki/Flesh_to_Stone:_Restrained_Stage_2):** 영향을 받은 개체는 몸의 석화가 진행되면서 이동할 수 없다.
  - **[살점을 돌로: 포박 3단계](https://bg3.wiki/wiki/Flesh_to_Stone:_Restrained_Stage_3):** 영향을 받은 개체는 몸이 뼈까지 굳어 가는 석화의 마지막 단계에 접어들면서 이동할 수 없다.
  - 네 번째 턴에 대상은 [석화](../../conditions/petrified.md) 상태가 된다.
- 이 주문은 네 번의 석화 내성 굴림이 진행되는 동안에는 적대 행위를 유발하지 않고 크리처에게 시전할 수 있다. 그러나 크리처가 돌로 변하거나 내성 굴림에 성공하면 근처에 있던 그 크리처의 아군이 적대적으로 변하거나 경비병이 대응에 나선다.

## 버그

- 설명에는 효과가 '일시적'이라고 되어 있지만, 이 주문의 석화는 [바실리스크 기름](../../items/consumables/basilisk-oil.md)이나 [상급 회복](../level-5/greater-restoration.md) 같은 주문으로 치료하기 전까지 실제로는 영구적이다.
- `HasFleshToSToneCheck()`라는 `khn` 함수에 따라, **살점을 돌로**와 [살점을 황금으로](flesh-to-gold.md)는 이미 이 두 주문 중 하나에 걸린 대상에게 시전할 수 없어야 한다. 그러나 이 함수는 살점을 돌로 상태만 검사하므로, 이미 살점을 황금으로에 걸린 크리처에게 살점을 돌로를 시전할 수 있다.
