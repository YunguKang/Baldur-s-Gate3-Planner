---
id: true-strike
title_en: True Strike
title_ko: 정밀 타격
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-0
source_url: https://bg3.wiki/wiki/True_Strike
source_revision: 425926
source_lastmod: '2026-11-28T13:21:52Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Cantrips
- Divination spells
- Actions
- Bugs
- Spells that can be cast while silenced
uids:
- Target_TrueStrike
properties:
  Cost: Action
  Details:
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# 정밀 타격 (True Strike)

**정밀 타격**은 [소마법 (예지술)](../spells.md)이다. 시전자가 대상에 대한 다음 명중 굴림에 이점을 얻는다.

## 설명

다음 [명중 굴림](../../core-rules/attacks.md)에 [이점](../../core-rules/advantage.md)을 얻는다.

이 주문은 [침묵](../../conditions/silenced.md) 상태에서도 시전할 수 있다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **세부 정보**
  - 사거리: 18 m (60 ft)
  - [집중](../../core-rules/concentration.md)

## 기술 정보

UID

`Target_TrueStrike`

주문 플래그

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 정밀 타격

**[정밀 타격](../../conditions/true-strike-condition.md)**

지속 시간: 2턴

- 주문시전자는 이 크리처에 대한 [명중 굴림](../../core-rules/attacks.md)에 [이점](../../core-rules/advantage.md)을 얻는다.

## 습득 방법

클래스:

- 클래스 레벨 1: [바드](../../classes/bard.md), [소서러](../../classes/sorcerer.md), [워락](../../classes/warlock.md), [위저드](../../classes/wizard.md)
- 클래스 레벨 3: [비전 궁수](../../classes/subclasses/arcane-archer.md), [비전 괴도](../../classes/subclasses/arcane-trickster.md), [비술 기사](../../classes/subclasses/eldritch-knight.md)

종족:

- 캐릭터 레벨 1: [하이 엘프](../../races/elf.md), [하이 하프엘프](../../races/half-elf.md)

(*캐릭터 레벨*은 멀티클래스 캐릭터의 모든 클래스 레벨을 합한 값이다.)

재주로 부여: [마법 입문자: 바드](../../features/passive/magic-initiate-bard.md), [마법 입문자: 소서러](../../features/passive/magic-initiate-sorcerer.md), [마법 입문자: 워락](../../features/passive/magic-initiate-warlock.md), [마법 입문자: 위저드](../../features/passive/magic-initiate-wizard.md)

그 밖의 습득 방법:

- [마법사 파괴자](../../features/passive/mage-breaker.md) (레인저 클래스 특성)
- [위저드](../../classes/wizard.md)가 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있는 두루마리는 없다.

## 비고

- 정밀 타격의 설명은 문구가 특히 혼란스러운 편이라 오해하기 쉽다. 구체적으로는 다음과 같다.
  - 영향을 받은 대상에 대한 다음 공격에 [이점](../../core-rules/advantage.md)을 얻는 것은 이 주문의 시전자뿐이며, 아군은 얻지 못한다.
  - 상태가 적용된 뒤 첫 번째 명중 굴림만 이점을 얻는다. 그 직후 결과와 관계없이 상태가 제거된다.
  - 지속 시간은 2턴이지만 상태가 적용된 턴도 포함된다. 많은 주문이 그렇지만 여기서는 특히 중요하다.
- 정밀 타격은 기회비용 때문에 쓸 만하다고 평가되는 일이 드물다. 한 번의 명중 확률을 높이려고 [행동](../../core-rules/resources.md) 하나를 통째로 써야 하기 때문이다. 두 번 공격하는 쪽이 더 효과적인 경우가 많다.
  - 예를 들어 명중 확률이 50%일 때 정밀 타격은 그 한 번의 공격을 75%로 올려 주지만, 일반 공격 두 번은 한 번만 명중할 확률이 50%, *둘 다* 명중할 확률이 25%다. 첫 공격으로 적이 제거되면 캐릭터는 다음 턴의 행동을 다른 데 쓸 수 있다.
- *다만* 정밀 타격은 "공격적"인 것으로 취급되지 않으므로, 전투 직전에 시전하면 전투 중에 행동을 쓰지 않고도 효과를 얻을 수 있어 기회비용이 사라진다.
- [암습](../../features/actions/sneak-attack-melee.md)을 하려는 [비전 괴도](../../classes/subclasses/arcane-trickster.md)에게도 한정적인 쓰임새가 있다. 암습을 위해 협공해 줄 아군이 없고 명중 굴림에 이점을 얻을 다른 방법([교활한 행동: 숨기](../../features/actions/cunning-action-hide.md) 등)도 *없다면*, 행동을 정밀 타격에 써서 보조 손 암습을 가능하게 하는 것이 효율적이라고 볼 수 있다.
- 정밀 타격은 [집중](../../core-rules/concentration.md) 주문이 필요할 때도 쓸 수 있다. 예를 들어 [생명의 도관](../../features/passive/vital-conduit.md)이나 [집중 폭발](../../features/illithid-powers/concentrated-blast.md)을 발동하거나, 플레이어의 주문 집중을 깨려는 적의 공격을 유도하는 용도다.

## 버그

- 설명에는 표시되지 않지만, 정밀 타격은 [침묵](../../conditions/silenced.md) 상태에서도 시전할 수 있다.
