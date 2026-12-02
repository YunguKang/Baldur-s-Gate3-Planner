---
id: armour-of-agathys
title_en: Armour of Agathys
title_ko: 아가시스의 갑옷
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Armour_of_Agathys
source_revision: 446559
source_lastmod: '2026-11-28T13:21:52Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 1 Spells
- Abjuration spells
- Spells that gain benefits at higher levels
- Actions
- Sources of Cold damage
- Bugs
- Sources of Temporary HP
uids:
- Shout_ArmorOfAgathys
properties:
  Cost: Action + Level 1 Spell Slot
  'Damage: 5': 5 Cold (When hit by a melee attack)
  Details: 'Range: Self'
---

# 아가시스의 갑옷 (Armour of Agathys)

**아가시스의 갑옷**은 [1레벨 방호술 주문](../spells.md)이다. 주문시전자가 시전자와 그 장비를 덮는 서리의 영체 갑옷을 만들 수 있게 한다. 이 갑옷은 시전자에게 추가 [생명력](../../core-rules/hit-points.md)을 주고, 추가된 생명력이 남아 있는 동안 적대적 대상에게 피해를 준다.

## 설명

[임시 생명력](../../core-rules/hit-points.md) 5를 얻고, 근접 공격으로 자신을 맞힌 크리처에게 5 [냉기](../../core-rules/damage-types/cold.md) 피해를 준다.

[임시 생명력](../../core-rules/hit-points.md)은 한 출처에서만 얻을 수 있다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **피해: 5**: 5 [냉기](../../core-rules/damage-types/cold.md) (근접 공격에 맞았을 때)
- **세부 정보**: 사거리: 자신

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 레벨마다 [임시 생명력](../../core-rules/hit-points.md) 5를 추가로 얻고 5 [냉기](../../core-rules/damage-types/cold.md) 피해를 추가로 준다.

## 기술 정보

UID

`Shout_ArmorOfAgathys`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 아가시스의 갑옷

**[아가시스의 갑옷](https://bg3.wiki/wiki/Armour_of_Agathys_(condition))**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 5 × 주문 레벨의 [임시 생명력](../../core-rules/hit-points.md)을 얻었다. 근접 공격에 맞으면 공격자는 5 × 주문 레벨의 [냉기](../../core-rules/damage-types/cold.md) 피해를 받는다. 임시 생명력을 잃으면 이 효과는 끝난다.

## 습득 방법

클래스:

- 클래스 레벨 1: [워락](../../classes/warlock.md), [용의 혈통](../../classes/subclasses/draconic-bloodline.md) (화이트/냉기 혈통)
- 클래스 레벨 6: [전승 학파](../../classes/subclasses/college-of-lore.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

재주로 부여: [마법 입문자: 워락](../../features/passive/magic-initiate-warlock.md)

아이템으로 부여:

- [얼음물림 로브](../../equipment/armour/icebite-robe.md) (재충전: [긴 휴식](../../core-rules/resting.md))

그 밖의 습득 방법:

- [위저드](../../classes/wizard.md)가 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있는 두루마리는 없다. [아가시스의 갑옷 두루마리](https://bg3.wiki/wiki/Scroll_of_Armour_of_Agathys)는 게임에서 완전히 삭제되었다.

## 비고

- [공생체](../../features/actions/symbiotic-entity.md)의 [임시 생명력](../../core-rules/hit-points.md)이 아가시스의 갑옷의 임시 생명력보다 많으면, 전자로 후자를 늘릴 수 있다. 그 밖에 대부분의 임시 생명력 출처는 이 주문을 다른 임시 생명력 출처와 똑같이 취급한다.
  - 아가시스의 갑옷이 부여하는 *최대* 생명력보다 낮으면 아무 효과가 없다.
  - 아가시스의 갑옷이 부여하는 *최대* 생명력보다 높으면 임시 생명력을 대체하고 아가시스의 갑옷을 끝낸다.
- 아가시스의 갑옷의 주문 영창은 *Mactē Virtutē*로, "덕으로 영예롭게 하라!"라는 뜻의 라틴어 명령이다.
- [얼음물림 로브](../../equipment/armour/icebite-robe.md)로 시전한 경우, 얼음물림 로브를 장착 해제하면 주문이 끝난다.

## 버그

- 주문 슬롯 레벨 3이나 4로 상위 시전하면, 툴팁 설명이 주문 슬롯 레벨 1 버전이 부여하는 상태를 잘못 가리킨다.
