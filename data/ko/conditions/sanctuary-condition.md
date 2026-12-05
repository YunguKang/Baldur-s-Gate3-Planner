---
id: sanctuary-condition
title_en: Sanctuary (condition)
title_ko: 성역 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Sanctuary_(condition)
source_revision: 449304
source_lastmod: '2026-11-28T13:54:27Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Has status groups
- Has tick type
- Bugs
- Conditions with shared stack IDs
- Conditions
uids:
- SANCTUARY
- SANCTUARY_TRANQUILITY
- SANCTUARY
---

# 성역 (상태) (Sanctuary (condition))

**성역**

- 영향을 받은 개체는 적의 공격이나 주문의 대상이 되지 않는다. 다만 더 넓은 범위에 영향을 주는 주문으로는 여전히 피해를 받을 수 있다. 영향을 받은 개체가 다른 크리처를 공격하거나 해를 입히면 상태가 끝나며, 1턴 동안 [성역 차단](sanctuary-blocked.md)을 받는다.

## 기술 정보

UIDs

`SANCTUARY`

`SANCTUARY_TRANQUILITY`

[중첩 ID](../core-rules/conditions.md): `SANCTUARY`

[상태 그룹](../core-rules/status-groups.md): [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

## 상태: 성역 차단

**[성역 차단](sanctuary-blocked.md)**

- 영향을 받은 개체는 성역을 받을 수 없다

## 비고

- 성역 상태인 크리처가 사용하면 주문이 일찍 끝나는 행동과 효과가 여럿 있다:
  - 무언가를 맞히거나 피해를 주는 무기 공격
  - 스스로에게 입힌 피해[*확인 필요*]
  - [밀치기](../features/actions/shove.md)
  - [던지기](../features/actions/throw.md) – 치유 물약을 포함해 어떤 물체든 해당한다[*확인 필요*]
  - 성역 상태인 크리처가 만든 지면 효과나 그 지면 효과가 부여한 상태가 준 피해 – 지면 효과가 언제 만들어졌는지와 무관하다
  - 성역 상태인 크리처가 부여한 상태가 준 피해 – 상태가 언제 부여되었는지와 무관하다
    - [노래하는 검: 비명](singing-sword-shriek.md)처럼 상태가 성역 상태인 크리처에게 귀속되지 않는 경우는 포함하지 않는다[*확인 필요*]
  - 적을 대상으로 하는 [반응](../core-rules/resources.md), 예를 들면:[*확인 필요*]
    - [주문 반격](../spells/level-3/counterspell.md)
    - [신랄한 말](../features/passive/cutting-words.md)
    - [기회 공격](../features/passive/opportunity-attack.md) – 명중했을 때만
- 해로워 보이지만 성역 상태인 크리처가 사용해도 주문이 끝나지 않는 행동과 효과도 있다:
  - 빗나간 무기 공격
  - 조종하는 소환수가 준 피해
  - [행운 비틀기: 능력 판정 페널티](../features/actions/bend-luck-ability-check-penalty.md)
  - [색채 보주](../spells/level-1/chromatic-orb.md) – 피해를 주지 않은 경우[*확인 필요*]
  - [단검 구름](../spells/level-2/cloud-of-daggers.md) – 처음 시전할 때 피해를 주지 않은 경우[*확인 필요*]
  - [물 생성 또는 파괴](../spells/level-1/create-or-destroy-water.md)
  - [광기의 왕관](../spells/level-2/crown-of-madness.md)
  - [화염의 복수](../features/passive/flaming-revenge.md)
  - [돌풍](../spells/level-2/gust-of-wind.md) – 피해를 주지 않은 경우[*확인 필요*]
  - [최면 응시](../features/actions/hypnotic-gaze.md)
  - [달빛 광선](../spells/level-2/moonbeam.md) 또는 [달빛 광선 이동](../spells/level-2/move-moonbeam.md) – 피해를 주는지와 무관하다
  - [예지 주사위](../features/actions/portent-die.md)
  - [초능력 복수](../features/passive/psionic-revenge.md)
  - [진눈깨비 폭풍](../spells/level-3/sleet-storm.md)
- 성역의 주문 영창은 *Mactē Virtutē*로, 라틴어로 "큰 덕을 지니고"라는 뜻이다.

## 버그

- 성역의 영향을 받는 크리처도 [황폐](../spells/level-4/blight.md), [연쇄 번개](../spells/level-6/chain-lightning.md), [가시 채찍](../spells/level-0/thorn-whip.md)의 대상이 될 수 있는데, 이 주문들에 `IsHarmful` 주문 플래그가 없기 때문이다. 같은 이유로 다수의 [NPC](../core-rules/non-player-characters.md) 행동(예: [날카로운 돌](../features/actions/sharp-rock.md))이 성역의 영향을 받는 크리처를 대상으로 삼을 수 있다.
- 성역 상태인 중립 NPC(노란색 윤곽선)는 공격의 대상이 될 수 있다. 그래도 공격하면 적대적으로 변하며, 그 뒤로는 보호를 받는다.

## 성역의 출처

- [평온](../features/passive/tranquillity.md)
- [성역](../spells/level-1/sanctuary.md)

## 성역을 가진 크리처

- [반즈](../creatures/barnz.md)
- [클로틸드](../creatures/clotilde.md)
- [디라](../creatures/deera.md)
- [도리아](../creatures/dhoria.md)
- [에글런타인](../creatures/eglantine.md)
- [플로플로](../creatures/flo-flo.md)
- [그레이시 사이어](../creatures/gracie-scyre.md)
- [그런트맨](../creatures/gruntman.md)
- [힐라](../creatures/hiila.md)
- [리야](../creatures/liya.md)
- [미치아](../creatures/mitchia.md)
- [오가](../creatures/ogga.md)
- [오닐라](../creatures/onilla.md)
- [바알의 사신](../creatures/reaper-of-bhaal.md)
- [라이크](../creatures/rycke.md)
- [슈레브](../creatures/shrev.md)
- [스코안](../creatures/skoan.md)
- [스니르](../creatures/snirr.md)
- [바가](../creatures/vagga.md)
- [바르닐라](../creatures/varneela.md)
- [벨키](../creatures/velki.md)
- [비코니아 드비어](../creatures/viconia-devir.md)
- [제릴리스](../creatures/zerillis.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `SANCTUARY`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 성역 | • 영향을 받은 개체는 적의 공격이나 주문의 대상이 되지 않는다. 다만 더 넓은 범위에 영향을 주는 주문으로는 여전히 피해를 받을 수 있다. 영향을 받은 개체가 다른 크리처를 공격하거나 해를 입히면 상태가 끝나며, 1턴 동안 [성역 차단](sanctuary-blocked.md)을 받는다. |
| [상실의 성역](sanctuary-of-loss-condition.md) | • 밤을 부르는 자의 어둠의 비전이 이 개체가 해로운 행동을 하기 전까지 주문이나 공격의 직접 대상이 되지 않게 막는다.<br>• 범위 효과는 여전히 이 개체에게 해를 입힐 수 있다.<br>• 비코니아는 [심장 비틀기](../spells/level-4/heartwrench.md)를 사용해도 이 보호를 유지한다. |
| [방추거미줄 성역](spindleweb-sanctuary-condition.md) | • 영향을 받은 개체는 적의 공격이나 주문의 대상이 되지 않는다. 다만 더 넓은 범위에 영향을 주는 주문으로는 여전히 피해를 받을 수 있다. 영향을 받은 개체가 다른 크리처를 공격하거나 해를 입히면 성역이 산산이 부서지며 주변 크리처에게 3d8 [정신](../core-rules/damage-types/psychic.md) 피해를 준다. |

## 간단 미리보기

공격이나 주문의 대상이 되지 않으며, 다른 크리처를 공격하면 끝난다.
