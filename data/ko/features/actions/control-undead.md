---
id: control-undead
title_en: Control Undead
title_ko: 언데드 조종
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Control_Undead
source_revision: 440604
source_lastmod: '2026-11-28T13:23:27Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Wisdom saving throws
- Actions
- Channel Oath actions
uids:
- Target_ControlUndead
properties:
  Cost: Action + Channel Oath Charge
  Details:
  - WIS Save (Spell save DC)
  - 'Range: 6 m (20 ft)'
---

# 언데드 조종 (Control Undead)

**언데드 조종**은 [맹세파기자](../../classes/subclasses/oathbreaker.md) 팔라딘의 길을 택한 이들이 쓸 수 있는 [맹세 변환](../other/channel-oath-charge.md) 행동이다. 이 능력으로 맹세파기자 팔라딘은 언데드를 조종할 수 있다.

## 설명

맹세의 힘으로 [언데드](../../races/undead.md) 크리처를 조종합니다. 언데드는 당신을 따라다니며 당신의 적을 공격합니다.

대상의 레벨이 당신의 레벨보다 낮아야 합니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [맹세 변환 충전](../other/channel-oath-charge.md)
- **세부 정보**
  - [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))
  - 사거리: 6 m (20 ft)

## 기술 정보

UID

`Target_ControlUndead`

## 상태: 조종됨

**[조종됨](../../conditions/controlled.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

[지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- 이 [언데드](../../races/undead.md)는 [팔라딘](../../classes/paladin.md)의 조종을 받고 있다. 팔라딘을 따라다니며 팔라딘의 적을 공격한다.

## 상태: 언데드 조종 중

**[언데드 조종 중](../../conditions/controlling-undead.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 이 팔라딘은 언데드 크리처를 조종하고 있다. 그 크리처는 팔라딘을 따라다니며 팔라딘의 적을 공격한다.

## 습득 방법

클래스:

- 클래스 레벨 3: [맹세파기자](../../classes/subclasses/oathbreaker.md)

## 비고

- 이름과 달리 언데드 조종으로 대상 크리처를 직접 조작할 수는 없다. 대상은 아군 NPC가 되어 시전자의 가장 가까운 적을 공격할 뿐이며, 근처에 적이 없으면 시전자를 따라다닌다.
- 팔라딘이 [쓰러짐](../../conditions/downed.md) 상태가 되면 대상에 대한 조종을 잃으며, 팔라딘이 회복해도 조종은 돌아오지 않는다.
- "살아 있고", [언데드](../../races/undead.md)이며, 시전자보다 레벨이 낮고, [언데드 조종 면역](../passive/immune-to-control-undead.md) 지속 효과가 없다면 일부 보스를 포함한 여러 언데드 크리처에게 쓸 수 있다.
- [그림자 저주](../../conditions/shadow-curse-condition.md)로 죽은 NPC는 한두 턴 뒤 [그림자 저주에 걸린 언데드](../../conditions/shadow-cursed-undead-condition.md)로 되살아나 언데드 유형을 얻으므로 언데드 조종의 대상이 될 수 있다. 흥미롭게도 이를 악용하면 특정 NPC를 다음 긴 휴식 전까지 일종의 "애완동물"처럼 붙잡아 둘 수 있다.
  - 언데드 조종의 효과를 받는 그림자 저주에 걸린 언데드 NPC는 소매치기에 성공할 때까지는 소매치기를 해도 적대적으로 변하지 않는다. 따라서 1막이나 2막의 어떤 [상인](https://bg3.wiki/wiki/Vendor)이든 죽인 뒤 [그림자 저주를 받은 땅](../../locations/shadow-cursed-lands.md)까지 들고 가거나 밀어서 옮기면 모든 장비를 공짜로 소매치기할 수 있다.
