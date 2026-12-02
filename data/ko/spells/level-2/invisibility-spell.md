---
id: invisibility-spell
title_en: Invisibility (spell)
title_ko: 투명 (주문)
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-2
source_url: https://bg3.wiki/wiki/Invisibility_(spell)
source_revision: 445143
source_lastmod: '2026-11-28T13:21:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Illusion spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Actions
uids:
- Target_Invisibility
properties:
  Cost: Action + Level 2 Spell Slot
  Details:
  - 'Melee: 1.5 m (5 ft)'
  - Concentration
---

# 투명 (주문) (Invisibility (spell))

> 참고: [투명 (동음이의)](../../disambiguation/invisibility-disambiguation.md)

**투명**은 [2레벨 환영술 주문](../spells.md)이다. 주문시전자가 자신과 다른 크리처를 육안에 보이지 않는 [투명](../../conditions/invisible.md) 상태로 만들 수 있게 해 준다.

## 설명

크리처에 접촉하여 [투명](../../conditions/invisible.md) 상태로 만듭니다. 대상에 대한 공격은 [불리점](../../core-rules/advantage.md)을 받습니다. 대상은 [이점](../../core-rules/advantage.md)을 얻고 공격합니다.

투명 상태인 개체가 공격하거나, 다른 주문을 시전하거나, 물체와 상호작용하거나, 행동 또는 추가 행동을 하거나, 피해를 받으면 [투명](../../conditions/invisible.md)이 일찍 끝납니다.*[참고 사항 참조]*

크리처가 공격하거나 주문을 시전하면 상태가 일찍 끝납니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [2레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - 근접: 1.5 m (5 ft)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 2레벨을 넘는 주문 슬롯 레벨마다 대상 하나에게 추가로 영향을 준다.

## 기술 정보

UID

`Target_Invisibility`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), UnavailableInDialogs

## 상태: 투명

**[투명](../../conditions/invisible.md)**

지속 시간: 10턴

- [명중 굴림](../../core-rules/attacks.md)에 [이점](../../core-rules/advantage.md)을 얻고, 적의 명중 굴림에 [불리점](../../core-rules/advantage.md)을 준다.

투명 상태인 개체가 공격하거나, 다른 주문을 시전하거나, 물체와 상호작용하거나, 행동 또는 추가 행동을 하거나, 피해를 받으면 투명이 일찍 끝난다.

## 습득 방법

클래스:

- 클래스 레벨 3: [바드](../../classes/bard.md), [소서러](../../classes/sorcerer.md), [워락](../../classes/warlock.md), [위저드](../../classes/wizard.md), [땅의 회합](../../classes/subclasses/circle-of-the-land.md) (초원)
- 클래스 레벨 7: [비전 괴도](../../classes/subclasses/arcane-trickster.md)
- 클래스 레벨 8: [비술 기사](../../classes/subclasses/eldritch-knight.md)

아이템으로 부여:

- [변화하는 육체의 반지](../../equipment/rings/shifting-corpus-ring.md) (재충전: [긴 휴식](../../core-rules/resting.md))
- [칼라두란 스무스핸즈의 주물](../../equipment/rings/fetish-of-callarduran-smoothhands.md) (재충전: [긴 휴식](../../core-rules/resting.md))

그 밖의 습득 방법:

- [2레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [투명 두루마리](https://bg3.wiki/wiki/Scroll_of_Invisibility)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- [투명](https://bg3.wiki/wiki/Invisible_(spell_flag)) 주문 플래그가 있는 행동은 투명을 깨뜨리지 않고 안전하게 수행할 수 있다. 여기에는 다음이 포함된다.
  - [질주](../../features/actions/dash.md)와 [도약](../../features/actions/jump.md) 같은 여러 이동 행동.
  - 물약을 포함한 특정 아이템 사용.
  - 아무것도 넣거나 빼지 않고 대부분의 보관함을 여는 것.
  - [하급 환영](../level-0/minor-illusion.md) 같은 특정 주문 시전.
- [젖음](../../conditions/wet.md) 상태가 되면 투명이 풀린다.
- [두에르가](../../races/dwarf.md)는 캐릭터 레벨 5에 이 주문의 [소마법](../level-0/invisibility-duergar.md) 버전을 얻는다.
- 투명에는 주문 영창이 두 가지 있다. 하나는 **Evanesco**로 라틴어로 *"나는 사라진다"*라는 뜻이고, 다른 하나는 **Invisiblis**로 라틴어로 *"투명"*이라는 뜻이다.
