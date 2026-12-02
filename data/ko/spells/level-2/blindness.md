---
id: blindness
title_en: Blindness
title_ko: 실명
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-2
source_url: https://bg3.wiki/wiki/Blindness
source_revision: 431666
source_lastmod: '2026-11-28T13:23:15Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Necromancy spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Constitution saving throws
- Actions
- Bugs
uids:
- Target_Blindness
properties:
  Cost: Action + Level 2 Spell Slot
  Details:
  - CON Save
  - 'Range: 18 m (60 ft)'
---

# 실명 (Blindness)

**실명**은 [2레벨 사령술 주문](../spells.md)이다. 주문시전자가 지정한 적대적 크리처를 마법으로 [실명](https://bg3.wiki/wiki/Blindness_(condition))시킬 수 있게 해 준다.

## 설명

크리처를 [실명](https://bg3.wiki/wiki/Blindness_(condition))시킵니다. 대상에 대한 [명중 굴림](../../core-rules/attacks.md)은 [이점](../../core-rules/advantage.md)을 얻고, 대상은 [불리점](../../core-rules/advantage.md)을 안고 공격합니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [2레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)
  - 사거리: 18 m (60 ft)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 2레벨을 넘는 주문 슬롯 레벨마다 대상 하나에게 추가로 영향을 준다.

## 기술 정보

UID

`Target_Blindness`

주문 플래그

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 실명

**[실명](https://bg3.wiki/wiki/Blindness_(condition))**

지속 시간: 10턴

[건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- [명중 굴림](../../core-rules/attacks.md)에 [불리점](../../core-rules/advantage.md)을 받는다. 공격과 주문의 사거리가 3 m (10 ft)로 줄어든다.
- 실명 상태인 크리처에 대한 명중 굴림은 [이점](../../core-rules/advantage.md)을 얻는다.
- 턴이 끝날 때마다 영향을 받은 크리처는 시전자의 [주문 내성 난이도](../../core-rules/dice-rolls.md)에 대해 [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)을 한다. 성공하면 상태가 제거된다.

## 습득 방법

클래스:

- 클래스 레벨 3: [바드](../../classes/bard.md), [클레릭](../../classes/cleric.md), [소서러](../../classes/sorcerer.md), [위저드](../../classes/wizard.md), [악마](../../classes/subclasses/the-fiend.md), [포자의 회합](../../classes/subclasses/circle-of-the-spores.md) (회합 주문), [죽음 권역](../../classes/subclasses/death-domain.md) (권역 주문)
- 클래스 레벨 8: [비전 괴도](../../classes/subclasses/arcane-trickster.md), [비술 기사](../../classes/subclasses/eldritch-knight.md)

그 밖의 습득 방법:

- [2레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [실명 두루마리](https://bg3.wiki/wiki/Scroll_of_Blindness)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- [실명 면역](../../features/passive/blind-immunity.md)도 참고.
- 실명은 [집중](../../core-rules/concentration.md)을 유지하지 않고도 무력화 효과를 걸 수 있는 비교적 소수의 주문 중 하나다.
- 실명의 주문 영창은 *Caeco Te*로, 라틴어로 "너를 눈멀게 한다"라는 뜻이다.

## 버그

- 이 주문의 상위 시전 버전은 여러 크리처를 대상으로 지정할 수 있게 되지만, 주문에 주문 플래그 `IgnorePreviouslyPickedEntities`가 없어서 같은 크리처를 여러 번 선택할 수 있고, 선택한 횟수만큼 내성 굴림을 하게 된다.
- 게임 내 툴팁은 '실명'이라는 단어를 [실명](../../conditions/blinded.md) 상태로 잘못 연결한다.
