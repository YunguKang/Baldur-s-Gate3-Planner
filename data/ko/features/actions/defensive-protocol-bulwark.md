---
id: defensive-protocol-bulwark
title_en: 'Defensive Protocol: Bulwark'
title_ko: "방어 프로토콜: 방벽"
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Defensive_Protocol:_Bulwark
source_revision: 287331
source_lastmod: '2026-11-28T13:26:58Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
uids:
- Shout_SteelWatcher_Quadruped_ActivateBulwarkMode
- Shout_SteelWatcher_Quadruped_ActivateBulwarkMode2
properties:
  Details: 'Recharge: Twice per battle'
---

# 방어 프로토콜: 방벽 (Defensive Protocol: Bulwark)

**방어 프로토콜: 방벽**은 [강철 감시자 타이탄](../../creatures/steel-watcher-titan.md)이 큰 피해를 받았을 때 대응해 쓰는 자유 행동이다. 타이탄은 제자리에 고정된 방어 상태에 들어가며, 이 상태에서 강력한 [지옥불 미사일](hellfire-missiles.md)을 퍼부을 수 있다.

## 설명

몸을 웅크려 [불굴](../../conditions/unyielding-construct.md) 상태가 되고 자신을 [수리](../../conditions/repair-matrix.md)합니다. 웅크린 동안 [지옥불 미사일](hellfire-missiles.md)을 발사하고 전투원을 [격퇴](repelling-protocol.md)할 수 있습니다.

## 속성

- **세부 정보**: 재충전: 전투마다 두 번

## 기술 정보

UIDs

`Shout_SteelWatcher_Quadruped_ActivateBulwarkMode`

생명력이 75% 아래일 때 첫 번째 사용이 해금된다

`Shout_SteelWatcher_Quadruped_ActivateBulwarkMode2`

생명력이 50% 아래일 때 두 번째 사용이 해금된다

주문 플래그

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## 부여:

- [지옥불 미사일](hellfire-missiles.md)
- [격퇴 프로토콜](repelling-protocol.md)

## 상태: 방어 프로토콜: 방벽

**[방어 프로토콜: 방벽](../../conditions/defensive-protocol-bulwark-condition.md)**

지속 시간: 2턴

- 이 방어 상태인 동안 강철 감시자는 [불굴](../../conditions/unyielding-construct.md) 상태가 되며 [수리 매트릭스](../../conditions/repair-matrix.md), [지옥불 미사일](hellfire-missiles.md), [격퇴 프로토콜](repelling-protocol.md)을 사용할 수 있습니다.
- 또한 [임시 생명력](../../core-rules/hit-points.md) 75를 부여합니다.
- 강철 감시자가 이 임시 생명력을 잃으면 자동으로 [방벽 프로토콜 종료](terminate-bulwark-protocol.md)를 사용하고 이 상태를 잃습니다.
- [섬광실명탄](../../items/consumables/flashblinder.md)에 맞으면 강철 감시자는 이 상태를 잃습니다.

## 상태: 불굴의 구조물

**[불굴의 구조물](../../conditions/unyielding-construct.md)**

지속 시간: 2턴

- 피해를 15 이상 주는 공격만 이 강철 감시자에게 해를 입힐 수 있습니다.

## 상태: 수리 매트릭스

**[수리 매트릭스](../../conditions/repair-matrix.md)**

지속 시간: 2턴

- 자기 턴이 시작될 때 복구용 서보 장치가 이 강철 감시자의 [생명력](../../core-rules/hit-points.md)을 3d8 치유합니다.

## 습득 방법

사용하는 크리처: [강철 감시자 타이탄](../../creatures/steel-watcher-titan.md)

## 비고

- 이 상태인 동안 강철 감시자 타이탄이 받는 효과를 모두 정리하면 다음과 같다.
  - [임시 생명력](../../core-rules/hit-points.md) 75를 얻는다. [명예](../../core-rules/difficulty.md) 모드에서는 [임시 생명력](../../core-rules/hit-points.md) 200으로 늘어난다.
  - 라운드마다 [생명력](../../core-rules/hit-points.md)을 3d8 치유한다. 명예 모드에서는 [생명력](../../core-rules/hit-points.md) 6d8+14로 늘어난다.
  - 15 미만의 피해를 모두 무시한다. 명예 모드에서는 이 기준이 40으로 올라간다. 기준을 넘는 공격의 피해가 줄어들지는 않는다는 점에 유의한다.
  - 움직일 수 없게 된다.
  - [지옥불 미사일](hellfire-missiles.md)과 [격퇴](repelling-protocol.md)를 쓸 수 있게 된다.
  - [다중 공격](multiattack-steel-watcher-titan.md), [발사 프로토콜: 볼라](launch-protocol-bola.md), [지옥불 저주](../../spells/level-1/hellfire-curse.md) 등 다른 행동을 모두 쓸 수 없게 된다.
- 이 행동은 기술적으로 전투당 한 번으로 제한되지만, 강철 감시자 타이탄에게는 똑같은 사본이 두 개 주어진다. 그래서 전투마다 이 행동을 두 번 쓸 수 있다.
- 강철 감시자 타이탄은 [생명력](../../core-rules/hit-points.md)이 특정 기준 아래로 떨어지면 이 행동을 해금한다. 생명력이 75% 아래가 되면 첫 번째 사본을 쓸 수 있고, 50%로 떨어지면 두 번째 사용이 해금된다.
