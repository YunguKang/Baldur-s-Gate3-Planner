---
id: slow
title_en: Slow
title_ko: 감속
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-3
source_url: https://bg3.wiki/wiki/Slow
source_revision: 438312
source_lastmod: '2026-11-28T13:23:58Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Transmutation spells
- Spells that can be transcribed
- Wisdom saving throws
- Actions
- Bugs
uids:
- Target_Slow
properties:
  Cost: Action + Level 3 Spell Slot
  Details:
  - WIS Save
  - 'Range: 18 m (60 ft)'
  - 'Targets: 6 creatures'
  - Concentration
---

# 감속 (Slow)

**감속**은 [3레벨 변환술 주문](../spells.md)이다. 주문시전자가 대상의 이동 속도, 방어력, 민첩 내성 굴림을 낮추고 행동도 제한할 수 있게 해 준다.

## 설명

최대 6명의 적 주위의 시간을 뒤틀어 감속시킵니다. 대상은 멀리 가지 못하고, 할 수 있는 일이 줄어들며, 맞히기 쉬워집니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [3레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md)
  - 사거리: 18 m (60 ft)
  - 대상: 크리처 6명
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Target_Slow`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 감속

**[감속](../../conditions/slowed.md)**

지속 시간: 10턴

[지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- 영향을 받은 개체의 [이동 속도](../../core-rules/resources.md)가 절반이 되고, [방어력](../../core-rules/armour-class.md)과 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)이 2 감소한다.
- 이 개체는 [반응](../../core-rules/resources.md)을 사용할 수 없고*[[참고 사항 참조](../../conditions/slowed.md)]* 턴마다 공격을 1회까지만 할 수 있으며,*[[참고: 버그](../../conditions/slowed.md)]* [행동](../../core-rules/resources.md)과 [추가 행동](../../core-rules/resources.md) 중 하나만 할 수 있다.
- 시전한 주문이 1턴 지연될 수 있다.*[[참고: 버그](../../conditions/slowed.md)]*

## 습득 방법

클래스:

- 클래스 레벨 5: [소서러](../../classes/sorcerer.md), [위저드](../../classes/wizard.md), [위대한 옛것](../../classes/subclasses/the-great-old-one.md), [지식 권역](../../classes/subclasses/knowledge-domain.md) (권역 주문)
- 클래스 레벨 6: [전승 학파](../../classes/subclasses/college-of-lore.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

그 밖의 습득 방법:

- 레벨 5 이상에서 [섬뜩한 영창](../../features/other/eldritch-invocation.md) [정신의 수렁](../../features/passive/mire-the-mind.md)을 선택한 [워락](../../classes/warlock.md)에게도 부여된다.
- [3레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [감속 두루마리](https://bg3.wiki/wiki/Scroll_of_Slow)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 영향을 받은 크리처는 각자 자기 턴이 끝날 때 [지혜](../../core-rules/abilities/wisdom.md) 내성 굴림을 다시 하며, 성공하면 효과가 끝난다.

## 버그

- 원래 감속의 대상은 서로 달라야 하지만, 4레벨로 상위 시전할 때에는 *그리고 4레벨일 때에만* 같은 대상을 여러 번 선택할 수 있다. 예를 들어 적 둘을 각각 세 번씩 대상으로 지정해, 감속을 피하려면 내성 굴림을 따로 세 번 하게 만들 수 있다. 이는 4레벨 상위 시전 버전에 [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)) 플래그가 없기 때문이다.
- 두루마리로 시전하면 감속은 대상 6명을 *반드시* 지정해야 한다. 적을 두 번 선택할 수 없고 아군은 대상으로 지정할 수 없으므로, 첫 라운드가 지나면 이 두루마리를 쓰기 어려울 수 있다.
- [감속 (상태)#버그](../../conditions/slowed.md)를 참조.
