---
id: shield-spell
title_en: Shield (spell)
title_ko: 방패 (주문)
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Shield_(spell)
source_revision: 425425
source_lastmod: '2026-11-28T13:23:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Spells
- Level 1 Spells
- Abjuration spells
- Reactions
- Bugs
uids:
- Shout_Shield_Wizard
- Shout_Shield_Sorcerer
- Shout_Shield_Warlock
- Interrupt_Shield_Wizard
properties:
  Cost: Reaction + Level 1 Spell Slot
  Details: 'Range: Self'
---

# 방패 (주문) (Shield (spell))

> 일반 아이템은 [방패](https://bg3.wiki/wiki/Shield_(item)) 참조. 장비 유형은 [방패 (장비)](../../equipment/other/shields-equipment.md) 참조.

**방패**는 [1레벨 방호술 주문](../spells.md)이다. 주문시전자가 마지막 순간에 적의 공격에 맞는 것을 피할 수 있다. 또한 자신에 대한 마법 화살 피해를 무효로 한다.

## 설명

적에게 맞기 직전에 [반응](../../core-rules/resources.md)을 사용해 [방어력](../../core-rules/armour-class.md)을 5 올린다. 또한 [마법 화살](magic-missile.md)의 피해를 받지 않는다. 이 효과는 자신의 다음 턴이 시작될 때까지 지속된다.

## 속성

- **비용**: [반응](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **세부 정보**: 사거리: 자신

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Shout_Shield_Wizard`

위저드 버전

`Shout_Shield_Sorcerer`

소서러 버전

`Shout_Shield_Warlock`

워락 버전

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 반응: 방패

방패 (반응 + 1레벨 주문 슬롯)

적에게 맞기 직전에 [방어력](../../core-rules/armour-class.md)을 5 올린다. [마법 화살](magic-missile.md)의 피해를 받지 않는다.

- 대상: 자신
- 묻기
- UID `Interrupt_Shield_Wizard`

## 상태: 방패

**[방패](https://bg3.wiki/wiki/Shield_(condition))**

지속 시간: 1턴

- 마법 화살에 면역이다.
- [방어력](../../core-rules/armour-class.md)이 5 증가한다.

## 습득 방법

클래스:

- 클래스 레벨 1: [소서러](../../classes/sorcerer.md), [위저드](../../classes/wizard.md), [헥스블레이드](../../classes/subclasses/the-hexblade.md)
- 클래스 레벨 3: [비전 괴도](../../classes/subclasses/arcane-trickster.md), [비술 기사](../../classes/subclasses/eldritch-knight.md)

재주로 부여: [마법 입문자: 소서러](../../features/passive/magic-initiate-sorcerer.md), [마법 입문자: 위저드](../../features/passive/magic-initiate-wizard.md)

아이템으로 부여:

- [하퍼의 목걸이](../../equipment/amulets/amulet-of-the-harpers.md) (재충전: [긴 휴식](../../core-rules/resting.md))
- [방어의 방패](https://bg3.wiki/wiki/Shield_of_Shielding) (재충전: [긴 휴식](../../core-rules/resting.md))
- [우아한 징 박힌 가죽 갑옷](../../equipment/armour/elegant-studded-leather.md) (재충전: [짧은 휴식](../../core-rules/resting.md))

그 밖의 습득 방법:

- [위저드](../../classes/wizard.md)가 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있는 두루마리는 없다. [방패 두루마리](https://bg3.wiki/wiki/Scroll_of_Shield)는 게임에서 완전히 삭제되었다.

## 비고

- 이 주문은 [주문 부패](https://bg3.wiki/wiki/Spell_Rot)를 유발하지 않는다.
- [매력](../../core-rules/abilities/charisma.md)을 [주문 시전 능력치](../spells.md)로 쓰는 클래스가 둘 이상인 캐릭터(예: [소서러](../../classes/sorcerer.md)와 [헥스블레이드](../../classes/subclasses/the-hexblade.md))가 이 주문을 원하면 두 클래스 모두에서 선택할 수 있다.
- [위저드](../../classes/wizard.md), [비전 괴도](../../classes/subclasses/arcane-trickster.md), [비술 기사](../../classes/subclasses/eldritch-knight.md) 클래스는 같은 [주문 시전 능력치](../spells.md)([지능](../../core-rules/abilities/intelligence.md))를 쓰지만, 한 캐릭터가 이 클래스들을 통해 이 주문을 여러 번 고를 수는 없으며 다음 규칙을 따른다.
  - [위저드](../../classes/wizard.md)로 선택한 것은 효율이 더 낮다고 간주되어 항상 나머지 둘로 대체된다.
  - [비전 괴도](../../classes/subclasses/arcane-trickster.md)나 [비술 기사](../../classes/subclasses/eldritch-knight.md) 중 한쪽에서 선택하면 다른 쪽에서는 선택할 수 없다.

## 버그

- 코딩 오류 때문에 방패는 [비전 보호막](../../conditions/arcane-ward-condition.md) 충전을 부여하지 않는다.
- 주문 검사 목록이 불완전하기 때문에, 방패를 반응으로 사용한 *뒤* 그 턴의 남은 시간 동안 [일리시드 비전술사](https://bg3.wiki/wiki/Illithid_Arcanist)의 마법 화살 피해는 방패로 줄어들지 않는다.
- 아이템이 제공한 방패는 원래 시전자의 다음 턴이 시작될 때까지 지속되어야 할 이로운 효과를 전혀 제공하지 않는다.
