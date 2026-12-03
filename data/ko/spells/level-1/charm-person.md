---
id: charm-person
title_en: Charm Person
title_ko: 인간형 매혹
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Charm_Person
source_revision: 327980
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Enchantment spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Wisdom saving throws
- Actions
uids:
- Target_CharmPerson
properties:
  Cost: Action + Level 1 Spell Slot
  Details:
  - WIS Save (Spell save DC)
  - 'Range: 18 m (60 ft)'
---

# 인간형 매혹 (Charm Person)

**인간형 매혹**은 [1레벨 환혹술 주문](../spells.md)이다. 주문시전자가 인간형 크리처를 일시적으로 매혹해 매력 판정에 이점을 얻을 수 있게 해 준다.

## 설명

[인간형](../../lists/list-of-creature-types.md)을 매혹해 자신을 공격하지 못하게 합니다. 대화에서 [매력](../../core-rules/abilities/charisma.md) [판정](../../core-rules/abilities.md)에 [이점](../../core-rules/advantage.md)을 얻습니다.

적은 [매혹](../../conditions/charmed.md)에 대한 [내성 굴림](../../core-rules/saving-throws.md)에 [이점](../../core-rules/advantage.md)을 얻습니다.

자신이나 아군이 대상에게 해를 입히면 상태가 일찍 끝납니다.

높은 난이도에서는 대상이 자신에게 마법을 걸었다며 당신을 추궁할 수 있습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))
  - 사거리: 18 m (60 ft)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 1레벨을 넘는 주문 슬롯 레벨마다 대상 하나에 추가로 영향을 준다.

## 기술 정보

UID

`Target_CharmPerson`

주문 플래그

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 매혹

**[매혹](../../conditions/charmed.md)**

지속 시간: 10턴

- 주문시전자를 공격할 수 없다. 주문시전자는 대화에서 [매력](../../core-rules/abilities/charisma.md) [판정](../../core-rules/abilities.md)에 [이점](../../core-rules/advantage.md)을 얻는다.

## 습득 방법

클래스:

- 클래스 레벨 1: [바드](../../classes/bard.md), [드루이드](../../classes/druid.md), [소서러](../../classes/sorcerer.md), [워락](../../classes/warlock.md), [위저드](../../classes/wizard.md), [속임수 권역](../../classes/subclasses/trickery-domain.md) (권역 주문)
- 클래스 레벨 3: [비전 괴도](../../classes/subclasses/arcane-trickster.md), [비술 기사](../../classes/subclasses/eldritch-knight.md)

특성으로 부여:

- [마법 입문자: 바드](../../features/passive/magic-initiate-bard.md)
- [마법 입문자: 드루이드](../../features/passive/magic-initiate-druid.md)
- [마법 입문자: 소서러](../../features/passive/magic-initiate-sorcerer.md)
- [마법 입문자: 워락](../../features/passive/magic-initiate-warlock.md)
- [마법 입문자: 위저드](../../features/passive/magic-initiate-wizard.md)

아이템으로 부여:

- [샤의 유혹](../../equipment/amulets/shars-temptation.md)

그 밖의 습득 방법:

- [위저드](../../classes/wizard.md)는 [인간형 매혹 두루마리](https://bg3.wiki/wiki/Scroll_of_Charm_Person)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.
