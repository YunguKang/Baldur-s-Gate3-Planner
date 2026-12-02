---
id: ice-storm
title_en: Ice Storm
title_ko: 얼음 폭풍
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-4
source_url: https://bg3.wiki/wiki/Ice_Storm
source_revision: 328618
source_lastmod: '2026-11-28T13:23:56Z'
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
- Sources of Bludgeoning damage
- Sources of Cold damage
uids:
- Target_IceStorm
properties:
  Cost: Action + Level 4 Spell Slot
  'Damage: 6~40': 2d8 Bludgeoning + 4d6 Cold
  Details:
  - 'DEX Save (On Save: Targets still take half damage.)'
  - 'Range: 18 m (60 ft)'
  - 'AoE: 6 m (20 ft) Radius'
  - 'Creates Area: Ice'
---

# 얼음 폭풍 (Ice Storm)

**얼음 폭풍**은 [4레벨 방출술 주문](../spells.md)이다. 주문시전자가 얼음 폭풍을 소환해 일정 범위를 강타할 수 있게 해 준다.

## 설명

우박과 얼음의 폭풍을 하늘에서 쏟아지게 하여 땅을 뒤덮고 범위 안의 모든 물체와 크리처를 강타해 [타격](../../core-rules/damage-types/bludgeoning.md) 및 [냉기](../../core-rules/damage-types/cold.md) 피해를 줍니다. 또한 2턴 동안 지속되는 [얼음](../../core-rules/surfaces/ice.md) 지면 효과를 만듭니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [4레벨 주문 슬롯](../spells.md)
- **피해: 6~40**: 2d8 [타격](../../core-rules/damage-types/bludgeoning.md)+ 4d6 [냉기](../../core-rules/damage-types/cold.md)
- **세부 정보**
  - [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) (내성 성공 시: 대상은 여전히 절반의 피해를 받는다.)
  - 사거리: 18 m (60 ft)
  - 효과 범위: 6 m (20 ft) 반경
  - 범위 생성: 얼음

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 이 주문을 더 높은 레벨로 시전하면 4레벨을 넘는 주문 슬롯 레벨마다 1d8 [타격](../../core-rules/damage-types/bludgeoning.md) 피해를 추가로 준다.

## 기술 정보

UID

`Target_IceStorm`

주문 플래그

[CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 범위: 얼음

**[얼음](../../core-rules/surfaces/ice.md)**지속 시간: 2턴효과 범위: 6 m (20 ft) 반경 험지 - [이동 속도](../../core-rules/resources.md)가 절반이 되고 크리처가 넘어짐 상태가 될 수 있다. 유형: [지면 효과](../../core-rules/areas.md) 상태: 넘어짐 **[넘어짐](../../conditions/prone.md)**지속 시간: 1턴[민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md)) • 이동하거나 [행동](../../core-rules/resources.md), [추가 행동](../../core-rules/resources.md), [반응](../../core-rules/resources.md)을 할 수 없고, [근력](../../core-rules/abilities/strength.md)과 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)에 [불리점](../../core-rules/advantage.md)을 받는다.<br>• 넘어짐 상태인 크리처에 대한 공격은 그 크리처로부터 3 m (10 ft) 이내에서 하면 [이점](../../core-rules/advantage.md)을 얻는다.<br>• 넘어짐 상태인 크리처는 일어서는 데 [이동 속도](../../core-rules/resources.md)의 절반을 써야 한다.<br>• 넘어짐 상태가 되면 [집중](../../core-rules/concentration.md)이 즉시 끝난다.<br>• 크리처가 자신의 턴에 넘어짐 상태가 되면 그 턴은 즉시 끝난다. 상태: 험지 **[험지](../../conditions/difficult-terrain.md)**지속 시간: 지면 효과 위에 있는 동안 • [이동 속도](../../core-rules/resources.md)가 절반이 된다.

## 습득 방법

클래스:

- 클래스 레벨 7: [드루이드](../../classes/druid.md), [소서러](../../classes/sorcerer.md), [위저드](../../classes/wizard.md), [폭풍 권역](../../classes/subclasses/tempest-domain.md) (권역 주문), [땅의 회합](../../classes/subclasses/circle-of-the-land.md) (극지)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

아이템으로 부여:

- [마코헤시키르](../../equipment/weapons/markoheshkir.md) (재충전: [짧은 휴식](../../core-rules/resting.md))

그 밖의 습득 방법:

- [4레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [얼음 폭풍 두루마리](https://bg3.wiki/wiki/Scroll_of_Ice_Storm)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 얼음 폭풍의 주문 영창은 **Tremē**로, *"떨어라/흔들려라!"*라는 뜻의 라틴어 명령형이다.
