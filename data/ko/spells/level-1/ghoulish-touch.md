---
id: ghoulish-touch
title_en: Ghoulish Touch
title_ko: 구울의 손길
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Ghoulish_Touch
source_revision: 344229
source_lastmod: '2026-11-28T13:27:13Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Level 1 Spells
- Necromancy spells
- Actions
- Sources of Necrotic damage
- Bugs
uids:
- Target_MAG_Myrkulites_GhoulTouch
properties:
  Cost: Action
  'Damage: 2~12': 2d6 Necrotic
  Details:
  - Attack Roll
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Long rest'
---

# 구울의 손길 (Ghoulish Touch)

**구울의 손길**은 [1레벨 사령술 주문](../spells.md)이다. 이 주문은 [고귀한 골수의 반지](../../equipment/rings/ring-of-exalted-marrow.md)로만 부여된다. 사용자가 대상을 공격해 [마비](../../conditions/paralysed.md)시킬 수도 있게 해 준다.

## 설명

치명적인 발톱을 휘둘러 대상을 [마비](../../conditions/paralysed.md)시킬 수 있습니다.

엘프와 언데드는 이 공격으로 마비되지 않습니다.*[참고: 버그]*

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **피해: 2~12**: 2d6 [사령](../../core-rules/damage-types/necrotic.md)
- **세부 정보**
  - [명중 굴림](../../core-rules/attacks.md)
  - 근접: 1.5 m (5 ft)
  - 재충전: [긴 휴식](../../core-rules/resting.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이득은 없다.

## 기술 정보

UID

`Target_MAG_Myrkulites_GhoulTouch`

주문 플래그

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 마비

**[마비](../../conditions/paralysed.md)**

지속 시간: 2턴

[건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) ([난이도](../../core-rules/dice-rolls.md) 13)

- 영향받은 개체는 이동하거나 [행동](../../core-rules/resources.md), [추가 행동](../../core-rules/resources.md), [반응](../../core-rules/resources.md)을 할 수 없다.
- 공격자가 3 m (10 ft) 안에 있으면 이 개체에 대한 공격은 항상 [치명타](../../core-rules/critical-hit.md)가 된다.
- 이 개체에 대한 명중 굴림은 [이점](../../core-rules/advantage.md)을 얻는다.
- 영향받은 개체는 모든 [근력](../../core-rules/abilities/strength.md) 및 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)에 자동으로 실패한다.

## 습득 방법

아이템으로 부여:

- [고귀한 골수의 반지](../../equipment/rings/ring-of-exalted-marrow.md) (재충전: [긴 휴식](../../core-rules/resting.md))

## 버그

- 툴팁과 달리 엘프와 언데드도 마비될 수 있다.
