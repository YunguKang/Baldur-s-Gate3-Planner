---
id: longstrider
title_en: Longstrider
title_ko: 성큼걸음
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Longstrider
source_revision: 404045
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 1 Spells
- Transmutation spells
- Ritual spells
- Spells that gain benefits at higher levels
- Actions
uids:
- Target_Longstrider
properties:
  Cost: Action + Level 1 Spell Slot
  Details:
  - 'Melee: 1.5 m (5 ft)'
  - Ritual
---

# 성큼걸음 (Longstrider)

**성큼걸음**은 [1레벨 변환술 주문](../spells.md)이다. 주문시전자가 크리처를 한 턴에 더 멀리 이동할 수 있게 만들어 준다.

## 설명

크리처의 [이동 속도](../../core-rules/resources.md)를 3 m (10 ft) 늘립니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - 근접: 1.5 m (5 ft)
  - [의식](../spells.md)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 1레벨을 넘는 주문 슬롯 레벨마다 대상 하나에게 추가로 영향을 준다.

## 기술 정보

UID

`Target_Longstrider`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 성큼걸음

**[성큼걸음](../../conditions/longstrider-condition.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 크리처의 [이동 속도](../../core-rules/resources.md)를 3 m (10 ft) 늘린다.

## 습득 방법

클래스:

- 클래스 레벨 1: [바드](../../classes/bard.md), [드루이드](../../classes/druid.md), [위저드](../../classes/wizard.md)
- 클래스 레벨 2: [레인저](../../classes/ranger.md)
- 클래스 레벨 3: [비전 괴도](../../classes/subclasses/arcane-trickster.md), [비술 기사](../../classes/subclasses/eldritch-knight.md)

특성으로 부여:

- [마법 입문자: 바드](../../features/passive/magic-initiate-bard.md)
- [마법 입문자: 드루이드](../../features/passive/magic-initiate-druid.md)
- [마법 입문자: 위저드](../../features/passive/magic-initiate-wizard.md)
- [의식 시전자: 무료 주문](../../features/passive/ritual-caster-free-spells.md)

아이템으로 부여:

- [암흑기사의 각반](../../equipment/footwear/blackguards-greaves.md)
- [끈기의 장화](../../equipment/footwear/boots-of-persistence.md)

그 밖의 습득 방법:

- [위저드](../../classes/wizard.md)가 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있는 두루마리는 없다. [성큼걸음 두루마리](https://bg3.wiki/wiki/Scroll_of_Longstrider)는 서드파티 도구 없이는 얻을 수 없다.

## 비고

- 의식 주문이므로 전투 밖에서는 비용 없이 시전할 수 있고, 주문을 받은 모든 대상에게 (현재 파티에 없더라도) 죽거나 [긴 휴식](../../core-rules/resting.md)을 할 때까지 유지된다. 따라서 파티에 이 주문을 시전할 수 있는 캐릭터가 있다면 모든 파티원에게 항상 걸어 두는 것이 좋다.
  - [드루이드](../../classes/druid.md)나 [위저드](../../classes/wizard.md)가 시전했다면, 시전한 파티원이 이 주문을 계속 [준비](../spells.md)해 두어야 한다. 시전자의 준비된 주문 목록에서 빼면 시전자가 걸어 준 모든 파티원에게서 강화 효과가 즉시 사라진다.
- 발더스 게이트 3에서 상위 시전 효과가 있는 유일한 의식 주문이다. 전투 밖에서 이 주문을 의식으로 시전할 때 더 높은 레벨의 주문 슬롯을 선택할 수 있지만, 한 번의 시전으로 여러 대상에게 효과를 적용하는 것이 전부다.
- 성큼걸음의 주문 영창은 *"서둘러라!"*라는 뜻의 라틴어 명령형 **Properō**, 라틴어로 *"빠른"*을 뜻하는 **Citium**, *"더 빠르게"*를 뜻하는 **Ocior**이다.
