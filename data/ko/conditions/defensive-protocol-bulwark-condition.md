---
id: defensive-protocol-bulwark-condition
title_en: 'Defensive Protocol: Bulwark (condition)'
title_ko: '방어 프로토콜: 방벽 (상태)'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Defensive_Protocol:_Bulwark_(condition)
source_revision: 435059
source_lastmod: '2026-11-28T13:55:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No status groups (temp)
- No stack type (temp)
- Condition pages with honour properties
- Has tick type
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- BULWARK_MODE
---

# 방어 프로토콜: 방벽 (상태) (Defensive Protocol: Bulwark (condition))

**방어 프로토콜: 방벽**

- 이 방어 상태인 동안 강철 감시자는 [불굴](unyielding-construct.md) 상태가 되며 [수리 매트릭스](repair-matrix.md), [지옥불 미사일](../features/actions/hellfire-missiles.md), [격퇴 프로토콜](../features/actions/repelling-protocol.md)을 사용할 수 있다.
- 또한 [임시 생명력](../core-rules/hit-points.md) 75를 부여한다.
- 강철 감시자가 이 임시 생명력을 잃으면 자동으로 [방벽 프로토콜 종료](../features/actions/terminate-bulwark-protocol.md)를 사용하고 이 상태를 잃는다.
- [섬광실명탄](../items/consumables/flashblinder.md)에 맞으면 강철 감시자는 이 상태를 잃는다.

### 명예 모드

- [임시 생명력](../core-rules/hit-points.md)을 75 대신 200 부여한다.
- [불굴의 구조물](unyielding-construct.md)의 피해 한계치가 15에서 40으로 증가한다.

## 기술 정보

[중첩 ID](../core-rules/conditions.md): `BULWARK_MODE`

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[중첩 우선순위](../core-rules/conditions.md): 0

[추가 속성](../core-rules/conditions.md): [UnavailableInActiveRoll](technical/status-properties-unavailableinactiveroll.md)

## 부여:

- **[격퇴 프로토콜](../features/actions/repelling-protocol.md) (추가 행동)**: 역장의 파동을 내뿜어 공격자들을 8 m (27 ft) 밀어내고 [넘어짐](prone.md) 상태로 만든다.

- **[조준 프로토콜: 지옥불 미사일](../features/actions/targeting-protocol-hellfire-missiles.md) (행동)**: [지옥불 미사일](../features/actions/hellfire-missiles.md)을 준비해 대상을 조준하고 다음 턴에 발사한다. (재충전: 턴마다.)

## 상태: 불굴의 구조물

**[불굴의 구조물](unyielding-construct.md)**

- 15 이상의 피해를 주는 공격만 이 강철 감시자에게 해를 입힐 수 있다.

## 상태: 수리 매트릭스

**[수리 매트릭스](repair-matrix.md)**

- 턴 시작 시 복구 서보가 이 강철 감시자의 [생명력](../core-rules/hit-points.md)을 3d8 치유한다.

## 비고

- 이 상태가 활성화된 동안에는 [이동 속도](../core-rules/resources.md)와 [반응](../core-rules/resources.md)이 차단된다.

## 방어 프로토콜: 방벽의 출처

- [방어 프로토콜: 방벽](../features/actions/defensive-protocol-bulwark.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `BULWARK_MODE`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 방어 프로토콜: 방벽 | • 이 방어 상태인 동안 강철 감시자는 [불굴](unyielding-construct.md) 상태가 되며 [수리 매트릭스](repair-matrix.md), [지옥불 미사일](../features/actions/hellfire-missiles.md), [격퇴 프로토콜](../features/actions/repelling-protocol.md)을 사용할 수 있다.<br>• 또한 [임시 생명력](../core-rules/hit-points.md) 75를 부여한다.<br>• 강철 감시자가 이 임시 생명력을 잃으면 자동으로 [방벽 프로토콜 종료](../features/actions/terminate-bulwark-protocol.md)를 사용하고 이 상태를 잃는다.<br>• [섬광실명탄](../items/consumables/flashblinder.md)에 맞으면 강철 감시자는 이 상태를 잃는다. |
| [폭발 임박!](detonation-impending.md) | • 이 강철 감시자는 [자폭](../features/actions/self-detonate.md)을 준비하고 있다. |
