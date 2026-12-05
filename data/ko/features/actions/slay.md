---
id: slay
title_en: Slay
title_ko: 학살
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Slay
source_revision: 449323
source_lastmod: '2026-11-28T13:27:35Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Slashing damage
- Bugs
- Slayer actions
uids:
- Target_Slam_Slayer
properties:
  Cost: Action
  'Damage: 4~24 + modifiers': 4d6 + Strength modifier Slashing
  Details:
  - Melee Unarmed Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# 학살 (Slay)

**학살**은 [학살자](../../creatures/slayer.md)가 쓸 수 있는 기본 공격이다. 강력한 비무장 참격 공격으로, [출혈](../../conditions/bleeding.md) 또는 [넘어짐](../../conditions/prone.md) 상태인 대상에게 특수 효과를 낸다. 학살자가 하는 [기회 공격](../passive/opportunity-attack.md)도 모두 이 공격으로 이루어진다.

## 설명

악의에 찬 발톱으로 대상의 몸을 할큅니다.

대상이 [출혈](../../conditions/bleeding.md) 상태라면 [전염 중독: 1단계](../../conditions/contagion-poisoned-stage-1-flesh-rot.md)에 걸립니다.

대상이 [넘어짐](../../conditions/prone.md) 상태라면 공격이 [치명타](../../core-rules/critical-hit.md)가 됩니다.

대상이 출혈 상태이면서 넘어짐 상태라면 공격이 치명타가 되고 대상이 [살점 부패에 걸림](../../conditions/stricken-with-flesh-rot.md) 상태가 될 수 있습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **피해: 4~24 + 수정치**: 4d6 + [근력 수정치](../../core-rules/abilities/strength.md) [참격](../../core-rules/damage-types/slashing.md)
- **세부 정보**
  - 근접 비무장 [명중 굴림](../../core-rules/attacks.md)
  - 근접: 1.5 m (5 ft)

## 상위 레벨에서

레벨 10에서 피해가 6d6 + [근력 수정치](../../core-rules/abilities/strength.md) [참격](../../core-rules/damage-types/slashing.md)으로 늘어난다.

## 기술 정보

UID

`Target_Slam_Slayer`

주문 플래그

DisableBlood, [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## 상태: 전염 중독: 1단계 (살점 부패)

**[전염 중독: 1단계](../../conditions/contagion-poisoned-stage-1-flesh-rot.md)**

지속 시간: 3턴

- [명중 굴림](../../core-rules/attacks.md)과 [판정](../../core-rules/abilities.md)에 [불리점](../../core-rules/advantage.md)을 받는다.
- 매 턴 [내성 굴림](../../core-rules/saving-throws.md)에 성공해야 하며, 실패하면 독의 단계가 진행된다. 3번 성공하면 회복한다. 3번 실패하면 시전된 [전염](../../spells/level-5/contagion.md) 주문의 변형에 해당하는 질병에 걸린다.

## 상태: 살점 부패에 걸림

**[살점 부패에 걸림](../../conditions/stricken-with-flesh-rot.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

[근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- 악취 나는 제 살가죽 속에서 썩어 가는 영향받은 개체는 [매력](../../core-rules/abilities/charisma.md) [판정](../../core-rules/abilities.md)에 [불리점](../../core-rules/advantage.md)을 받고 모든 피해에 [취약](../../core-rules/damage.md)해진다.

## 습득 방법

사용하는 크리처: [학살자](../../creatures/slayer.md)

## 비고

- 더 강한 효과인 [살점 부패에 걸림](../../conditions/stricken-with-flesh-rot.md)에는 내성 굴림이 있지만, [전염 중독: 1단계](../../conditions/contagion-poisoned-stage-1-flesh-rot.md)에는 없다.

## 버그

- 학살자의 행동에 쓰이는 [주문 내성 난이도](../../core-rules/dice-rolls.md)는 마지막으로 *첫* 레벨을 올린 클래스의 [주문 시전 능력치](../../spells/spells.md)를 쓰되, 수치는 학살자의 능력치를 쓴다. 학살자는 정신 능력치가 낮아서 난이도가 매우 낮아진다. 구체적으로 파이터, 로그, 위저드, 클레릭, 드루이드, 몽크, 레인저는 학살자 형상에서 지능 또는 지혜에 따른 주문 시전 수정치가 +0이고, 바바리안, 바드, 팔라딘, 소서러, 워락은 학살자 형상에서 매력에 따른 주문 시전 수정치가 -1이다.

- 대상이 출혈 상태도 넘어짐 상태도 아니어도 [살점 부패에 걸림](../../conditions/stricken-with-flesh-rot.md)에 대한 내성 굴림은 이루어지지만, 아무 결과도 생기지 않는다.
  - 대상이 실패하면, [전설적 저항](../../conditions/legendary-resistance.md) 충전이 남아 있는 경우 하나를 낭비한다.
  - 반응 처리 과정의 버그 때문에, 대상이 [행운 비틀기](../passive/bend-luck-passive-feature.md), [흉한 우주의 징조: 내성 굴림](cosmic-omen-of-woe-saving-throw.md), [신랄한 말](../passive/cutting-words.md), 또는 [예지](../passive/portent.md) 반응으로 인해 이 내성 굴림에 실패하면 출혈 상태도 넘어짐 상태도 아닌데도 살점 부패에 걸림이 적용된다.
