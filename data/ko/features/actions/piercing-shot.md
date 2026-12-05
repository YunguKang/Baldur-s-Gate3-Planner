---
id: piercing-shot
title_en: Piercing Shot
title_ko: 관통 사격
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Piercing_Shot
source_revision: 421804
source_lastmod: '2026-11-28T13:23:48Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Constitution saving throws
- Actions which use weapon action DC
- Ranged weapon attacks
- Actions
- Bugs
uids:
- Projectile_PiercingShot
properties:
  Cost: Action
  Damage: Normal weapon damage
  Details:
  - Ranged Weapon Attack Roll
  - CON Save (Weapon action DC + 2)
  - 'Range: Normal weapon range'
  - 'Recharge: Short rest'
  - Must be proficient with weapon
---

# 관통 사격 (Piercing Shot)

> [비전 사격: 관통의 화살](arcane-shot-piercing-arrow.md)과 혼동하지 말 것

**관통 사격**은 [핸드 크로스보우](../../equipment/other/hand-crossbows.md), [헤비 크로스보우](../../equipment/other/heavy-crossbows.md), [라이트 크로스보우](../../equipment/other/light-crossbows.md)에 [숙련](../../core-rules/proficiency.md)되어 있고 이를 주 무기 손에 든 캐릭터가 사용할 수 있는 [무기 행동](https://bg3.wiki/wiki/Weapon_action)이다.

## 설명

일반 피해를 주고, 공격받을 때 추가 피해를 입게 하는 [벌어진 상처](../../conditions/gaping-wounds.md)를 입힐 수 있다.

[언데드](../../races/undead.md)와 [구조물](https://bg3.wiki/wiki/Constructs)은 벌어진 상처를 입지 않는다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **피해**: 일반 무기 피해
- **세부 정보**
  - 원거리 무기 [명중 굴림](../../core-rules/attacks.md)
  - [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) ([무기 행동 난이도](../../core-rules/dice-rolls.md) + 2)
  - 사거리: 일반 무기 사거리
  - 재충전: [짧은 휴식](../../core-rules/resting.md)
  - 무기에 [숙련](../../core-rules/proficiency.md)되어 있어야 한다

## 기술 정보

UID

`Projectile_PiercingShot`

주문 플래그

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), IsDefaultWeaponAction, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## 상태: 벌어진 상처

**[벌어진 상처](../../conditions/gaping-wounds.md)**

지속 시간: 2턴

[건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) ([무기 행동 난이도](../../core-rules/dice-rolls.md) + 2)

- 이 크리처에 대한 공격이 명중하면 2 [관통](../../core-rules/damage-types/piercing.md) 피해를 추가로 준다.
- 치유를 받으면 제거된다.

## 습득 방법

다음 무기 종류를 [숙련](../../core-rules/proficiency.md)된 상태로 들면 부여된다:

- [핸드 크로스보우](../../equipment/other/hand-crossbows.md)
- [헤비 크로스보우](../../equipment/other/heavy-crossbows.md)
- [라이트 크로스보우](../../equipment/other/light-crossbows.md)

## 비고

- 대상을 명중시키면 전투 기록에 내성 굴림이 두 번 표시되며, 공격자에게 [석궁 전문가: 상처 입히기](../passive/crossbow-expert-wounding.md)가 있는지에 따라 그중 하나만 의미가 있다.*[참고: 버그]*
  - 첫 번째 내성 굴림은 석궁 전문가: 상처 입히기가 *없을* 때만 의미가 있다. 실패한 대상은 2턴 동안 [벌어진 상처](../../conditions/gaping-wounds.md) 상태가 된다.
  - 두 번째 내성 굴림은 석궁 전문가: 상처 입히기가 *있을* 때만 의미가 있다. 실패한 대상은 4턴 동안 벌어진 상처 상태가 된다.

## 버그

- 반응 처리의 버그 때문에, 대상이 이 능력의 내성 굴림에 실패한 원인이 [행운 비틀기](bend-luck.md), [흉한 우주의 징조: 내성 굴림](cosmic-omen-of-woe-saving-throw.md), [신랄한 말](../passive/cutting-words.md), [예지](../passive/portent.md) 같은 반응이면 [석궁 전문가: 상처 입히기](../passive/crossbow-expert-wounding.md) 지속 효과에 따른 일반적인 제한이 무시되어 [벌어진 상처](../../conditions/gaping-wounds.md)를 적용할 기회가 두 번 생긴다.
  - 이 지속 효과가 없는 공격자의 경우, 반응으로 두 번째 내성 굴림을 실패시키면 4턴짜리 벌어진 상처 효과가 적용된다.
  - 이 지속 효과가 있는 공격자의 경우, 반응으로 첫 번째 내성 굴림을 실패시키면 2턴짜리 벌어진 상처 효과가 적용되며, 대상이 두 번째 내성 굴림에도 실패하면 4턴짜리 효과가 될 수 있다.
  - 내성 굴림을 바꿀지 묻는 창이 뜰 때, 그것이 첫 번째 내성 굴림인지 두 번째인지는 표시되지 않는다.
