---
id: bane-spell
title_en: Bane (spell)
title_ko: 억압 (주문)
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Bane_(spell)
source_revision: 404069
source_lastmod: '2026-11-28T13:21:52Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Enchantment spells
- Spells that gain benefits at higher levels
- Charisma saving throws
- Actions
uids:
- Target_Bane
properties:
  Cost: Action + Level 1 Spell Slot
  Details:
  - CHA Save (Spell save DC)
  - 'Range: 9 m (30 ft)'
  - Concentration
---

# 억압 (주문) (Bane (spell))

**억압**은 [1레벨 환혹술 주문](../spells.md)이다. 시전자가 적에게 일시적으로 저주를 걸어, 공격이 더 자주 빗나가게 하고 내성 굴림을 약화시킬 수 있게 해 준다.

## 설명

최대 3명의 크리처가 [명중 굴림](../../core-rules/attacks.md)과 [내성 굴림](../../core-rules/saving-throws.md)에 **-1d4** 페널티를 받습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - [매력](../../core-rules/abilities/charisma.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))
  - 사거리: 9 m (30 ft)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 1레벨을 넘는 주문 슬롯 레벨마다 대상 하나에게 추가로 영향을 준다.

## 기술 정보

UID

`Target_Bane`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 억압

**[억압](../../conditions/bane-condition.md)**

지속 시간: 10턴

- [명중 굴림](../../core-rules/attacks.md)과 [내성 굴림](../../core-rules/saving-throws.md)에 **-1d4** 페널티를 받는다.

## 습득 방법

클래스:

- 클래스 레벨 1: [바드](../../classes/bard.md), [클레릭](../../classes/cleric.md)
- 클래스 레벨 3: [복수의 맹세](../../classes/subclasses/oath-of-vengeance.md) (맹세 주문)

재주로 부여: [마법 입문자: 바드](../../features/passive/magic-initiate-bard.md), [마법 입문자: 클레릭](../../features/passive/magic-initiate-cleric.md)

그 밖의 습득 방법:

- 2레벨 이상에서 [섬뜩한 영창](../../features/other/eldritch-invocation.md) [다섯 운명의 도둑](../../features/passive/thief-of-five-fates.md)을 선택한 [워락](../../classes/warlock.md)에게도 부여된다. 이렇게 얻은 경우 이 주문은 워락 [주문 슬롯](../spells.md)을 사용해 [긴 휴식](../../core-rules/resting.md)마다 한 번 시전할 수 있다.
- [위저드](../../classes/wizard.md)가 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있는 두루마리는 없다. [억압 두루마리](https://bg3.wiki/wiki/Scroll_of_Bane)는 게임에서 완전히 삭제되었다.

## 비고

- 억압의 주문 영창은 **Tu Es Nihil**로, 라틴어로 *"그대는 아무것도 아니다"*라는 뜻이다.
