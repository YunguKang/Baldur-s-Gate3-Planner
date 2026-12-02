---
id: mage-armour
title_en: Mage Armour
title_ko: 마법사의 갑옷
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Mage_Armour
source_revision: 444785
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 1 Spells
- Abjuration spells
- Spells that can be transcribed
- Actions
uids:
- Target_MageArmor
properties:
  Cost: Action + Level 1 Spell Slot
  Details: 'Melee: 1.5 m (5 ft)'
---

# 마법사의 갑옷 (Mage Armour)

**마법사의 갑옷**은 [1레벨 방호술 주문](../spells.md)이다. 주문시전자가 갑옷을 입지 않은 크리처(자신도 갑옷을 입지 않았다면 포함)를 마법 보호막으로 감싼다.

## 설명

갑옷을 입지 않은 크리처를 보호 마법의 힘으로 감싼다. 대상의 [방어력](../../core-rules/armour-class.md)이 13 + [민첩 수정치](../../core-rules/abilities/dexterity.md)로 증가한다.

이 효과는 [비무장 방어](https://bg3.wiki/wiki/Unarmoured_Defence)와 중첩되지 않는다.

대상은 [갑옷](../../equipment/armour/armour.md)을 입고 있지 않아야 한다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **세부 정보**: 근접: 1.5 m (5 ft)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Target_MageArmor`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 마법사의 갑옷

**[마법사의 갑옷](../../conditions/mage-armour-condition.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 기본 [방어력](../../core-rules/armour-class.md)이 13이 된다.

## 습득 방법

클래스:

- 클래스 레벨 1: [소서러](../../classes/sorcerer.md), [위저드](../../classes/wizard.md)
- 클래스 레벨 3: [비전 괴도](../../classes/subclasses/arcane-trickster.md), [비술 기사](../../classes/subclasses/eldritch-knight.md)

특성으로 부여:

- [마법 입문자: 소서러](../../features/passive/magic-initiate-sorcerer.md)
- [마법 입문자: 위저드](../../features/passive/magic-initiate-wizard.md)

아이템으로 부여:

- [달의 헌신 로브](../../equipment/armour/moon-devotion-robe.md)

그 밖의 습득 방법:

- 2레벨 이상에서 [섬뜩한 영창](../../features/other/eldritch-invocation.md) [그림자 갑옷](../../features/passive/armour-of-shadows.md)을 선택한 [워락](../../classes/warlock.md)에게도 부여된다. 이 버전의 주문은 시전자만 대상으로 하며 [주문 슬롯](../spells.md)을 소모하지 않는다.
- [위저드](../../classes/wizard.md)는 [마법사의 갑옷 두루마리](https://bg3.wiki/wiki/Scroll_of_Mage_Armour)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 이 버프는 시전자가 활성 파티에서 빠져도 유지되며, 나중에 다시 합류해도 마찬가지다.
  - [위저드](../../classes/wizard.md)가 시전한 경우, 시전한 파티원은 이 주문을 계속 [준비](../spells.md)해 두어야 한다. 시전자의 준비된 주문 목록에서 마법사의 갑옷을 빼면 시전자가 걸어 준 모든 파티원에게서 버프가 즉시 제거된다. 위저드의 주문책에 [필사](../../core-rules/transcribing-scrolls.md)하지 않고 [두루마리](https://bg3.wiki/wiki/Scroll_of_Mage_Armour)를 직접 사용해 건 경우에는 버프를 유지하려고 이 주문을 준비해 둘 필요가 없다.
- 마법사의 갑옷이 걸린 파티원이 갑옷을 장착하면 버프가 제거된다. 그 갑옷을 해제해도 마법사의 갑옷이 다시 적용되지는 않으며, 다시 시전해 주어야 한다.
- 일반적인 기본 [방어력](../../core-rules/armour-class.md)은 10 + [민첩 수정치](../../core-rules/abilities/dexterity.md)이며, 이 주문은 이를 13 + 민첩 수정치로 바꾼다.
  - 대상은 기본 방어력을 바꾸지 않는 다른 원천의 보너스를 여전히 받는다. 방어력 +1 [로브](../../equipment/armour/clothing.md), [방어의 팔보호대](../../equipment/handwear/bracers-of-defence.md), [신앙의 방패](../../conditions/shield-of-faith-condition.md) 등이 그 예다.
- [경갑](../../equipment/armour/armour.md), [평갑](../../equipment/armour/armour.md), [중갑](../../equipment/armour/armour.md)으로 표시된 [장갑](../../equipment/other/handwear.md)과 [투구](../../equipment/other/headwear.md)는 갑옷으로 취급되어 마법사의 갑옷이 작동하지 못하게 한다.
- 마법사의 갑옷은 [방패](../../equipment/other/shields-equipment.md)를 장착한 상태에서도 작동한다.
- [마법사의 갑옷](../../conditions/mage-armour-condition.md), [용의 탄력](../../features/passive/draconic-resilience.md), [비무장 방어 (바바리안)](../../features/passive/unarmoured-defence-barbarian.md), [비무장 방어 (몽크)](../../features/passive/unarmoured-defence-monk.md), [나무껍질 피부](../../conditions/barkskin-condition.md)는 모두 기본 방어력을 바꾸므로 서로 중첩되지 않는다.
  - 대상이 이 가운데 여러 개를 가지고 있으면 가장 높은 [방어력](../../core-rules/armour-class.md)을 주는 것 하나의 혜택만 받는다.
- 마법사의 갑옷은 변신하기 전에 갑옷을 장착하지 않았다면 [야생 변신](../../features/actions/wild-shape.md) 상태에서도 작동한다.
  - 이 효과는 기본 [방어력](../../core-rules/armour-class.md)이 13 미만인 형태에만 작동한다.
- 마법사의 갑옷은 [무갑 이동](../../features/passive/unarmoured-movement.md), [방벽이 되어라](../../features/passive/become-the-bulwark.md), [방어술](../../features/passive/defence.md) 같은 효과에서 갑옷을 입은 것으로 취급되지 않는다.
- 마법사의 갑옷의 영창은 **Mactē Virtutē**로, 라틴어로 *"위대한 덕으로"*라는 뜻이다.
