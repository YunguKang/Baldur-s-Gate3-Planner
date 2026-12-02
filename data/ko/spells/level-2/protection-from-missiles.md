---
id: protection-from-missiles
title_en: Protection from Missiles
title_ko: 투사체로부터의 보호
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-2
source_url: https://bg3.wiki/wiki/Protection_from_Missiles
source_revision: 349056
source_lastmod: '2026-11-28T13:27:42Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Abjuration spells
- Actions
- Bugs
uids:
- Shout_MAG_FlamingFist_BattleWizardGauntlet_ProtectionFromMissiles
properties:
  Cost: Action
  Details:
  - 'Range: Self'
  - 'Recharge: Short rest'
  - Concentration
---

# 투사체로부터의 보호 (Protection from Missiles)

**투사체로부터의 보호**는 [2레벨 방호술 주문](../spells.md)이다. 최대 10턴 동안 원거리 무기 공격으로부터 시전자를 보호한다.

## 설명

반사 신경을 증폭해 날아오는 투사체에 더 잘 대처합니다. 자신을 대상으로 한 [원거리 무기 공격](../../features/actions/ranged-attack.md)은 [불리점](../../core-rules/advantage.md)을 받고, 그 피해는 절반이 됩니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **세부 정보**
  - 사거리: 자신
  - 재충전: [짧은 휴식](../../core-rules/resting.md)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이득은 없다.

## 기술 정보

UID

`Shout_MAG_FlamingFist_BattleWizardGauntlet_ProtectionFromMissiles`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 불씨 튀는 반사 신경

**[불씨 튀는 반사 신경](https://bg3.wiki/wiki/Cindersnap_Reflexes)**

지속 시간: 10턴

- 이 개체를 대상으로 한 [원거리 무기 공격](../../features/actions/ranged-attack.md)은 [불리점](../../core-rules/advantage.md)을 받고 그 피해는 절반이 된다.

## 습득 방법

아이템으로 부여:

- [압델의 믿음직한 방패](https://bg3.wiki/wiki/Abdel's_Trusted_Shield) (재충전: [짧은 휴식](../../core-rules/resting.md))
- [불씨 튀는 장갑](https://bg3.wiki/wiki/Cindersnap_Gloves) (재충전: [짧은 휴식](../../core-rules/resting.md))

## 비고

- 이 피해 감소는 [저항](../../core-rules/resistances.md)과는 별개이며, 여러 효과가 차례로(곱연산으로) 적용되는 방식으로 중첩된다. 즉 각 효과는 앞선 효과의 결과를 다시 수정한다. 예를 들어 투사체로부터의 보호와 [관통](../../core-rules/damage-types/piercing.md) 저항이 함께 있으면 화살은 4분의 1의 피해를 준다. 저항끼리는 서로 중첩되지 않으므로 보통은 이런 피해 감소가 불가능하다.

## 버그

- [불씨 튀는 반사 신경](https://bg3.wiki/wiki/Cindersnap_Reflexes)의 게임 내 툴팁에는 대상이 다음 원거리 공격 하나로부터만 보호된다고 잘못 적혀 있다. 주문이 유지되는 동안에는 모든 원거리 공격으로부터 보호된다.
  - 보조 손 [핸드 크로스보우](../../equipment/other/hand-crossbows.md)의 공격은 투사체로부터의 보호의 영향을 받지 *않는다*.
