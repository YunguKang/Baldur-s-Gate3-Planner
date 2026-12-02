---
id: spike-growth
title_en: Spike Growth
title_ko: 가시 성장
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-2
source_url: https://bg3.wiki/wiki/Spike_Growth
source_revision: 404076
source_lastmod: '2026-11-28T13:23:15Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Transmutation spells
- Actions
- Sources of Piercing damage
- Bugs
uids:
- Target_SpikeGrowth
properties:
  Cost: Action + Level 2 Spell Slot
  'Damage: 2~8': 2d4 Piercing (Per 1.5 m (5 ft) moved)
  Details:
  - 'Range: 18 m (60 ft)'
  - 'Creates Area: Spikes'
  - Concentration
---

# 가시 성장 (Spike Growth)

**가시 성장**은 [2레벨 변환술 주문](../spells.md)이다. 주문시전자는 땅의 일정 범위를 위험한 가시 지형으로 바꿀 수 있다. 그 범위를 걸어서 지나가는 크리처는 속도가 절반이 되고 관통 피해를 받는다.

## 설명

땅의 일부를 단단한 가시로 바꿉니다. 가시 위를 걷는 크리처는 1.5 m (5 ft) 이동할 때마다 2d4 [관통](../../core-rules/damage-types/piercing.md) 피해를 받습니다.

가시는 [험지](../../conditions/difficult-terrain.md)이며, 크리처의 [이동 속도](../../core-rules/resources.md)를 절반으로 줄입니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [2레벨 주문 슬롯](../spells.md)
- **피해: 2~8**: 2d4 [관통](../../core-rules/damage-types/piercing.md) (1.5 m (5 ft) 이동할 때마다)
- **세부 정보**
  - 사거리: 18 m (60 ft)
  - 범위 생성: 가시
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 효과는 없다.

## 기술 정보

UID

`Target_SpikeGrowth`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 범위: 가시

**[가시](https://bg3.wiki/wiki/Spikes)**지속 시간: 100턴효과 범위: 6 m (20 ft) 반경 크리처가 가시 위에서 이동할 때마다 2d4 [관통](../../core-rules/damage-types/piercing.md) 피해를 준다. 유형: [지면 효과](../../core-rules/areas.md) 상태: 가시 성장 **[가시 성장](https://bg3.wiki/wiki/Spike_Growth_(condition))**지속 시간: 지면 효과 위에 있는 동안 • 가시 위에서 1.5 m (5 ft) 이동할 때마다 2d4 [관통](../../core-rules/damage-types/piercing.md) 피해를 받는다. 상태: 험지 **[험지](../../conditions/difficult-terrain.md)**지속 시간: 지면 효과 위에 있는 동안 • [이동 속도](../../core-rules/resources.md)가 절반이 된다

## 습득 방법

클래스:

- 클래스 레벨 3: [드루이드](../../classes/druid.md), [자연 권역](../../classes/subclasses/nature-domain.md) (권역 주문), [땅의 회합](../../classes/subclasses/circle-of-the-land.md) (극지 또는 산)
- 클래스 레벨 5: [레인저](../../classes/ranger.md)
- 클래스 레벨 6: [전승 학파](../../classes/subclasses/college-of-lore.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

다른 습득 방법:

- [위저드](../../classes/wizard.md)가 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있는 두루마리는 없다. [가시 성장 두루마리](https://bg3.wiki/wiki/Scroll_of_Spike_Growth)는 게임에서 완전히 삭제되었다.

## 비고

- 이 주문은 [집중](../../core-rules/concentration.md)이 필요하다. [사냥꾼의 표식](../level-1/hunters-mark.md) 같은 다른 [집중 주문](../../core-rules/concentration.md)을 시전하면 지면 효과가 사라진다.
- 이 주문의 피해는 [대지의 발걸음: 식물](../../features/passive/lands-stride-plants.md)로 무효화된다. 땅의 회합 드루이드, 야생의 심장 바바리안, 레인저는 각각 6레벨과 8레벨에 이 숨겨진 특성을 얻으면 가시 성장을 전혀 방해받지 않고 지나갈 수 있다.
  - [이동의 자유](../level-4/freedom-of-movement.md) 같은 다른 형태의 [험지](../../conditions/difficult-terrain.md) 면역은 온전한 이동을 허용하지만, 이 주문의 범위를 지나는 동안 받는 피해는 막지 못한다.

## 버그

- 이 주문의 4레벨 버전은 잘못해서 3레벨 주문 슬롯을 사용한다.
