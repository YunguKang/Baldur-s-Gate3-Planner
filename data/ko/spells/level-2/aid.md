---
id: aid
title_en: Aid
title_ko: 원조
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-2
source_url: https://bg3.wiki/wiki/Aid
source_revision: 405266
source_lastmod: '2026-11-28T13:23:15Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 2 Spells
- Abjuration spells
- Spells that gain benefits at higher levels
- Actions
uids:
- Shout_Aid
properties:
  Cost: Action + Level 2 Spell Slot
  Details:
  - 'Range: Self'
  - 'AoE: 9 m (30 ft) Radius'
---

# 원조 (Aid)

**원조**는 [2레벨 방호술 주문](../spells.md)이다. 주문시전자가 아군과 자신을 치유하고 결의로 북돋운다. 영향을 받는 크리처는 주문이 지속되는 동안 최대 [생명력](../../core-rules/hit-points.md)이 증가한다.

## 설명

아군에게 강인함과 결의를 불어넣어 치유하고 최대 [생명력](../../core-rules/hit-points.md)을 늘린다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [2레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - 사거리: 자신
  - 효과 범위: 반경 9 m (30 ft)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 이 주문을 더 높은 레벨로 시전하면 2레벨을 넘는 주문 슬롯 레벨마다 대상의 최대 생명력이 [생명력](../../core-rules/hit-points.md) 5만큼 추가로 증가한다.

## 기술 정보

UID

`Shout_Aid`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 원조

**[원조](../../conditions/aid-condition.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 최대 생명력이 [생명력](../../core-rules/hit-points.md) 5만큼 증가한다.
- 2를 넘는 [주문 슬롯 레벨](../spells.md)을 사용할 때마다 최대 생명력이 [생명력](../../core-rules/hit-points.md) 5만큼 더 증가한다.

## 습득 방법

클래스:

- 클래스 레벨 3: [클레릭](../../classes/cleric.md), [생명 권역](../../classes/subclasses/life-domain.md) (권역 주문)
- 클래스 레벨 5: [팔라딘](../../classes/paladin.md)

그 밖의 습득 방법:

- [위저드](../../classes/wizard.md)는 [원조 두루마리](https://bg3.wiki/wiki/Scroll_of_Aid)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 *없다*.

## 비고

- 쓰러진 아군은 전투에 복귀하며 생명력을 1 추가로 회복한다.
- [원조](../../conditions/aid-condition.md) 상태는 시전자가 파티에서 빠져도 유지된다.
  - 또한 원조는 [긴 휴식](../../core-rules/resting.md) 전까지 지속되므로, 야영지에 있는 동료나 [용병](../../core-rules/hirelings.md)이 활성 파티에 들어갈 인원에게 출발 전에 상위 시전한 이 주문을 걸어 줄 수 있다. 야영지의 시전자 근처에 파티를 모으면(동료가 자기 천막으로 돌아가지 않도록 [변장](../level-1/disguise-self.md)을 사용한다) 활성 파티원 모두가 자신의 고레벨 주문 슬롯을 쓰지 않고 최대치의 생명력 보너스를 받을 수 있다.
- 이 주문으로 늘어나는 최대 생명력은 [임시 생명력](../../core-rules/hit-points.md)과 다르다. 구체적으로, 이 생명력은 일반적인 치유로 다시 채울 수 있지만 임시 생명력은 그럴 수 없다. 원조는 임시 생명력의 원천 하나와 중첩될 *수 있지만*, 임시 생명력의 원천끼리는 서로 중첩될 수 *없다*.
  - 나아가 이 주문의 최대 생명력 보너스는 [영웅들의 연회](../level-6/heroes-feast.md)처럼 별개의 다른 원천에서 오는 보너스와 중첩된다.
- 아이템이 부여하는 다른 버전:
  - [칼리드의 선물](../../equipment/amulets/khalids-gift.md)의 [칼리드의 선물: 원조](../level-3/khalids-gift-aid.md). 3레벨 원조와 동등하다 (재충전: [긴 휴식](../../core-rules/resting.md))
  - [헌신의 방패](https://bg3.wiki/wiki/Shield_of_Devotion)의 [헌신의 방패: 원조](https://bg3.wiki/wiki/Shield_of_Devotion:_Aid). 3레벨 원조와 동등하다 (재충전: [긴 휴식](../../core-rules/resting.md))
  - [절대자의 부적](../../equipment/amulets/absolutes-talisman.md)의 [절대자의 부적: 원조](absolutes-talisman-aid.md). 2레벨 원조와 동등하다 (재충전: [긴 휴식](../../core-rules/resting.md))
- 아이템으로 부여된 경우에는 착용자에게만 영향을 준다.
- 플레이어 캐릭터가 쓸 수 있는 치유 주문 가운데 [언데드](../../lists/list-of-creature-types.md)와 [구조물](../../lists/list-of-creature-types.md)에게 영향을 주는 유일한 주문이다.
- [팔라딘](../../classes/paladin.md)이나 [클레릭](../../classes/cleric.md)(생명 권역 제외)이 시전한 경우 이 주문은 계속 [준비](../spells.md)되어 있어야 한다. 시전자의 준비된 주문에서 원조를 빼면 시전자가 원조를 걸어 준 모든 파티원에게서 버프가 제거되고, 최대 생명력이 원래 수치로 돌아간다. [두루마리](https://bg3.wiki/wiki/Scroll_of_Aid)로 건 경우에는 버프를 유지하려고 이 주문을 준비해 둘 필요가 없다.
- 원조를 여러 번 시전해도 중첩되지 않으며, 가장 최근에 시전한 것이 우선한다.
- 툴팁에는 이 주문이 시전자와 아군을 치유한다고 적혀 있지만, 대상의 생명력이 0이 아닌 한 [생명의 사도](../../features/passive/disciple-of-life.md)나 [연고의 반지](../../equipment/rings/ring-of-salving.md)처럼 치유를 강화하거나 치유와 상호작용하는 아이템 및 클래스 특성의 혜택을 받지도, 그것들을 발동시키지도 않는다.
- 원조의 영창은 **Vita Excolatur**(*"생명이 고양된다"*)와 **Dum Vita Est Spes Est**(*"생명이 있는 곳에 희망이 있다"*)이다.
