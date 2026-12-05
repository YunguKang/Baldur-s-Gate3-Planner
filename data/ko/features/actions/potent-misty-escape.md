---
id: potent-misty-escape
title_en: Potent Misty Escape
title_ko: 강력한 안개 탈출
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Potent_Misty_Escape
source_revision: 421925
source_lastmod: '2026-11-28T13:28:04Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Bugs
uids:
- Shout_LOW_MistyEscape_Vampire_Cazador_Tactician
properties:
  Cost: Bonus Action
  Details:
  - 'Range: Self'
  - 'Recharge: Per turn'
  - 'Duration: 1 turn'
---

# 강력한 안개 탈출 (Potent Misty Escape)

> 이 문서는 카사도르 자르가 전술가 난이도에서 사용하는 행동에 관한 것이다. 균형 난이도에서 사용하는 버전은 [안개 탈출 (카사도르 자르)](misty-escape-cazador-szarr.md) 문서를 참고. 다른 용법은 [안개 탈출 (동음이의)](../../disambiguation/misty-escape-disambiguation.md) 문서를 참고.

**강력한 안개 탈출**은 [카사도르 자르](../../creatures/cazador-szarr.md)가 [전술가](../../core-rules/difficulty.md) 난이도에서만 사용할 수 있는 클래스 행동이다. 그는 비마법 물리 피해에 면역이고 마법 피해에 저항을 가진 구름으로 변신할 수 있다. 안개 형상인 동안 카사도르는 [에테르체](../passive/ethereal.md)이며 근처의 적을 실명시키고 사령 피해를 줄 수 있다.

## 설명

초소형 안개 구름으로 변신한다. 구름은 떨어지지 않으며 작은 틈을 통과할 수 있다. 피해를 주기가 매우 어렵다. 구름에서 4 m (13 ft) 내에 있는 적은 카사도르의 턴이 시작될 때 [실명](../../conditions/blinded.md)될 수 있고 3d6 [사령](../../core-rules/damage-types/necrotic.md) 피해를 받는다.

구름은 건강, 민첩, 근력 [내성 굴림](../../core-rules/saving-throws.md)에 [이점](../../core-rules/advantage.md)을 가진다.

변신한 동안에는 공격하거나 주문을 시전하거나 말할 수 없다.

## 속성

- **비용**: [추가 행동](../../core-rules/resources.md)
- **세부 정보**
  - 사거리: 자신
  - 재충전: 턴마다
  - 지속 시간: 1턴

## 기술 정보

UID

`Shout_LOW_MistyEscape_Vampire_Cazador_Tactician`

주문 플래그

[IgnoreSilence](../../spells/technical/ignoresilence-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## 상태: 강력한 안개 형상

**[강력한 안개 형상](../../conditions/potent-mist-form.md)**

지속 시간: 1턴

- 안개 구름으로 변신해 모든 비마법 피해에 면역이고 마법 피해에 저항을 가진다.
- 자신의 턴이 시작될 때 4 m (13 ft) 내의 적을 [실명](../../conditions/blinded.md)시킬 수 있고 3d6 [사령](../../core-rules/damage-types/necrotic.md) 피해를 준다.
- [반응](../../core-rules/resources.md)을 사용할 수 없다.
- 이 상태는 햇빛에 의해 제거된다.

### 크리처: 기체 형상 (크리처)

| [근력](../../core-rules/abilities/strength.md) **10** | [민첩](../../core-rules/abilities/dexterity.md) **10** | [건강](../../core-rules/abilities/constitution.md) **10** |
|---|---|---|
| 방어력 | 방어력 | 10 |
| 크기 | 크기 | 초소형 |

- **[기체 형상 해제](dismiss-gaseous-form.md)**: 기체 형상을 해제하고 원래 모습으로 돌아간다.

- **[비행](fly-class-action.md) (이동 속도 (절반 비용))**: 목표 위치로 날아간다

- **[에테르체](../passive/ethereal.md)**: 영향을 받은 개체는 실체가 없어 [밀쳐짐](shove.md)이나 [투척](throw.md)의 대상이 되지 않으며, [임기응변 근접 무기](improvised-melee-weapon.md)로 쓰일 수도 없다

## 습득 방법

사용하는 크리처: [카사도르 자르](../../creatures/cazador-szarr.md)

## 비고

- 카사도르는 다음과 같은 동안에는 이 능력을 사용할 수 없다:
  - 사용할 수 있는 행동 포인트가 남아 있을 때
  - [태양광](../../spells/level-3/daylight.md)이나 [라센더의 빛](../passive/lathanders-light.md)에서 나오는 햇빛 안에 있을 때
  - [사악한 군주](../../conditions/sinister-lord.md)로 승천했을 때
- 이 능력은 패치 6에서 추가되었다.

## 버그

- 설명과 달리, [독기 안개 오라](../../conditions/miasmic-mists-aura.md)의 영향을 받는 크리처는 이를 막을 내성 굴림이 없어 항상 [실명](../../conditions/blinded.md)된다.
