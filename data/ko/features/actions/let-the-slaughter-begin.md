---
id: let-the-slaughter-begin
title_en: Let the Slaughter Begin
title_ko: 학살을 시작하라
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Let_the_Slaughter_Begin
source_revision: 448644
source_lastmod: '2026-11-24T18:56:04Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Actions
- Bugs
- Slayer actions
properties:
  Cost: Action
  Details:
  - CON Save (Spell save DC)
  - 'Range: Self'
  - 'AoE: 12 m (40 ft) Radius'
  - 'Targets: All enemies in range'
---

# 학살을 시작하라 (Let the Slaughter Begin)

**학살을 시작하라**는 [학살자](../../creatures/slayer.md)가 쓸 수 있는 특수 클래스 행동으로, 근처 크리처에게 낙인을 찍어 멍해지게 한다. 표식이 찍힌 크리처를 죽이면 학살자는 [방어력](../../core-rules/armour-class.md)에 중첩되는 보너스를 얻는다.

## 설명

근처 크리처에게 불길한 표식을 찍어, 그들의 죽음으로 자신이 더 죽이기 어려운 존재가 되게 합니다.

표식이 찍힌 대상은 [멍해짐](../../conditions/dazed.md) 상태가 되며, 이들이 죽으면 [방어력](../../core-rules/armour-class.md)에 +1 보너스를 얻습니다.*[참고: 버그]*

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **세부 정보**
  - [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))
  - 사거리: 자신
  - 효과 범위: 12 m (40 ft) 반경
  - 대상: 사거리 내의 모든 적

## 상태: 바알의 살인 표식

**[바알의 살인 표식](../../conditions/bhaals-murderous-mark.md)**

지속 시간: 4턴

- 영향받은 개체가 죽으면 학살자가 [방어력](../../core-rules/armour-class.md)에 +1 보너스를 얻습니다.

## 상태: 멍해짐

**[멍해짐](../../conditions/dazed.md)**

지속 시간: 1턴

- [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md)에 [불리점](../../core-rules/advantage.md)을 받고, [반응](../../core-rules/resources.md)을 할 수 없으며, [방어력](../../core-rules/armour-class.md)에 더해지는 [민첩](../../core-rules/abilities/dexterity.md) 보너스를 잃습니다.
- 아군이 이 크리처를 [돕기](help.md)로 도우면 제거됩니다.

## 상태: 바알의 은혜

**[바알의 은혜](../../conditions/bhaals-boon.md)**

지속 시간: 1턴

- 바알이 영향받은 개체의 살인 재능을 기뻐하며, 표식이 찍힌 대상을 죽일 때마다 [방어력](../../core-rules/armour-class.md)에 +1 보너스를 부여합니다.
- 학살자가 공격을 피할 때마다 이 방어력 보너스가 1씩 사라집니다.*[[참고: 버그](../../conditions/bhaals-boon.md)]*

## 습득 방법

사용하는 크리처: [학살자](../../creatures/slayer.md)

## 비고

- 사거리 내의 아군은 [표식](../../conditions/bhaals-murderous-mark.md)이 찍히지만 [멍해짐](../../conditions/dazed.md) 상태가 되지는 않는다.

## 버그

- 학살자 행동의 [주문 내성 난이도](../../core-rules/dice-rolls.md)는 마지막으로 *첫* 레벨을 올린 클래스의 [주문 시전 능력치](../../spells/spells.md)를 쓰되, 능력치는 학살자의 것을 쓴다. 학살자는 정신 능력치가 낮아서 난이도가 매우 낮아진다. 구체적으로 파이터, 로그, 위저드, 클레릭, 드루이드, 몽크, 레인저는 학살자 형상에서 지능이나 지혜에 따른 주문 시전 수정치가 +0이고, 바바리안, 바드, 팔라딘, 소서러, 워락은 학살자 형상에서 매력에 따른 주문 시전 수정치가 -1이다.

- 표식이 찍힌 대상을 죽여 얻는 [바알의 은혜](../../conditions/bhaals-boon.md) 중첩은 의도보다 훨씬 많은 상황에서 사라진다. 중첩이 대개 추가되자마자 제거되므로 이 상태의 중첩을 쌓기는 사실상 불가능하다.
  - 종류와 관계없이 어떤 상태든 학살자에게서 제거될 때마다 중첩 수가 줄어든다. 많은 특성에는 자주 적용되고 제거되는 숨겨진 기술적 상태가 얽혀 있다. 특히 [추가 공격](../passive/extra-attack.md)으로 하는 모든 공격은 추가 공격을 추적하는 숨겨진 기술적 상태를 적용하고 제거한다. 그 결과 공격하는 것만으로도 중첩이 줄어들며, 첫 중첩을 얻은 직후에 줄어드는 일이 많다.
