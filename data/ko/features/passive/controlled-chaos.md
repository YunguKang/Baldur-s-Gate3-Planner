---
id: controlled-chaos
title_en: Controlled Chaos
title_ko: 통제된 혼돈
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/passive
source_url: https://bg3.wiki/wiki/Controlled_Chaos
source_revision: 439504
source_lastmod: '2026-11-28T13:22:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Class features
- Passive features
uids:
- ControlledChaos
- Interrupt_ControlledChaos
---

# 통제된 혼돈 (Controlled Chaos)

**통제된 혼돈**은 [야생 마법 소서러](../../classes/subclasses/wild-magic-sorcerer-subclass.md)의 지속 효과 특성/반응으로, 적 주문시전자가 [주문](../../spells/spells.md)을 시전한 뒤 야생 마법 효과를 발동시킨다.

## 설명

요동치는 당신의 마법 근처에서 주문을 시전하는 적은 야생 마법 격동을 겪을 수 있습니다.

## 기술 정보

UID

`ControlledChaos`

## 반응: 통제된 혼돈

통제된 혼돈 (반응)

근처의 주문시전자에게 [야생 마법 격동](wild-magic-passive-feature.md)을 일으킵니다.

- 묻기
- UID `Interrupt_ControlledChaos`

## 습득 방법

클래스:

- 클래스 레벨 11: [야생 마법 (소서러 하위 클래스)](../../classes/subclasses/wild-magic-sorcerer-subclass.md)

## 비고

- 설명이 시사하는 것과 달리 이 반응에는 사거리 제한이 없다.
- 이 반응으로 발동하는 격동은 주로 해로운 효과로 이루어진 더 짧은 목록에서 선택된다.

| 효과 | 최소 레벨 | 통제된 혼돈 | 설명 |
|---|---|---|---|
| [행동 연쇄](../actions/wild-magic-action-surge.md) | 1 | ✓ | 이번 턴에 행동을 하나 더 얻습니다. |
| [흐려짐](../actions/wild-magic-blur.md) | 1 |  | 9 m (30 ft) 이내의 모든 크리처가 [흐려짐](../../conditions/blurred.md) 상태가 됩니다. |
| [연소](../actions/wild-magic-burning.md) | 2 | ✓ | 6 m (20 ft) 이내의 모든 크리처와 아이템에 불이 붙어 턴마다 1d6의 [화염](../../core-rules/damage-types/fire.md) 피해를 받습니다. |
| [캠비온](../actions/wild-magic-cambion.md) | 10 | ✓ | 구층지옥의 불타는 중심부에서 캠비온을 소환합니다. 캠비온은 모두에게 적대적입니다. |
| [고양이와 개](../actions/wild-magic-cats-and-dogs.md) | 2 | ✓ | 9 m (30 ft) 이내의 모든 크리처가 무작위로 고양이나 개로 변합니다. |
| [무기 마법 부여](../actions/wild-magic-enchant-weapons.md) | 1 |  | 6 m (20 ft) 이내에 있는 모든 크리처의 무기에 마법을 부여합니다. 그들의 다음 공격은 [치명타](../../core-rules/critical-hit.md)가 되고 추가로 1d4의 [역장](../../core-rules/damage-types/force.md) 피해를 줍니다. |
| [확대/축소](../actions/wild-magic-enlarge-reduce.md) | 2 |  | 9 m (30 ft) 이내의 모든 크리처가 무작위로 [확대](../../conditions/enlarged.md)되거나 [축소](../../conditions/reduced.md)됩니다. |
| [얽힘](../actions/wild-magic-entangle.md) | 2 | ✓ | 자신 주위에 덩굴 지면 효과를 만들어 크리처를 느리게 하고, [휘감김](../../conditions/ensnared.md) 상태로 만들 수도 있습니다. |
| [폭발적 치유](../actions/wild-magic-explosive-healing.md) | 1 |  | 주문으로 대상을 명중시키면 3 m (10 ft) 이내의 모든 크리처를 사용한 [주문 슬롯](../../spells/spells.md) 레벨당 1d4 [생명력](../../core-rules/hit-points.md)만큼 치유합니다. |
| [비행](../actions/wild-magic-flight.md) | 2 |  | 턴이 끝날 때까지 [비행](../actions/fly-class-action.md)할 수 있습니다. |
| [안개](../actions/wild-magic-fog.md) | 1 | ✓ | 자신 주위에 안개 구름을 만듭니다. 안에 있는 크리처는 [심하게 가려짐](../../conditions/heavily-obscured.md) 및 [실명](../../conditions/blinded.md) 상태가 됩니다. |
| [변이](../actions/wild-magic-polymorph.md) | 2 | ✓ | 야수로 변합니다. |
| [탄성 구체](../actions/wild-magic-resilient-sphere.md) | 2 | ✓ | 비전의 구체로 자신을 감쌉니다. 구체 밖에서 오는 공격이나 효과로 피해를 받지 않으며, 구체 밖의 어떤 것에도 피해를 줄 수 없습니다. [이동 속도](../../core-rules/resources.md)가 절반이 됩니다. |
| [방패](../actions/wild-magic-shield.md) | 2 |  | [방어력](../../core-rules/armour-class.md)이 5 증가하고 [마법 화살](../../spells/level-1/magic-missile.md)의 효과에 면역이 됩니다 |
| [감속](../actions/wild-magic-slow.md) | 2 | ✓ | [감속](../../conditions/slowed.md) 상태가 됩니다. |
| [마술 점수](../actions/wild-magic-sorcery-points.md) | 2 |  | 다음 턴이 끝날 때까지, 시전하는 주문마다 그 [주문 슬롯](../../spells/spells.md) 레벨만큼 마술 점수를 회복합니다. |
| [동물과 대화](../actions/wild-magic-speak-with-animals.md) | 2 |  | 야수의 말을 이해하고 야수와 의사소통하는 능력을 얻습니다. |
| [가시 성장](../actions/wild-magic-spike-growth.md) | 2 | ✓ | 자신 주위의 땅을 단단한 가시로 바꿉니다. 가시 위를 걷는 크리처는 1.5 m (5 ft) 이동할 때마다 2d4의 [관통](../../core-rules/damage-types/piercing.md) 피해를 받습니다. |
| [메핏 소환](../actions/wild-magic-summon-mephit.md) | 1 | ✓ | 적대적인 메핏을 소환합니다. |
| [위치 교환](../actions/wild-magic-swap.md) | 1 |  | 주문이나 [소마법](../../spells/lists/list-of-cantrips.md)을 시전할 때마다 대상과 위치를 바꿉니다. |
| [염동력](../actions/wild-magic-telekinesis.md) | 2 |  | 턴이 끝날 때까지 정신력으로 물체와 크리처를 들어 올려 던질 수 있습니다. |
| [순간이동](../actions/wild-magic-teleport-sorcerer.md) | 1 |  | 다음 턴이 끝날 때까지 추가 행동으로 최대 9 m (30 ft)까지 순간이동할 수 있습니다 |
| [턴 마법](../actions/wild-magic-turn-magic.md) | 2 |  | 턴이 시작될 때마다 새로운 무작위 마법 효과를 발동합니다. |
