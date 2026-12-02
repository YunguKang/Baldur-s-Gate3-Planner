---
id: cone-of-cold
title_en: Cone of Cold
title_ko: 냉기 원뿔
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-5
source_url: https://bg3.wiki/wiki/Cone_of_Cold
source_revision: 328400
source_lastmod: '2026-11-28T13:23:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 5 Spells
- Evocation spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Constitution saving throws
- Actions
- Sources of Cold damage
uids:
- Zone_ConeOfCold
properties:
  Cost: Action + Level 5 Spell Slot
  'Damage: 8~64': 8d8 Cold
  Details:
  - 'CON Save (On Save: Targets still take half damage.)'
  - 'Range: Self'
  - 'AoE: 9 m (30 ft) Cone'
  - 'Creates Area: Ice'
---

# 냉기 원뿔 (Cone of Cold)

**냉기 원뿔**은 [5레벨 방출술 주문](../spells.md)이다. 주문시전자가 앞쪽 영역에 얼음장 같은 공기를 내뿜어, 영향을 받은 크리처에게 피해를 주고 기존의 [물 지면 효과](../../core-rules/surfaces/water-surface.md)를 [얼음 지면 효과](../../core-rules/surfaces/ice.md)로 바꿀 수 있게 해 준다.

## 설명

서리와 차가운 공기, 응축된 눈 결정의 돌풍이 손에서 터져 나오게 합니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [5레벨 주문 슬롯](../spells.md)
- **피해: 8~64**: 8d8 [냉기](../../core-rules/damage-types/cold.md)
- **세부 정보**
  - [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) (내성 성공 시: 대상은 여전히 절반의 피해를 받는다.)
  - 사거리: 자신
  - 효과 범위: 9 m (30 ft) 원뿔
  - 범위 생성: 얼음

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 5레벨을 넘는 주문 슬롯 레벨마다 피해가 1d8 [냉기](../../core-rules/damage-types/cold.md)만큼 증가한다.

## 기술 정보

UID

`Zone_ConeOfCold`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 범위: 얼음

**[얼음](../../core-rules/surfaces/ice.md)**효과 범위: 9 m (30 ft) 원뿔 험지 - [이동 속도](../../core-rules/resources.md)가 절반이 되고 크리처가 넘어질 수 있다. 유형: [지면 효과](../../core-rules/areas.md) 상태: 넘어짐 **[넘어짐](../../conditions/prone.md)**지속 시간: 1턴[민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md)) • 이동하거나 [행동](../../core-rules/resources.md), [추가 행동](../../core-rules/resources.md), [반응](../../core-rules/resources.md)을 할 수 없고, [근력](../../core-rules/abilities/strength.md) 및 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)에 [불리점](../../core-rules/advantage.md)을 받는다.<br>• 넘어짐 상태인 크리처에 대한 공격은 크리처로부터 3 m (10 ft) 이내에서 하면 [이점](../../core-rules/advantage.md)을 얻는다.<br>• 넘어짐 상태인 크리처가 일어나려면 [이동 속도](../../core-rules/resources.md)의 절반을 써야 한다.<br>• 넘어지면 [집중](../../core-rules/concentration.md)이 즉시 끝난다.<br>• 크리처가 자기 턴에 넘어지면 그 턴은 즉시 끝난다. 상태: 험지 **[험지](../../conditions/difficult-terrain.md)**지속 시간: 지면 효과 위에 있는 동안 • [이동 속도](../../core-rules/resources.md) 절반

## 습득 방법

클래스:

- 클래스 레벨 9: [소서러](../../classes/sorcerer.md), [위저드](../../classes/wizard.md), [악마](../../classes/subclasses/the-fiend.md), [헥스블레이드](../../classes/subclasses/the-hexblade.md), [땅의 회합](../../classes/subclasses/circle-of-the-land.md) (극지)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

아이템으로 부여:

- [마코헤시키르](../../equipment/weapons/markoheshkir.md) (재충전: [짧은 휴식](../../core-rules/resting.md))

그 밖의 습득 방법:

- [5레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [냉기 원뿔 두루마리](https://bg3.wiki/wiki/Scroll_of_Cone_of_Cold)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.
