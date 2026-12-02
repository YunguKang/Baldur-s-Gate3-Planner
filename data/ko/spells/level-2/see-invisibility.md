---
id: see-invisibility
title_en: See Invisibility
title_ko: 투명체 감지
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-2
source_url: https://bg3.wiki/wiki/See_Invisibility
source_revision: 439615
source_lastmod: '2026-11-28T13:23:49Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 2 Spells
- Divination spells
- Spells that can be transcribed
- Dexterity saving throws
- Actions
- Bugs
uids:
- Shout_SeeInvisibility
properties:
  Cost: Action + Level 2 Spell Slot
  Details:
  - DEX Save (Spell save DC)
  - 'Range: Self'
  - 'AoE: 9 m (30 ft) Radius'
---

# 투명체 감지 (See Invisibility)

> 이 문서는 주문을 다룬다. 다른 뜻에 대해서는 [투명체 감지 (동음이의)](https://bg3.wiki/wiki/See_Invisibility_(disambiguation))를 참조.

**투명체 감지**는 [2레벨 예지술 주문](../spells.md)이다. 주문시전자가 [행동 불능](../../conditions/incapacitated-condition.md) 상태가 아닌 동안 범위 내의 [투명](../../conditions/invisible.md)한 물체와 크리처를 볼 수 있게 해 준다. 범위 내 크리처가 민첩 내성 굴림에 실패하면 [투명](../../conditions/invisible.md) 상태를 잃는다.

## 설명

[투명](../../conditions/invisible.md) 상태인 크리처를 볼 수 있게 되고, 다른 이들에게도 드러낼 수 있습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [2레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))
  - 사거리: 자신
  - 효과 범위: 9 m (30 ft) 반경

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Shout_SeeInvisibility`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 투명체 감지

**[투명체 감지](../../conditions/see-invisibility-condition.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 9 m (30 ft) 이내의 [투명](../../conditions/invisible.md) 크리처를 볼 수 있다.
- 크리처는 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)에 성공하지 못하면 투명 상태를 잃는다.

## 상태: 드러남

**[드러남](https://bg3.wiki/wiki/Revealed)**

[민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

영향을 받은 개체는 [투명체 감지](../../conditions/see-invisibility-condition.md)의 효과로 [투명](../../conditions/invisible.md) 상태를 잃었다.

## 습득 방법

클래스:

- 클래스 레벨 3: [바드](../../classes/bard.md), [소서러](../../classes/sorcerer.md), [위저드](../../classes/wizard.md)
- 클래스 레벨 8: [비전 괴도](../../classes/subclasses/arcane-trickster.md), [비술 기사](../../classes/subclasses/eldritch-knight.md)

아이템으로 부여:

- [바알의 암살자 두건](../../equipment/headwear/assassin-of-bhaal-cowl.md) (재충전: [짧은 휴식](../../core-rules/resting.md))

그 밖의 습득 방법:

- [2레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [투명체 감지 두루마리](https://bg3.wiki/wiki/Scroll_of_See_Invisibility)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- [위저드](../../classes/wizard.md)가 시전한 경우 이 주문은 계속 [준비](../spells.md)된 상태여야 한다. 시전자의 준비된 주문 목록에서 빼면 버프가 사라진다. [두루마리](https://bg3.wiki/wiki/Scroll_of_See_Invisibility)를 위저드의 주문책에 [필사](../../core-rules/transcribing-scrolls.md)하지 않고 직접 사용해 적용한 경우에는, 버프를 유지하기 위해 주문을 준비해 둘 필요가 없다.

## 버그

- 주문 레벨 5와 6으로 상위 시전할 때 [2레벨 주문 슬롯](../spells.md)을 잘못 소모한다.
