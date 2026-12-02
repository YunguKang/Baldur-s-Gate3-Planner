---
id: dominate-person
title_en: Dominate Person
title_ko: 인간형 지배
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-5
source_url: https://bg3.wiki/wiki/Dominate_Person
source_revision: 429733
source_lastmod: '2026-11-28T13:23:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 5 Spells
- Enchantment spells
- Spells that can be transcribed
- Wisdom saving throws
- Actions
- Bugs
uids:
- Target_DominatePerson
properties:
  Cost: Action + Level 5 Spell Slot
  Details:
  - WIS Save
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# 인간형 지배 (Dominate Person)

**인간형 지배**는 [5레벨 환혹술 주문](../spells.md)이다. 주문시전자가 [인간형](../../races/humanoid.md)을 일시적으로 아군으로 싸우게 만들 수 있게 해 준다.

## 설명

주변의 인간형을 [지배](https://bg3.wiki/wiki/Dominated)합니다. 아군은 영향을 받지 않습니다.

크리처는 피해를 받을 때마다 당신의 지배에 대한 [내성 굴림](../../core-rules/saving-throws.md)을 다시 할 수 있습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [5레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md)
  - 사거리: 18 m (60 ft)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이득은 없다.

## 기술 정보

UID

`Target_DominatePerson`

주문 플래그

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 지배됨

**[지배됨](https://bg3.wiki/wiki/Dominated)**

지속 시간: 10턴

[지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- 영향을 받는 개체는 이 주문의 시전자를 따라다니며 함께 싸운다.
- 피해를 받을 때마다 지혜 [내성 굴림](../../core-rules/saving-throws.md)에 성공하면 시전자의 통제에서 벗어날 수 있다.

## 습득 방법

클래스:

- 클래스 레벨 9: [바드](../../classes/bard.md), [소서러](../../classes/sorcerer.md), [위저드](../../classes/wizard.md), [대요정](../../classes/subclasses/the-archfey.md), [위대한 옛것](../../classes/subclasses/the-great-old-one.md), [속임수 권역](../../classes/subclasses/trickery-domain.md) (권역 주문), [지식 권역](../../classes/subclasses/knowledge-domain.md) (권역 주문)

아이템으로 부여:

- [님프 망토](../../equipment/cloaks/nymph-cloak.md) (재충전: [긴 휴식](../../core-rules/resting.md))

그 밖의 습득 방법:

- [5레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [인간형 지배 두루마리](https://bg3.wiki/wiki/Scroll_of_Dominate_Person)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 지배됨 상태의 캐릭터는 시전자를 따라다니며 시전자의 적과 싸우지만, 일반적인 소환수나 파티원처럼 직접 조종할 수는 없다.

## 버그

- 환혹술 위저드의 10레벨 특성 [환혹술 분할](../../features/passive/split-enchantment.md)과 소서러의 특성 [변형 마법: 이중 주문](../../features/passive/metamagic-twinned-spell.md)은 둘 다 시전자가 이 주문으로 인간형 둘을 대상으로 지정할 수 있게 해 주지만, 내성 굴림에 실패하더라도 하나만 지배한다. 두 번째 지배가 첫 번째 지배의 효과를 끝내기 때문이다.
