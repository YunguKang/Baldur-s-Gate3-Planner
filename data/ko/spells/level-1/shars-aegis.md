---
id: shars-aegis
title_en: Shar's Aegis
title_ko: 샤의 보호막
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Shar's_Aegis
source_revision: 403492
source_lastmod: '2026-11-28T13:25:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Abjuration spells
- Bonus actions
- Bugs
uids:
- Shout_MAG_DarkJusticiarArmor_ShieldOfFaith
properties:
  Cost: Bonus Action
  Details:
  - 'Range: Self'
  - 'Recharge: Long rest'
  - Concentration
---

# 샤의 보호막 (Shar's Aegis)

**샤의 보호막**은 [1레벨 방호술 주문](../spells.md)이다. 주문시전자가 [샤](../../creatures/shar.md)의 보호로 자신을 감싸 [방어력](../../core-rules/armour-class.md)에 보너스를 얻고, 받는 피해를 줄이며, 모든 공격자에게 [사령](../../core-rules/damage-types/necrotic.md) 피해를 줄 수 있게 해 준다.*[참고: 버그]*

## 설명

반짝이는 마법의 장으로 자신을 감싸 [방어력](../../core-rules/armour-class.md)을 2 올립니다.

갑옷을 벗으면 주문이 끝납니다.

## 속성

- **비용**: [추가 행동](../../core-rules/resources.md)
- **세부 정보**
  - 사거리: 자신
  - 재충전: [긴 휴식](../../core-rules/resting.md)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이득은 없다.

## 기술 정보

UID

`Shout_MAG_DarkJusticiarArmor_ShieldOfFaith`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 신앙의 방패

**[신앙의 방패](../../conditions/shield-of-faith-condition.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- [방어력](../../core-rules/armour-class.md)에 +2 보너스를 받는다.

## 상태: 샤 신도의 응보

**[샤 신도의 응보](https://bg3.wiki/wiki/Sharran_Retribution_(condition))**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- [신앙의 방패](../../conditions/shield-of-faith-condition.md)가 모든 피해를 2 줄이고 공격자에게 1d4 [사령](../../core-rules/damage-types/necrotic.md) 피해를 되돌려 준다.

## 습득 방법

아이템으로 부여:

- [어둠의 심판관 반판금 갑옷 (희귀)](../../equipment/armour/dark-justiciar-half-plate-rare.md) (재충전: [긴 휴식](../../core-rules/resting.md))
- [어둠의 심판관 반판금 갑옷 (매우 희귀)](../../equipment/armour/dark-justiciar-half-plate-very-rare.md) (재충전: [긴 휴식](../../core-rules/resting.md))

## 버그

- 이 상태는 [매우 희귀 버전](../../equipment/armour/dark-justiciar-half-plate-very-rare.md)의 [샤의 보호](../../features/passive/shars-protection.md) 항목에만 적혀 있지만, 이 주문은 어느 어둠의 심판관 반판금 갑옷으로 시전하든 항상 [샤 신도의 응보](https://bg3.wiki/wiki/Sharran_Retribution_(condition))를 부여한다. 다만 [희귀 버전](../../equipment/armour/dark-justiciar-half-plate-rare.md)으로 부여된 경우 이 상태는 피해를 줄이기만 하고 피해를 주는 효과는 없다.
