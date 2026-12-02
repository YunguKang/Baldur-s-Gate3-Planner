---
id: command
title_en: Command
title_ko: 명령
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Command
source_revision: 444655
source_lastmod: '2026-11-28T13:23:27Z'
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
- Target_Command_Container
properties:
  Cost: Action + Level 1 Spell Slot
  Details:
  - WIS Save
  - 'Range: 18 m (60 ft)'
---

# 명령 (Command)

**명령**은 [1레벨 환혹술 주문](../spells.md)이다. 주문시전자가 대상에게 도망치거나, 가까이 오거나, 멈추거나, 바닥에 엎드리거나, 무기를 떨어뜨리라고 명령할 수 있게 해 준다.

## 설명

크리처에게 도망치거나, 가까이 오거나, 멈추거나, 바닥에 엎드리거나, 무기를 떨어뜨리라고 명령합니다. 대상이 효과에 저항하려면 [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md)에 성공해야 합니다.

언데드에게는 효과가 없습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md)
  - 사거리: 18 m (60 ft)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 1레벨을 넘는 주문 슬롯 레벨마다 대상 하나에게 추가로 영향을 준다.

## 기술 정보

UID

`Target_Command_Container`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 변형

- [명령: 접근](https://bg3.wiki/wiki/Command:_Approach)
- [명령: 떨어뜨리기](https://bg3.wiki/wiki/Command:_Drop)
- [명령: 도주](https://bg3.wiki/wiki/Command:_Flee)
- [명령: 엎드리기](https://bg3.wiki/wiki/Command:_Grovel)
- [명령: 정지](https://bg3.wiki/wiki/Command:_Halt)

## 습득 방법

클래스:

- 클래스 레벨 1: [클레릭](../../classes/cleric.md), [악마](../../classes/subclasses/the-fiend.md), [지식 권역](../../classes/subclasses/knowledge-domain.md) (권역 주문)
- 클래스 레벨 2: [팔라딘](../../classes/paladin.md)
- 클래스 레벨 3: [왕관의 맹세](../../classes/subclasses/oath-of-the-crown.md) (맹세 주문)
- 클래스 레벨 6: [전승 학파](../../classes/subclasses/college-of-lore.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

재주로 부여: [마법 입문자: 클레릭](../../features/passive/magic-initiate-cleric.md)

아이템으로 부여:

- [폭군의 건틀릿](https://bg3.wiki/wiki/Gauntlet_of_the_Tyrant) (재충전: [긴 휴식](../../core-rules/resting.md))
- [짭짤한 시미터(르르르)](../../equipment/weapons/salty-scimitar-rrr.md) (재충전: [긴 휴식](../../core-rules/resting.md))

## 비고

- 크리처는 피해를 주는 지면 효과를 지나야 하는 [명령: 접근](https://bg3.wiki/wiki/Command:_Approach)처럼 직접적으로 해로운 명령은 따르지 않는다. 그러나 [명령: 접근](https://bg3.wiki/wiki/Command:_Approach)으로 근접 크리처의 위협 범위를 벗어나면서 [기회 공격](../../features/passive/opportunity-attack.md)을 유발하는 경우처럼 *간접적으로* 해로운 명령은 따른다. 그래서 포위된 크리처는 막대한 피해를 받을 수 있다.
- 게임에서 가장 유용한 주문 중 하나라고 할 만하다. 이 주문은 [집중](../../core-rules/concentration.md)이 필요 없고, [프롤로그](../../quests/escape-the-nautiloid.md)의 [노틸로이드](../../locations/nautiloid.md)에서부터 게임의 세 막 내내 바로 사용할 수 있으며, (대부분의) 적을 일시적으로 무력화하거나 무기를 [떨어뜨리게](https://bg3.wiki/wiki/Command:_Drop) 만들어 매우 유리한 결과를 얻는 경우가 많다.
- [소서러](../../classes/sorcerer.md)는 [변형 마법: 연장 주문](../../features/passive/metamagic-extended-spell.md)으로 명령의 지속 시간을 두 배로 늘릴 수 있다. 특히 대상은 주문이 처음 시전될 때에만 내성 굴림을 할 기회를 얻으므로, 실패하면 다시 굴릴 기회 없이 사실상 두 턴 동안 무력화된다.
