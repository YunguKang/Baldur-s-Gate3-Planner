---
id: entangle
title_en: Entangle
title_ko: 얽힘
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Entangle
source_revision: 418246
source_lastmod: '2026-11-28T13:23:15Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Conjuration spells
- Strength saving throws
- Actions
- Bugs
uids:
- Target_Entangle
properties:
  Cost: Action + Level 1 Spell Slot
  Details:
  - STR Save (Spell save DC)
  - 'Range: 18 m (60 ft)'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Creates Area: Twisting Vines'
  - Concentration
---

# 얽힘 (Entangle)

> 우드 워드가 사용하는 버전은 [얽힘 (우드 워드)](https://bg3.wiki/wiki/Entangle_(Wood_Woad)) 문서를 참고.

**얽힘**은 [1레벨 소환술 주문](../spells.md)이다. 주문시전자는 마법의 덩굴을 불러내 사거리 내의 범위를 험지로 바꿀 수 있다. 이 범위 안에 서 있는 크리처는 [얽힘](../../conditions/entangled.md) 상태가 될 수 있으며 절반의 속도로 이동한다.

## 설명

땅에서 덩굴이 돋아나 그곳을 [험지](../../conditions/difficult-terrain.md)로 바꾸고, 안에 있는 크리처를 [얽힘](../../conditions/entangled.md) 상태로 만들 수 있습니다.

얽힘 상태인 크리처는 이동할 수 없습니다. 아군이 돕기 행동을 사용해 덩굴을 뜯어내려 시도할 수 있습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))
  - 사거리: 18 m (60 ft)
  - 효과 범위: 3 m (10 ft) 반경
  - 범위 생성: 휘감는 덩굴
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 효과는 없다.

## 기술 정보

UID

`Target_Entangle`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 범위: 휘감는 덩굴

**[휘감는 덩굴](https://bg3.wiki/wiki/Twisting_Vines)**지속 시간: 10턴효과 범위: 3 m (10 ft) 반경 험지 - 이동 속도가 절반이 되며 크리처가 얽힘 상태가 될 수 있다. 얽힘 상태인 크리처는 이동할 수 없다. 유형: [지면 효과](../../core-rules/areas.md) 상태: 얽힘 **[얽힘](../../conditions/entangled.md)**지속 시간: 1턴[근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md)) • 이동할 수 없다.<br>• 이 크리처에 대한 [명중 굴림](../../core-rules/attacks.md)은 [이점](../../core-rules/advantage.md)을 받고, 이 크리처의 명중 굴림과 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)은 [불리점](../../core-rules/advantage.md)을 받는다. 상태: 험지: 덩굴 **[험지: 덩굴](../../conditions/difficult-terrain-vines.md)**지속 시간: 지면 효과 위에 있는 동안 • [이동 속도](../../core-rules/resources.md)가 절반이 된다.

## 습득 방법

클래스:

- 클래스 레벨 1: [드루이드](../../classes/druid.md)
- 클래스 레벨 6: [전승 학파](../../classes/subclasses/college-of-lore.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

재주로 부여: [마법 입문자: 드루이드](../../features/passive/magic-initiate-druid.md)

사용하는 크리처: [하버드 윌로비 (자연의 복수)](https://bg3.wiki/wiki/Harvard_Willoughby_(Nature's_Vengeance))

## 비고

- 이 주문이 시전될 때 캐릭터가 [얽힘](../../conditions/entangled.md) 상태가 되면, 그 상태는 해당 캐릭터의 다음 턴이 끝날 때까지 유지된다. 얽힘은 *전투* 턴이 끝날 때 지속 시간이 줄어들기 때문이다. 반면 [기름칠](../../core-rules/surfaces/grease-surface.md)로 인한 [넘어짐](../../conditions/prone.md)이나 [거미줄](../../core-rules/surfaces/web-surface.md)로 인한 [거미줄에 걸림](../../conditions/enwebbed.md)은 캐릭터가 *자신의* 다음 턴에 이동하는 것을 막지 않는다 (이동 중에 이 상태에 다시 걸리지 않는 한).
- 동등한 주문인 [신앙수호자의 덩굴](faithwardens-vines.md)을 [창백한 참나무](../../equipment/weapons/pale-oak.md)가 제공한다.

## 버그

- 얽힘은 `TargetConditions`가 `not Grounded()`로 되어 있어, `Grounded` 속성이 있는 크리처([사신의 경직](../../features/passive/reapers-rigidity.md)이 있는 [케더릭 쏜](../../creatures/ketheric-thorm.md) 등)를 대상으로 지정할 수 없다. 이 제한에도 불구하고 얽힘은 `Grounded` 속성이 있는 크리처에게 (기능상 차이 없이) 실제로 영향을 *주며*, 그런 크리처를 효과 범위 원 안에 넣어 간접적으로 겨냥하면 시전할 수 있다.
