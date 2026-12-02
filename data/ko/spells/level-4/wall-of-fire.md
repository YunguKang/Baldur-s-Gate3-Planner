---
id: wall-of-fire
title_en: Wall of Fire
title_ko: 화염 벽
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-4
source_url: https://bg3.wiki/wiki/Wall_of_Fire
source_revision: 381307
source_lastmod: '2026-11-28T13:23:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Evocation spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Dexterity saving throws
- Actions
- Sources of Fire damage
- Bugs
uids:
- Wall_WallOfFire
properties:
  Cost: Action + Level 4 Spell Slot
  'Damage: 5~40': 5d8 Fire
  Details:
  - 'DEX Save (On Save: Targets still take half damage.)'
  - 'Range: 18 m (60 ft)'
  - 'Creates Area: Wall of Fire'
  - Concentration
---

# 화염 벽 (Wall of Fire)

**화염 벽**은 [4레벨 방출술 주문](../spells.md)이다. 주문시전자는 길게 뻗은 불의 장벽을 만들어 범위 안의 모든 것에 피해를 줄 수 있다.

## 설명

타오르는 화염 벽을 만들어, 감히 가까이 선 자를 누구든 [연소](../../conditions/burning.md)시킵니다. 범위 안으로 들어오거나 범위 안에서 턴을 마치는 모든 것에 [화염](../../core-rules/damage-types/fire.md) 피해를 줍니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [4레벨 주문 슬롯](../spells.md)
- **피해: 5~40**: 5d8 [화염](../../core-rules/damage-types/fire.md)
- **세부 정보**
  - [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) (내성 성공 시: 대상은 여전히 절반의 피해를 받는다.)
  - 사거리: 18 m (60 ft)
  - 범위 생성: 화염 벽
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 이 주문을 더 높은 레벨로 시전하면 4레벨을 넘는 주문 슬롯 레벨마다 1d8 [화염](../../core-rules/damage-types/fire.md) 피해를 추가로 준다.

## 기술 정보

UID

`Wall_WallOfFire`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 범위: 화염 벽

**[화염 벽](https://bg3.wiki/wiki/Wall_of_Fire_(area))**지속 시간: 10턴효과 범위: 36 m (120 ft) 직선 유형: [소환됨](../../core-rules/areas.md) 상태: 화염 벽 **[화염 벽](https://bg3.wiki/wiki/Wall_of_Fire_(condition))**[민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md)) • 3 m (10 ft) 이내의 모두에게 5d8 [화염](../../core-rules/damage-types/fire.md) 피해를 주는 타오르는 화염 벽. 상태: 연소 **[연소](../../conditions/burning.md)**지속 시간: 지면 효과 위에 있는 동안 • 턴마다 1d4 [화염](../../core-rules/damage-types/fire.md) 피해를 받는다.

## 습득 방법

클래스:

- 클래스 레벨 7: [드루이드](../../classes/druid.md), [소서러](../../classes/sorcerer.md), [위저드](../../classes/wizard.md), [빛 권역](../../classes/subclasses/light-domain.md) (권역 주문), [악마](../../classes/subclasses/the-fiend.md), [땅의 회합](../../classes/subclasses/circle-of-the-land.md) (사막)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

아이템으로 부여:

- [마코헤시키르](../../equipment/weapons/markoheshkir.md) (재충전: [짧은 휴식](../../core-rules/resting.md))

다른 습득 방법:

- [4레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [화염 벽 두루마리](https://bg3.wiki/wiki/Scroll_of_Wall_of_Fire)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 이 주문은 처음 지정한 지점에서 두 번째로 지정한 지점까지, 최대 36 m (120 ft) 길이의 벽을 만든다. 벽의 폭은 3 m (10 ft)이다.
- 은신을 깨지 않는다.
- 화염 벽의 주문 영창은 **Ira Et Dolor**이며, 라틴어로 *"분노와 고통"*이라는 뜻이다.

## 버그

- 벽 안에서 턴을 마칠 때 받는 피해에 대한 주문 내성 난이도는 10으로 고정되어 있다.
- 상위 시전 설명은 화염 피해를 언급하지 않고, 주문이 "레벨당 추가로 1d8"을 준다고만 적혀 있다.
- 10턴 뒤 벽의 지속 시간이 끝나도 집중이 깨지지 않아, [기이한 도관 반지](../../equipment/rings/strange-conduit-ring.md)에 쓸 수 있는 영구적인 집중 원천이 된다.
- 화염 벽은 실제로는 2 m (7 ft) 이내의 크리처에게 피해를 준다.
