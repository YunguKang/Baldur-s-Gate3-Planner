---
id: volatile-shield
title_en: Volatile Shield
title_ko: 불안정한 방패
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Volatile_Shield
source_revision: 445647
source_lastmod: '2026-11-28T13:54:43Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- No status properties (temp)
- Has stack priority
- Conditions with shared stack IDs
- Conditions
- Intelligence saving throws
uids:
- TEMPORARY_HP
---

# 불안정한 방패 (Volatile Shield)

**불안정한 방패**

- 영향을 받은 개체는 일리시드에게서 임시 생명력을 부여받았다. 받는 피해로 임시 생명력이 제거되면 방패가 터지며, 주변의 적에게 [기절 유발](stunned.md) 효과를 줄 수 있다.
- 방패는 임시 생명력이 모두 제거된 뒤에만 터진다. 이때 이 상태도 제거된다.
- 방패가 터지면 9 m (30 ft) 내의 적은 [난이도](../core-rules/dice-rolls.md) 15 [지능](../core-rules/abilities/intelligence.md) [내성 굴림](../core-rules/saving-throws.md)에 성공하지 못하면 1턴 동안 [기절](stunned.md)한다.

## 기술 정보

[중첩 ID](../core-rules/conditions.md): `TEMPORARY_HP`

[중첩 우선순위](../core-rules/conditions.md): 10

## 상태: 기절

**[기절](stunned.md)**

[지능](../core-rules/abilities/intelligence.md) [내성 굴림](../core-rules/saving-throws.md) ([난이도](../core-rules/dice-rolls.md) 15)

- 영향을 받은 크리처는 이동할 수 없고 [행동](../core-rules/resources.md), [추가 행동](../core-rules/resources.md), [반응](../core-rules/resources.md)을 할 수 없다.
- 영향을 받은 크리처는 [근력](../core-rules/abilities/strength.md) 및 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 자동으로 실패한다.
- [이동의 자유](../spells/level-4/freedom-of-movement.md), [상급 회복](../spells/level-5/greater-restoration.md), [속박 해제 일격](../features/actions/unshackling-strike.md)으로 제거된다.
- 영향을 받은 크리처에 대한 명중 굴림은 [이점](../core-rules/advantage.md)을 얻는다.
- 적용 시 대상의 [집중](../core-rules/concentration.md)을 깬다

## 불안정한 방패의 출처

- [증강된 노예의 방패](../features/illithid-powers/augmented-shield-of-thralls.md)
- [노예의 방패](../features/illithid-powers/shield-of-thralls.md)

## 같은 중첩 ID를 가진 상태

다음 상태의 [중첩 ID는](../core-rules/conditions.md) `TEMPORARY_HP`이며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [아가시스의 갑옷](armour-of-agathys-condition.md) | • 5 × 주문 레벨만큼의 [임시 생명력](../core-rules/hit-points.md)을 얻었다. 근접 공격에 맞으면 공격자는 5 × 주문 레벨만큼의 [냉기](../core-rules/damage-types/cold.md) 피해를 받는다. 임시 생명력을 잃으면 이 효과는 끝난다. |
| [곰의 인내력](bears-endurance-condition.md) | • [건강](../core-rules/abilities/constitution.md) [판정](../core-rules/abilities.md)에 [이점](../core-rules/advantage.md)을 얻는다.<br>• [임시 생명력](../core-rules/hit-points.md)을 7 얻는다. |
| [어둠의 존재의 축복](dark-ones-blessing-condition.md) | • 매력 [수정치](../core-rules/abilities.md)와 워락 레벨을 합한 만큼의 [임시 생명력](../core-rules/hit-points.md)을 얻었다. |
| [거짓 생명](false-life-condition.md) | • [임시 생명력](../core-rules/hit-points.md)을 7 얻으며, 첫 번째를 넘는 주문 슬롯 레벨마다 5를 추가로 얻는다. |
| [거대한 인내력](gigantic-endurance.md) | • [임시 생명력](../core-rules/hit-points.md)을 27 얻었다. |
| [영웅적](heroic.md) | • 영향을 받은 개체는 [임시 생명력](../core-rules/hit-points.md)을 10 얻었다. |
| [영웅심](heroism-condition.md) | • [공포](technical/frightened-status-group.md) 상태가 되지 않는다.<br>• 턴마다 [임시 생명력](../core-rules/hit-points.md)을 5 받는다. |
| [고무적인 결의](inspiring-resolve.md) | • 영향을 받은 개체는 용기를 북돋는 말로 강화되어 [임시 생명력](../core-rules/hit-points.md)을 얻었다. |
| [달의 활력](lunar-vitality.md) | • [임시 생명력](../core-rules/hit-points.md)을 22 가지고 있다. 임시 생명력이 있는 동안 받는 모든 피해가 1 감소한다. |
| [고양감의 망토](mantle-of-inspiration-condition.md) | • 바드의 활력이 깃들어 [임시 생명력](../core-rules/hit-points.md)을 5 얻었다. 근접 공격에 맞으면 공격자는 [매혹](charmed.md) 상태가 된다. |
| [머큘의 선물](myrkuls-gift.md) | • [임시 생명력](../core-rules/hit-points.md)을 10 얻었다. 이 임시 생명력을 잃기 전까지 이 크리처는 무기 공격으로 1d4 [사령](../core-rules/damage-types/necrotic.md) 피해를 추가로 주며, [냉기](../core-rules/damage-types/cold.md) 및 [사령](../core-rules/damage-types/necrotic.md) 피해에 [저항](../core-rules/resistances.md)을 가진다. |
| [집결](rallied-endgame.md) | • 레이븐가드 공작의 고무적인 말과 의지가 혈관 속을 뜨겁게 흐른다 - 임시 생명력을 30 얻는다. |
| [집결](rallied.md) | • 아군 전투원의 집결 함성으로 [임시 생명력](../core-rules/hit-points.md)을 8 얻었다. |
| [상쾌함](refreshed.md) | • 다음 [긴 휴식](../core-rules/resting.md)까지 최대 [생명력](https://bg3.wiki/wiki/Hit_Point)이 10 증가한다.<br>• 긴 휴식 후 또는 [에델 아주머니](../creatures/auntie-ethel.md)가 적대적으로 변한 후 [메스꺼움](nauseated.md)으로 바뀐다. |
| [폭풍심장의 결의](stormheart-resolve.md) | • 이 크리처는 스스로 되살아난 뒤 [에너지 비축 중](hoarding-energy.md) 상태가 되었고, 1라운드 동안 [임시 생명력](../core-rules/hit-points.md)을 100 얻었으며 모든 [행동 불능 상태](technical/incapacitated-status-group.md)를 잃었다. |
| [임시 생명력](temporary-hit-points-10.md) | • 짧은 마법적 강화 덕분에 죽음의 문턱에서 벗어났다. [임시 생명력](../core-rules/hit-points.md)을 10 얻었다. |
| [임시 생명력](temporary-hit-points-drunken-cloth.md) | • 짧은 마법적 강화 덕분에 죽음의 문턱에서 벗어났다. 건강 수정치만큼의 [임시 생명력](../core-rules/hit-points.md)을 얻었다. |
| [임시 생명력](temporary-hit-points-bolstering-smite.md) | • [강화의 강타](../features/passive/bolstering-smite.md)로 매력 수정치만큼의 [임시 생명력](../core-rules/hit-points.md)을 얻었다. |
| [임시 생명력](temporary-hit-points-well-liked-and-well-fortified.md) | • 호감과 방비를 모두 갖춤: 죽는 대신 매력 수정치만큼의 [임시 생명력](../core-rules/hit-points.md)을 얻었다. |
| [임시 생명력](temporary-hit-points-death-drinker.md) | • 짧은 마법적 강화 덕분에 죽음의 문턱에서 벗어났다. [임시 생명력](../core-rules/hit-points.md)을 2d10 얻었다. |
| [임시 생명력](temporary-hit-points-stirring-execution.md) | • 영향을 받은 개체는 매력 수정치만큼의 [임시 생명력](../core-rules/hit-points.md)을 얻었다. |
| [임시 생명력](temporary-hit-points-remedial-rhymes.md) | • [임시 생명력](../core-rules/hit-points.md)을 4 얻었다. |
| [임시 생명력](temporary-hit-points-elixir-of-bloodlust.md) | • 피의 갈망 영약으로 [임시 생명력](../core-rules/hit-points.md)을 5 얻었다. 마시면 다른 영약의 효과를 대체한다. |
| [임시 생명력](temporary-hit-points-8.md) | • 짧은 마법적 강화 덕분에 죽음의 문턱에서 벗어났다. [임시 생명력](../core-rules/hit-points.md)을 8 얻었다. |
| [임시 생명력](temporary-hit-points-3.md) | • 짧은 마법적 강화 덕분에 죽음의 문턱에서 벗어났다. [임시 생명력](../core-rules/hit-points.md)을 3 얻었다. |
| [임시 생명력](temporary-hit-points-ever-vigilant.md) | • 짧은 마법적 강화 덕분에 죽음의 문턱에서 벗어났다. [임시 생명력](../core-rules/hit-points.md)을 15 얻었다. |
| [임시 생명력](temporary-hit-points-15.md) | • 짧은 마법적 강화 덕분에 죽음의 문턱에서 벗어났다. [임시 생명력](../core-rules/hit-points.md)을 15 얻었다. |
| [타르키에이트의 활력](tharchiate-vigour.md) | • [타르키에이트 고문서의](../items/books/the-tharchiate-codex.md) 기력을 빼앗는 마법으로 [임시 생명력](../core-rules/hit-points.md)을 20 얻었다. |
| 불안정한 방패 | • 영향을 받은 개체는 일리시드에게서 임시 생명력을 부여받았다. 받는 피해로 임시 생명력이 제거되면 방패가 터지며, 주변의 적에게 [기절 유발](stunned.md) 효과를 줄 수 있다.<br>• 방패는 임시 생명력이 모두 제거된 뒤에만 터진다. 이때 이 상태도 제거된다.<br>• 방패가 터지면 9 m (30 ft) 내의 적은 [난이도](../core-rules/dice-rolls.md) 15 [지능](../core-rules/abilities/intelligence.md) [내성 굴림](../core-rules/saving-throws.md)에 성공하지 못하면 1턴 동안 [기절](stunned.md)한다. |
| [시듦의 방벽](withering-barrier-condition.md) | • 영향을 받은 개체가 임시 생명력이 남아 있는 동안 근접 공격에 맞으면 3 m (10 ft) 내의 크리처에게 1d6 [관통](../core-rules/damage-types/piercing.md) 피해를 준다. |
