---
id: animal-friendship
title_en: Animal Friendship
title_ko: '동물 친화'
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Animal_Friendship
source_revision: 374451
source_lastmod: '2026-11-28T13:21:52Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Enchantment spells
- Spells that gain benefits at higher levels
- Wisdom saving throws
- Actions
uids:
- Target_AnimalFriendship
properties:
  Cost: Action + Level 1 Spell Slot
  Details:
  - WIS Save (Spell save DC)
  - 'Range: 18 m (60 ft)'
---

# 동물 친화 (Animal Friendship)

**동물 친화**는 [1레벨 환혹술 주문](../spells.md)이다. [야수](../../creatures/beast.md)를 매혹하여 시전자에게 해칠 뜻이 없다고 믿게 만든다.

## 설명

야수가 당신을 공격하지 않도록 설득합니다.

크리처의 [지능](../../core-rules/abilities/intelligence.md)이 3 이하여야 합니다.<br>당신이나 아군이 대상을 다치게 하면 상태가 일찍 끝납니다.<br>높은 난이도에서는 주문이 끝날 때 대상이 적대적으로 변할 수 있습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))
  - 사거리: 18 m (60 ft)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 1레벨을 넘는 주문 슬롯 레벨마다 대상이 하나씩 늘어난다.

## 기술 정보

UID

`Target_AnimalFriendship`

주문 플래그

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 매혹

**[매혹](../../conditions/charmed.md)**

지속 시간: 10턴

- 주문시전자를 공격할 수 없다. 주문시전자는 대화에서 [매력](../../core-rules/abilities/charisma.md) [판정](../../core-rules/abilities.md)에 [이점](../../core-rules/advantage.md)을 얻는다.

## 습득 방법

클래스:

- 클래스 레벨 1: [바드](../../classes/bard.md), [드루이드](../../classes/druid.md), [자연 권역](../../classes/subclasses/nature-domain.md) (권역 주문)
- 클래스 레벨 2: [레인저](../../classes/ranger.md)

재주로 부여: [마법 입문자: 바드](../../features/passive/magic-initiate-bard.md), [마법 입문자: 드루이드](../../features/passive/magic-initiate-druid.md)

아이템으로 부여:

- [야수 조련사의 사슬](../../equipment/amulets/beastmasters-chain.md) (재충전: [긴 휴식](../../core-rules/resting.md))

그 밖의 습득 방법:

- [위저드](../../classes/wizard.md)는 [동물 친화 두루마리](https://bg3.wiki/wiki/Scroll_of_Animal_Friendship)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 *없다*.
