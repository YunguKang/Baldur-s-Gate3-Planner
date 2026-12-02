---
id: detect-thoughts
title_en: Detect Thoughts
title_ko: 생각 탐지
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-2
source_url: https://bg3.wiki/wiki/Detect_Thoughts
source_revision: 328589
source_lastmod: '2026-11-28T13:23:15Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Divination spells
- Ritual spells
- Spells that can be transcribed
- Actions
- Bugs
uids:
- Shout_DetectThoughts
properties:
  Cost: Action + Level 2 Spell Slot
  Details:
  - 'Range: Self'
  - Ritual
  - Concentration
---

# 생각 탐지 (Detect Thoughts)

**생각 탐지**는 [2레벨 예지술 주문](../spells.md)이다. 주문시전자가 보호되지 않은 정신에 정신 감응으로 연결하여, 대상 크리처와 대화하는 동안 그 생각을 들을 수 있게 해 준다.

## 설명

정신을 집중하여 특정 크리처와 대화하는 동안 그 생각을 읽습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [2레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - 사거리: 자신
  - [의식](../spells.md)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 효과는 없다.

## 기술 정보

UID

`Shout_DetectThoughts`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 생각 탐지

**[생각 탐지](https://bg3.wiki/wiki/Detect_Thoughts_(condition))**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 영향을 받은 크리처는 특정 크리처와 대화하는 동안 그 생각을 읽을 수 있다.

## 습득 방법

클래스:

- 클래스 레벨 3: [바드](../../classes/bard.md), [소서러](../../classes/sorcerer.md), [위저드](../../classes/wizard.md), [위대한 옛것](../../classes/subclasses/the-great-old-one.md), [포자의 회합](../../classes/subclasses/circle-of-the-spores.md) (회합 주문)
- 클래스 레벨 8: [비전 괴도](../../classes/subclasses/arcane-trickster.md), [비술 기사](../../classes/subclasses/eldritch-knight.md)

아이템으로 부여:

- [밝혀진 수수께끼](../../equipment/amulets/uncovered-mysteries.md) (재충전: [긴 휴식](../../core-rules/resting.md))
- [정의로운 자의 망치](../../equipment/weapons/hammer-of-the-just.md) (재충전: [긴 휴식](../../core-rules/resting.md))
- [영혼 인지의 가면](../../equipment/headwear/mask-of-soul-perception.md) (재충전: [짧은 휴식](../../core-rules/resting.md))
- [독심술 물약](../../items/consumables/potion-of-mind-reading.md)

그 밖의 습득 방법:

- [2레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [생각 탐지 두루마리](https://bg3.wiki/wiki/Scroll_of_Detect_Thoughts)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- NPC에게 생각 탐지를 사용하려고 하면 [지능](../../core-rules/abilities/intelligence.md) 또는 [지혜](../../core-rules/abilities/wisdom.md) [능력 판정](../../core-rules/abilities.md)을 굴린다. 실패하면 NPC가 적대적으로 변할 수 있다.
- [지식 권역](../../classes/subclasses/knowledge-domain.md)에는 이 주문의 다른 버전인 [생각 읽기](../../features/actions/read-thoughts.md)가 있다. 이 버전은 [주문 슬롯](../spells.md) 대신 [신성 변환 충전](../../features/other/channel-divinity-charge.md)을 소모해 사용하며, [의식](https://bg3.wiki/wiki/Ritual)으로 간주되지 않는다.
- 생각 탐지의 주문 영창은 **Video Veritatem**으로, 라틴어로 *"나는 진실을 본다"*라는 뜻이다.

## 버그

- 툴팁에는 이 주문이 [지능](../../core-rules/abilities/intelligence.md) 또는 [지혜](../../core-rules/abilities/wisdom.md)를 사용한다고 적혀 있지만, 지혜가 더 높더라도 크리처의 지능만 사용된다. 이는 실수로 보인다.

## 도전 과제

- **동전은 필요 없어**: 생각 탐지를 사용해 누군가의 생각을 엿보는 데 성공한다.
