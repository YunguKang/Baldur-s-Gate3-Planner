---
id: hide
title_en: Hide
title_ko: 숨기
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Hide
source_revision: 377672
source_lastmod: '2026-11-28T13:23:36Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Common actions
uids:
- Shout_Hide
properties:
  Cost: Action
  Details: 'Range: Self'
---

# 숨기 (Hide)

**숨기**는 사용자가 자신의 위치를 감출 수 있게 하는 일반 [행동](../../core-rules/resources.md)이다.

## 설명

몸을 숨기려 시도합니다.

숨기는 [은신](../../core-rules/skills/stealth.md)과 [가려짐](../../core-rules/obscurity.md) 여부에 달려 있습니다. 공격하거나 주문을 시전하면 위치가 드러납니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **세부 정보**: 사거리: 자신

## 기술 정보

UID

`Shout_Hide`

주문 플래그

AllowMoveAndCast, CombatLogSetSingleLineRoll, ImmediateCast, [투명](../../spells/technical/invisible-spell-flag.md), [은신](../../spells/technical/stealth-spell-flag.md), UnavailableInDialogs

## 상태: 숨기

**[숨기](../../conditions/hiding.md)**

- 영향받는 개체는 적의 시야 원뿔에 들어가기 전까지 적에게 보이지 않는다.
- 이 개체는 모든 [명중 굴림](../../core-rules/attacks.md)에 [이점](../../core-rules/advantage.md)을 받는다.

## 비고

- 플레이어 캐릭터가 아군이 아닌 크리처의 시야 안에 있고, 근접 사거리 안에 있거나 [가려지지 않은 구역](../../conditions/clear-area.md)에 있는 것으로 간주되면([가려짐](../../core-rules/obscurity.md)과 [암시야](../passive/darkvision.md) 참고) 그 캐릭터는 즉시 발각된다.
- 아군이 아닌 크리처의 시야 안에 있되 (암시야를 고려해) [약간 가려짐](../../conditions/lightly-obscured.md)으로 간주되고 근접 사거리 밖에 있으면, 플레이어 캐릭터는 상대 크리처의 [수동 포착 판정](../../core-rules/passive-checks.md)에 맞서 [은신](../../core-rules/skills/stealth.md) 판정을 굴린다. 이는 전투 기록에 *숨기 판정*으로 표시되며, [난이도](../../core-rules/dice-rolls.md)는 상대 크리처의 수동 포착 수치로 정해진다. 이 판정은 매 턴(턴제 모드가 아닐 때는 6초마다), 숨은 플레이어 캐릭터를 시야에 둔 아군이 아닌 크리처마다 반복된다.
- 암시야가 없는 크리처의 시야는 [심하게 가려짐](../../conditions/heavily-obscured.md) 구역 안까지 미치지 않으므로, 그런 구역에 숨은 캐릭터를 발견할 수 없다.
- 공격하면 숨기가 자동으로 끝난다. 따라서 공격 전에 가려진 곳에서 숨기에 성공했더라도 적의 시야 안에서는 들키지 않는 [은신 공격](../../core-rules/skills/stealth.md)을 할 수 없다. 그래도 숨은 상태에서 공격하면 [명중 굴림](../../core-rules/attacks.md)에 [이점](../../core-rules/advantage.md)을 받으므로 여전히 유리하다.
- 선택한 플레이어 캐릭터가 숨은 상태이면 시야(일명 '시야 원뿔')가 붉은 오버레이로 표시된다. 시야는 [하급 환영](../../spells/level-0/minor-illusion.md)이나 [야옹](meow.md)처럼 주의를 끄는 수단으로 조작할 수 있는데, 이런 수단은 크리처가 특정 방향으로 돌아보거나 다른 위치로 걸어가게 만든다. 이를 이용해 [소매치기](../../core-rules/skills/sleight-of-hand.md)나 은신 공격을 시도할 틈을 만들 수 있다.
- [안개구름](../../spells/level-1/fog-cloud.md)이나 [어둠](../../spells/level-2/darkness.md) 안에서 숨으면 자동으로 성공한다. 적에게 [악마의 시야](../passive/devils-sight.md)나 [어둠 속에서 태어남](../passive/born-into-darkness.md)처럼 마법의 어둠을 꿰뚫어 보는 지속 효과가 없는 한 적의 시야 원뿔이 안쪽까지 미치지 않기 때문이다. 플레이어 캐릭터가 숨어 있으면 적이 구름 밖에서 그 캐릭터를 대상으로 삼을 수 없으므로, [실명](../../conditions/blinded.md) 디버프도 상쇄된다.
- 얼리 액세스 패치 9에서 숨기는 추가 행동이었지만, 정식 출시 때 [행동](../../core-rules/resources.md)으로 바뀌었다. 다만 [그림자의 길](../../classes/subclasses/way-of-shadow.md) 몽크 하위 클래스, [어둠 추적자](../../classes/subclasses/gloom-stalker.md) 레인저 하위 클래스, [로그](../../classes/rogue.md) 클래스는 클래스 특성을 통해 여전히 [추가 행동](../../core-rules/resources.md)으로 숨기를 할 수 있다.

## 참고

- [교활한 행동: 숨기](cunning-action-hide.md)
- [공포의 매복자: 숨기](dread-ambusher-hide.md)
- [그림자 기예: 숨기](shadow-arts-hide.md)
