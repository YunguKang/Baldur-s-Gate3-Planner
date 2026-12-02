---
id: vicious-mockery
title_en: Vicious Mockery
title_ko: 악랄한 조롱
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-0
source_url: https://bg3.wiki/wiki/Vicious_Mockery
source_revision: 440091
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Cantrips
- Enchantment spells
- Spells that gain benefits at higher levels
- Wisdom saving throws
- Actions
- Sources of Psychic damage
- Bugs
uids:
- Target_ViciousMockery
properties:
  Cost: Action
  'Damage: 1~4': 1d4 Psychic
  Details:
  - 'WIS Save (On Save: Spell is negated)'
  - 'Range: 18 m (60 ft)'
---

# 악랄한 조롱 (Vicious Mockery)

> 이 문서는 바드와 워락이 사용하는 버전을 다룬다. 에필로그에서 밀릴이 사용하는 버전은 [악랄한 조롱 (밀릴)](https://bg3.wiki/wiki/Vicious_Mockery_(Milil))을, 그 밖의 사용자는 [악랄한 조롱 (동음이의)](https://bg3.wiki/wiki/Vicious_Mockery_(disambiguation))를 참조.

**악랄한 조롱**은 [소마법 (환혹술)](../spells.md)이다. 적에게 정신 피해를 주고 명중 굴림에 불리점을 준다.

## 설명

크리처를 모욕합니다. 대상은 다음 [명중 굴림](../../core-rules/attacks.md)에 [불리점](../../core-rules/advantage.md)을 받습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **피해: 1~4**: 1d4 [정신](../../core-rules/damage-types/psychic.md)
- **세부 정보**
  - [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) (내성 성공 시: 주문이 무효화된다)
  - 사거리: 18 m (60 ft)

## 상위 레벨에서

- [캐릭터 레벨](../../core-rules/character-level.md) 5에서 피해가 2d4 [정신](../../core-rules/damage-types/psychic.md)으로 증가한다.
- 캐릭터 레벨 10에서 피해가 3d4 [정신](../../core-rules/damage-types/psychic.md)으로 증가한다.

## 기술 정보

UID

`Target_ViciousMockery`

주문 플래그

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 악랄한 조롱

**[악랄한 조롱](https://bg3.wiki/wiki/Vicious_Mockery_(condition))**

지속 시간: 1턴

[지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- 다음 [명중 굴림](../../core-rules/attacks.md)에 [불리점](../../core-rules/advantage.md).

## 습득 방법

클래스:

- 클래스 레벨 1: [바드](../../classes/bard.md)
- 클래스 레벨 3: [워락](../../classes/warlock.md) ([고서의 계약](../../features/passive/pact-of-the-tome.md)을 통해)

재주로 부여: [마법 입문자: 바드](../../features/passive/magic-initiate-bard.md)

그 밖의 습득 방법:

- [위저드](../../classes/wizard.md)가 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있는 두루마리는 없다.

## 비고

- 대부분의 경우 이 주문을 시전하면 시전자가 대상에게 빈정대는 말이나 모욕을 던진다. [이 대사들](https://bg3.wiki/wiki/List_of_Vicious_Mockery_insults)은 평소 이 주문을 쓸 수 없는 캐릭터의 것까지 모두 음성으로 녹음되어 있다. (같은 대사가 [전승 학파](../../classes/subclasses/college-of-lore.md) 바드의 특성 [신랄한 말](../../features/passive/cutting-words.md)에도 쓰인다.)

- 이 주문에 맞은 대상은 시전자 쪽으로 돌아선다.

## 버그

- [악랄한 조롱](https://bg3.wiki/wiki/Vicious_Mockery_(condition))은 대상이 하는 *모든* "공격"에 제거된다. 여기에는 다른 크리처(아군 포함)를 대상으로 하는 거의 모든 공격과 주문이 포함되며, [명중 굴림](../../core-rules/attacks.md)이 없어도 된다.
- 코딩 오류 때문에, 악랄한 조롱에 대한 내성 굴림에 성공한 중립 크리처는 공격받은 것으로 간주되지 않아 적대적으로 변하지 않는다.
