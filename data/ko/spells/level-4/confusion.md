---
id: confusion
title_en: Confusion
title_ko: 혼란
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-4
source_url: https://bg3.wiki/wiki/Confusion
source_revision: 431662
source_lastmod: '2026-11-28T13:23:49Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Enchantment spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Wisdom saving throws
- Actions
uids:
- Target_Confusion
properties:
  Cost: Action + Level 4 Spell Slot
  Details:
  - WIS Save
  - 'Range: 18 m (60 ft)'
  - 'AoE: 6 m (20 ft) Radius'
  - 'Targets: All non-allied creatures in the radius'
  - Concentration
---

# 혼란 (Confusion)

**혼란**은 [4레벨 환혹술 주문](../spells.md)이다. 시전자는 한 무리의 크리처를 혼란에 빠뜨려 전투에서의 효율을 크게 떨어뜨릴 수 있다.

## 설명

한 무리의 크리처를 [혼란](https://bg3.wiki/wiki/Confused)에 빠뜨려, 무작위로 공격하고, 정처 없이 돌아다니고, 때로는 혼미한 상태로 턴을 건너뛰게 만듭니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [4레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md)
  - 사거리: 18 m (60 ft)
  - 효과 범위: 6 m (20 ft) 반경
  - 대상: 반경 안의 아군이 아닌 모든 크리처
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 추가 주문 슬롯 레벨마다 영향을 받는 범위의 반경이 2 m (7 ft)씩 늘어난다.

## 기술 정보

UID

`Target_Confusion`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 혼란

**[혼란](https://bg3.wiki/wiki/Confused)**

지속 시간: 3턴

[지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- 영향을 받는 개체는 모두에게 [적대적](https://bg3.wiki/wiki/Hostile)이 되고, 정처 없이 돌아다니며, 때로는 혼미한 상태로 턴을 건너뛴다

## 습득 방법

클래스:

- 클래스 레벨 7: [바드](../../classes/bard.md), [드루이드](../../classes/druid.md), [소서러](../../classes/sorcerer.md), [위저드](../../classes/wizard.md), [지식 권역](../../classes/subclasses/knowledge-domain.md) (권역 주문), [포자의 회합](../../classes/subclasses/circle-of-the-spores.md) (회합 주문), [땅의 회합](../../classes/subclasses/circle-of-the-land.md) (해안)

아이템으로 부여:

- [오르페우스의 반지](../../equipment/rings/orphic-ring.md) (재충전: [긴 휴식](../../core-rules/resting.md))

다른 습득 방법:

- 7레벨 이상(7+)에서 [섬뜩한 영창](../../features/other/eldritch-invocation.md) [무시무시한 말](../../features/passive/dreadful-word.md)을 선택한 [워락](../../classes/warlock.md)에게 부여된다.
- [4레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [혼란 두루마리](https://bg3.wiki/wiki/Scroll_of_Confusion)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 각 턴이 시작될 때, 영향을 받는 크리처는 [혼란](https://bg3.wiki/wiki/Confused)을 제거하기 위한 내성 굴림을 한다. 실패하면, 그 턴의 혼란 효과를 정하기 위해 숨겨져 있고 수정할 수 없는 d20 굴림을 한 번 더 한다.
  - 10 이하가 나오면, 대상은 [혼란의 혼미](https://bg3.wiki/wiki/Confused_Stupor)에 걸려 자기 턴 동안 기절한다.
  - 11 이상이 나오면 대상은 자기 턴을 진행하지만, 의사 결정은 광기 AI 아키타입에 따라 이루어진다. 이 AI는 기본적으로 (아군이든 적이든) 무작위 대상을 골라 공격하며, 대상의 방어력이나 [집중 중](https://bg3.wiki/wiki/Concentrating)인지 여부 등 더 똑똑한 NPC가 고려하는 요소를 모두 무시한다. 또한 [인간형 포박](../level-2/hold-person.md) 같은 제어 능력의 우선순위를 크게 낮추고 단순한 공격이나 피해 주문을 선호한다.[*확인 필요*]
  - 주문 설명이 암시하는 "정처 없이 돌아다니는" 결과는 별도로 존재하지 않는다.
- 혼란의 주문 영창은 **Demento Te**이며, 라틴어로 *"나는 너를 미치게 한다"*라는 뜻이다.
