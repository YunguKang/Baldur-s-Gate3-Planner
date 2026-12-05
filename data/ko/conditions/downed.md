---
id: downed
title_en: Downed
title_ko: 쓰러짐
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Downed
source_revision: 442709
source_lastmod: '2026-11-28T13:54:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Legacy condition section
- Has status groups
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- DOWNED
---

# 쓰러짐 (Downed)

**쓰러짐**

- 생명력이 0이 되면 의식 불명에 빠지고 [죽음 내성 굴림](../core-rules/death-saving-throw.md)을 해야 한다. 3번 성공하면 출혈이 멈추고 안정 상태가 된다. 3번 실패하면 [사망](dead.md)한다.
- 의식 불명인 동안 받는 피해는 모두 실패 1회로 계산된다.
- [생명력](../core-rules/hit-points.md)을 회복하면 상태가 제거된다. 아군이 [돕기](../features/actions/help.md)를 사용하면 생명력을 1 회복한다.

[의식 불명](technical/unconscious-status-group.md), [행동 불능](technical/incapacitated-status-group.md)

## 기술 정보

[중첩 ID](../core-rules/conditions.md): `DOWNED`

[상태 그룹](../core-rules/status-groups.md): [SG_Unconscious](technical/unconscious-status-group.md), [SG_Incapacitated](technical/incapacitated-status-group.md)

[추가 속성](../core-rules/conditions.md): [DisableOverhead](technical/status-properties-disableoverhead.md)

## 쓰러짐의 출처

- 동료나 플레이 가능한 캐릭터의 [생명력](../core-rules/hit-points.md)이 0이 되면 쓰러짐 상태가 된다.

## 중첩 ID가 같은 상태

다음은 [중첩 ID](../core-rules/conditions.md) `DOWNED`를 공유하는 상태로, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [강요당함](coerced.md) | • 네레를 위해 싸우도록 강요당하며 턴마다 1d6 [정신](../core-rules/damage-types/psychic.md) 피해를 받는다.<br>• 정신 피해가 아닌 피해를 받으면 끝난다. |
| 쓰러짐 | • 생명력이 0이 되면 의식 불명에 빠지고 [죽음 내성 굴림](../core-rules/death-saving-throw.md)을 해야 한다. 3번 성공하면 출혈이 멈추고 안정 상태가 된다. 3번 실패하면 [사망](dead.md)한다.<br>• 의식 불명인 동안 받는 피해는 모두 실패 1회로 계산된다.<br>• [생명력](../core-rules/hit-points.md)을 회복하면 상태가 제거된다. 아군이 [돕기](../features/actions/help.md)를 사용하면 생명력을 1 회복한다. |

## 제거

다음 방법 중 하나로 **쓰러짐**을 제거하면 캐릭터는 다시 일어서며, 우선권 순서상 자신의 정규 턴에 행동할 수 있다. 다만 해당 라운드의 남은 시간 동안에는 [자원](../core-rules/resources.md)을 전부 사용하지 못할 수도 있다. [*확인 필요*]

- 아군에게 [도움받음](../features/actions/help.md).
- 모든 형태의 [치유](../core-rules/healing.md).

## 방지

아래 표의 효과를 통해 쓰러짐 상태가 되는 대신 "죽음을 모면"할 수 있다.

- 캐릭터의 생명력이 원래대로라면 0이 될 때, "방지" 효과가 끝나고 대신 캐릭터에게 치유를 부여한다.
- 여러 효과가 동시에 활성화될 수 있지만, 우선순위와 중첩 여부는 완전히 파악되지 않았다.
- 캐릭터가 이 방식으로 "되살아나면" [자원](../core-rules/resources.md)([행동](../core-rules/resources.md), [추가 행동](../core-rules/resources.md), [반응](../core-rules/resources.md), [이동 속도](../core-rules/resources.md))을 완전히 회복한다.
- 이는 캐릭터가 자신의 턴 중에 쓰러지게 될 경우(예: 자신이 일으킨 폭발의 범위 안에 있는 경우)에도 적용된다.

| 상태 | 출처 | 대체 효과 | 상태 지속 시간 | 제한 |
|---|---|---|---|---|
| [죽음이 우리를 갈라놓은 뒤에도](../features/passive/after-death-do-us-part-passive-feature.md) | [죽음이 우리를 갈라놓은 뒤에도](../equipment/rings/after-death-do-us-part.md) 지속 효과 | 최대 [생명력](../core-rules/hit-points.md) 12 | 지속 시간: 영구 | [그림자 빙의](shadow-possession.md) 적용<br> 재충전: [긴 휴식](../core-rules/resting.md) |
| [죽음 방비](death-ward-condition.md) | [죽음 방비](../spells/level-4/death-ward.md) 주문 | [생명력](../core-rules/hit-points.md) 1 | 지속 시간: [긴 휴식](../core-rules/resting.md)까지 |  |
| [죽음 방비](death-ward-condition.md) | [보호막 손바닥](../features/passive/aegis-palms.md) 지속 효과 | [생명력](../core-rules/hit-points.md) 1 | 지속 시간: 2턴 | [치유](../core-rules/healing.md)한 대상에게 적용 |
| [라센더의 축복](../features/passive/lathanders-blessing.md) | [라센더의 피](../equipment/weapons/the-blood-of-lathander.md) 지속 효과 | [생명력](../core-rules/hit-points.md) 2d6 <br> 9 m (30 ft) 이내의 아군에게 [생명력](../core-rules/hit-points.md) +1d6 | 지속 시간: 영구 | 재충전: [긴 휴식](../core-rules/resting.md) |
| [끈질긴 인내](../features/passive/relentless-endurance.md) | 1레벨 [하프오크](../races/half-orc.md) 지속 효과 | [생명력](../core-rules/hit-points.md) 1 | 지속 시간: 영구 | 재충전: [긴 휴식](../core-rules/resting.md) |
| [끈질긴 격노](../features/passive/relentless-rage.md) | 11레벨 [바바리안](../classes/barbarian.md) 지속 효과 | [생명력](../core-rules/hit-points.md) 1 | 지속 시간: 영구 | [격분](rage-condition.md) 상태일 때 <br> 재충전: [짧은 휴식](../core-rules/resting.md) |
| [무덤의 힘](../features/passive/strength-of-the-grave.md) | 1레벨 [그림자 마법](../classes/subclasses/shadow-magic.md) [소서러](../classes/sorcerer.md) 지속 효과 | [생명력](../core-rules/hit-points.md) 1 | 지속 시간: 영구 | 재충전: [긴 휴식](../core-rules/resting.md) |
| [생존 본능](survival-instinct-condition.md) | [생존 본능](../features/illithid-powers/survival-instinct.md) 행동 | [생명력](../core-rules/hit-points.md) 3d4 | 지속 시간: 3턴 | 재충전: [짧은 휴식](../core-rules/resting.md) |
