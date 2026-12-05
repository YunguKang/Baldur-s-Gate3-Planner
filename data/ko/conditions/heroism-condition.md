---
id: heroism-condition
title_en: Heroism (condition)
title_ko: 영웅심 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Heroism_(condition)
source_revision: 446847
source_lastmod: '2026-11-28T13:54:16Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Has status groups
- Has tick type
- Has stack type
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- HEROISM
- TEMPORARY_HP
---

# 영웅심 (상태) (Heroism (condition))

**영웅심**

- [공포](technical/frightened-status-group.md) 상태가 될 수 없다.
- 턴마다 [임시 생명력](../core-rules/hit-points.md) 5를 받는다.

## 기술 정보

UID

`HEROISM`

[중첩 ID](../core-rules/conditions.md): `TEMPORARY_HP`

[상태 그룹](../core-rules/status-groups.md): [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[이미 적용된 경우](../core-rules/conditions.md): 현재 상태를 대체

[중첩 우선순위](../core-rules/conditions.md): 5

[추가 속성](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md), [DisableOverhead](technical/status-properties-disableoverhead.md), [DisablePortraitIndicator](technical/status-properties-disableportraitindicator.md)

## 영웅심의 출처

- [보호의 손길](../features/passive/warding-hands.md)
- [영웅심](../spells/level-1/heroism.md)

## 중첩 ID가 같은 상태

다음은 [중첩 ID](../core-rules/conditions.md) `TEMPORARY_HP` 을(를) 가진 상태이며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [아가시스의 갑옷](armour-of-agathys-condition.md) | • [임시 생명력](../core-rules/hit-points.md)을 5 × 주문 레벨만큼 얻었다. 근접 공격에 명중당하면 공격자가 5 × 주문 레벨만큼 [냉기](../core-rules/damage-types/cold.md) 피해를 받는다. 이 효과는 임시 생명력을 잃으면 끝난다. |
| [곰의 인내력](bears-endurance-condition.md) | • [건강](../core-rules/abilities/constitution.md) [판정](../core-rules/abilities.md)에 [이점](../core-rules/advantage.md)을 얻는다.<br>• [임시 생명력](../core-rules/hit-points.md) 7을 얻는다. |
| [어둠의 존재의 축복](dark-ones-blessing-condition.md) | • 매력 [수정치](../core-rules/abilities.md)와 워락 레벨을 합한 만큼 [임시 생명력](../core-rules/hit-points.md)을 얻었다. |
| [거짓 생명](false-life-condition.md) | • [임시 생명력](../core-rules/hit-points.md) 7을 얻고, 첫 번째를 넘는 주문 슬롯 레벨마다 5를 추가로 얻는다. |
| [거대한 인내력](gigantic-endurance.md) | • [임시 생명력](../core-rules/hit-points.md) 27을 얻었다. |
| [영웅적](heroic.md) | • 영향을 받은 개체가 [임시 생명력](../core-rules/hit-points.md) 10을 얻었다. |
| 영웅심 | • [공포](technical/frightened-status-group.md) 상태가 될 수 없다.<br>• 턴마다 [임시 생명력](../core-rules/hit-points.md) 5를 받는다. |
| [고무적인 결의](inspiring-resolve.md) | • 영향을 받은 개체가 용기를 북돋는 말로 강화되어 [임시 생명력](../core-rules/hit-points.md)을 얻었다. |
| [달의 활력](lunar-vitality.md) | • [임시 생명력](../core-rules/hit-points.md) 22를 가지고 있다. 임시 생명력이 있는 동안 받는 모든 피해가 1 감소한다. |
| [고양감의 망토](mantle-of-inspiration-condition.md) | • 고양감 넘치는 바드의 활력을 받아 [임시 생명력](../core-rules/hit-points.md) 5를 얻었다. 근접 공격에 명중당하면 공격자가 [매혹](charmed.md) 상태가 된다. |
| [머큘의 선물](myrkuls-gift.md) | • [임시 생명력](../core-rules/hit-points.md) 10을 얻었다. 이 임시 생명력을 잃을 때까지, 이 크리처는 무기 공격으로 [사령](../core-rules/damage-types/necrotic.md) 피해 1d4를 추가로 주고 [냉기](../core-rules/damage-types/cold.md) 및 [사령](../core-rules/damage-types/necrotic.md) 피해에 [저항](../core-rules/resistances.md)을 가진다. |
| [집결](rallied-endgame.md) | • 레이븐가드 공작의 고무적인 말과 의지가 혈관 속에서 뜨겁게 흐른다 - 임시 생명력 30을 얻는다. |
| [집결](rallied.md) | • 아군 전투원의 집결 함성으로 [임시 생명력](../core-rules/hit-points.md) 8을 받았다. |
| [상쾌함](refreshed.md) | • [생명력](https://bg3.wiki/wiki/Hit_Point) 최대치가 다음 [긴 휴식](../core-rules/resting.md) 때까지 10 증가한다.<br>• 긴 휴식 후 또는 [에델 아주머니](../creatures/auntie-ethel.md)가 적대적으로 변한 후 [메스꺼움](nauseated.md)으로 바뀐다. |
| [폭풍심장의 결의](stormheart-resolve.md) | • 이 크리처는 스스로 부활한 뒤 [에너지 비축 중](hoarding-energy.md) 상태가 되었고, 1라운드 동안 [임시 생명력](../core-rules/hit-points.md) 100을 얻었으며, 모든 [행동 불능 상태](technical/incapacitated-status-group.md)를 잃었다. |
| [임시 생명력](temporary-hit-points-10.md) | • 잠깐의 마법적 강화로 죽음의 문턱에서 버텼다. [임시 생명력](../core-rules/hit-points.md) 10을 얻었다. |
| [임시 생명력](temporary-hit-points-drunken-cloth.md) | • 잠깐의 마법적 강화로 죽음의 문턱에서 버텼다. 건강 수정치만큼 [임시 생명력](../core-rules/hit-points.md)을 얻었다. |
| [임시 생명력](temporary-hit-points-bolstering-smite.md) | • [강화의 강타](../features/passive/bolstering-smite.md)로 매력 수정치만큼 [임시 생명력](../core-rules/hit-points.md)을 얻었다. |
| [임시 생명력](temporary-hit-points-well-liked-and-well-fortified.md) | • 호감과 방비를 모두 갖춤: 죽는 대신 매력 수정치만큼 [임시 생명력](../core-rules/hit-points.md)을 얻었다. |
| [임시 생명력](temporary-hit-points-death-drinker.md) | • 잠깐의 마법적 강화로 죽음의 문턱에서 버텼다. [임시 생명력](../core-rules/hit-points.md) 2d10을 얻었다. |
| [임시 생명력](temporary-hit-points-stirring-execution.md) | • 영향을 받은 개체가 매력 수정치만큼 [임시 생명력](../core-rules/hit-points.md)을 얻었다. |
| [임시 생명력](temporary-hit-points-remedial-rhymes.md) | • [임시 생명력](../core-rules/hit-points.md) 4를 얻었다. |
| [임시 생명력](temporary-hit-points-elixir-of-bloodlust.md) | • 피의 갈망 영약이 [임시 생명력](../core-rules/hit-points.md) 5를 부여했다. 마시면 다른 영약의 효과를 대체한다. |
| [임시 생명력](temporary-hit-points-8.md) | • 잠깐의 마법적 강화로 죽음의 문턱에서 버텼다. [임시 생명력](../core-rules/hit-points.md) 8을 얻었다. |
| [임시 생명력](temporary-hit-points-3.md) | • 잠깐의 마법적 강화로 죽음의 문턱에서 버텼다. [임시 생명력](../core-rules/hit-points.md) 3을 얻었다. |
| [임시 생명력](temporary-hit-points-ever-vigilant.md) | • 잠깐의 마법적 강화로 죽음의 문턱에서 버텼다. [임시 생명력](../core-rules/hit-points.md) 15를 얻었다. |
| [임시 생명력](temporary-hit-points-15.md) | • 잠깐의 마법적 강화로 죽음의 문턱에서 버텼다. [임시 생명력](../core-rules/hit-points.md) 15를 얻었다. |
| [타르키에이트의 활력](tharchiate-vigour.md) | • [타르키에이트 고문서의](../items/books/the-tharchiate-codex.md) 기력을 빼앗는 마법으로 [임시 생명력](../core-rules/hit-points.md) 20을 받았다. |
| [불안정한 방패](volatile-shield.md) | • 영향을 받은 개체가 일리시드에게서 임시 생명력을 받았다. 받는 피해로 임시 생명력이 제거되면 방패가 터져 주변의 적을 [기절 유발](stunned.md)할 수 있다.<br>• 방패는 임시 생명력이 모두 제거된 뒤에만 터진다. 이때 상태도 함께 제거된다.<br>• 방패가 터지면 9 m (30 ft) 안의 적은 [난이도](../core-rules/dice-rolls.md) 15 [지능](../core-rules/abilities/intelligence.md) [내성 굴림](../core-rules/saving-throws.md)에 성공하지 못하면 1턴 동안 [기절](stunned.md)한다. |
| [시듦의 방벽](withering-barrier-condition.md) | • 영향을 받은 개체가 임시 생명력이 남아 있는 동안 근접 공격에 명중당하면, 3 m (10 ft) 안의 크리처에게 [관통](../core-rules/damage-types/piercing.md) 피해 1d6을 준다. |
