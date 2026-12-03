---
id: lunar-bulwark
title_en: Lunar Bulwark
title_ko: 달의 보루
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Lunar_Bulwark
source_revision: 443014
source_lastmod: '2026-11-28T13:28:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 1 Spells
- Abjuration spells
- Actions
- Bugs
uids:
- Shout_MAG_Selunite_MageArmor
properties:
  Cost: Action
  Details:
  - 'Range: Self'
  - 'Recharge: Long rest'
---

# 달의 보루 (Lunar Bulwark)

**달의 보루**는 [1레벨 방호술 주문](../spells.md)이다. [달의 헌신 로브](../../equipment/armour/moon-devotion-robe.md)가 부여하며, 착용자가 긴 휴식마다 한 번 자신에게 [마법사의 갑옷](mage-armour.md)과 기능상 동등한 주문을 시전할 수 있게 해 준다.*[참고: 버그]*

## 설명

[셀루네](../../creatures/selune.md)의 보살피는 시선이 담긴 보호 마법으로 자신을 감쌉니다.

대상은 [갑옷](../../equipment/armour/armour.md)을 입고 있지 않아야 합니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **세부 정보**
  - 사거리: 자신
  - 재충전: [긴 휴식](../../core-rules/resting.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Shout_MAG_Selunite_MageArmor`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 마법사의 갑옷

**[마법사의 갑옷](../../conditions/mage-armour-condition.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 기본 [방어력](../../core-rules/armour-class.md)이 13이 된다.

## 습득 방법

아이템으로 부여:

- [달의 헌신 로브](../../equipment/armour/moon-devotion-robe.md)

## 비고

- 자세한 내용은 [마법사의 갑옷](mage-armour.md) 참조.

## 버그

- [셀루네의 보호](../../features/passive/selunes-protection.md)와 달의 보루는 둘 다 [달의 헌신 로브](../../equipment/armour/moon-devotion-robe.md)가 부여하는데도, 달의 보루로는 셀루네의 보호가 발동하지 않는다. 이 지속 효과의 광휘 피해가 작동하려면 착용자에게 일반 버전 [마법사의 갑옷](mage-armour.md)이 시전되어 있어야 한다.
