---
id: detonation-impending
title_en: Detonation Impending!
title_ko: '폭발 임박!'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Detonation_Impending!
source_revision: 442617
source_lastmod: '2026-11-28T13:54:49Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No status groups (temp)
- No stack type (temp)
- Has tick type
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- BULWARK_MODE
---

# 폭발 임박! (Detonation Impending!)

**폭발 임박!**

- 이 강철 감시자는 [자폭](../features/actions/self-detonate.md)을 준비하고 있다.

## 기술 정보

[중첩 ID](../core-rules/conditions.md): `BULWARK_MODE`

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[중첩 우선순위](../core-rules/conditions.md): 0

[추가 속성](../core-rules/conditions.md): [UnavailableInActiveRoll](technical/status-properties-unavailableinactiveroll.md)

## 비고

- [강철 감시자 타이탄](../creatures/steel-watcher-titan.md)의 [자폭 (강철 감시자 타이탄)](../features/actions/self-detonate-steel-watcher-titan.md)은 [강철 감시자](../races/steel-watcher.md)의 자유 행동 [자폭](../features/actions/self-detonate.md)과 비슷하다.
- 특정 상황에서는 폭발 임박!이 여러 중첩 쌓일 수 있다. 특히:
  - **폭발 임박!** 상태가 없는 강철 감시자가 [오작동](malfunctioning.md) 또는 [기절](stunned.md) 상태일 때 HP를 0으로 만드는 경우 - 이후 강철 감시자는 HP 1을 회복하고 즉시 **폭발 임박!** 두 개를 얻는다.
  - **폭발 임박!** 중첩이 하나 이상 있는 강철 감시자에게 [괴물 포박](../spells/level-5/hold-monster.md)을 시전하는 경우 - 주문 시전에 성공할 때마다 중첩이 하나씩 추가된다.
    - 두 번째 방법은 이 상태를 무제한으로 중첩할 수 있는 것으로 보인다.
- **폭발 임박!** 중첩이 여러 개인 강철 감시자가 자신의 턴에 [자폭](../features/actions/self-detonate.md)하도록 두면 한 번만 폭발한다.
  - 자신의 턴 전에 죽으면 **폭발 임박!** 중첩 수만큼 폭발한다. (일반 강철 감시자에 대해서만 확인됨)
- [행동](../core-rules/resources.md), [추가 행동](../core-rules/resources.md), [이동 속도](../core-rules/resources.md), [반응](../core-rules/resources.md)의 사용을 차단한다.

## 폭발 임박!의 출처

- [안전장치 프로토콜](../features/passive/failsafe-protocol.md)
- [자폭 프로토콜](../features/actions/self-detonation-protocol.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `BULWARK_MODE`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [방어 프로토콜: 방벽](defensive-protocol-bulwark-condition.md) | • 이 방어 상태인 동안 강철 감시자는 [불굴](unyielding-construct.md) 상태가 되며 [수리 매트릭스](repair-matrix.md), [지옥불 미사일](../features/actions/hellfire-missiles.md), [격퇴 프로토콜](../features/actions/repelling-protocol.md)을 사용할 수 있다.<br>• 또한 [임시 생명력](../core-rules/hit-points.md) 75를 부여한다.<br>• 강철 감시자가 이 임시 생명력을 잃으면 자동으로 [방벽 프로토콜 종료](../features/actions/terminate-bulwark-protocol.md)를 사용하고 이 상태를 잃는다.<br>• [섬광실명탄](../items/consumables/flashblinder.md)에 맞으면 강철 감시자는 이 상태를 잃는다. |
| 폭발 임박! | • 이 강철 감시자는 [자폭](../features/actions/self-detonate.md)을 준비하고 있다. |
