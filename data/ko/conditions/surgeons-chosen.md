---
id: surgeons-chosen
title_en: Surgeon's Chosen
title_ko: 외과의의 선택받은 자
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Surgeon's_Chosen
source_revision: 447952
source_lastmod: '2026-11-28T13:54:59Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- Has tick type
- Has stack type
- Has stack priority
- Has status properties
- Conditions
uids:
- SURGEON_NURSE_REQUEST_BUFF
- NURSE_REQUEST_BUFF
---

# 외과의의 선택받은 자 (Surgeon's Chosen)

**외과의의 선택받은 자**

- 외과의가 수술을 마치기 위해 요청한 도구를 들고 있다.
- 간호사는 [방어력](../core-rules/armour-class.md)에 +4 보너스를 받는다.

## 기술 정보

UID

`SURGEON_NURSE_REQUEST_BUFF`

[중첩 ID](../core-rules/conditions.md): `NURSE_REQUEST_BUFF`

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[이미 적용된 경우](../core-rules/conditions.md): 적용하지 않음

[중첩 우선순위](../core-rules/conditions.md): 0

[추가 속성](../core-rules/conditions.md): [ForceOverhead](technical/status-properties-forceoverhead.md), [TickingWithSource](technical/status-properties-tickingwithsource.md)

## 부여:

- **[내 톱을 다오](../features/actions/hand-me-my-saw.md) (행동)**: 외과의에게 피투성이의 들쭉날쭉한 뼈톱을 장착시켜 [피투성이 뼈톱](../features/actions/bloody-bonesaw.md)을 시전할 수 있게 한다. (재충전: 턴마다.)

- **[내 주사기를 다오](../features/actions/hand-me-my-syringe.md) (행동)**: 외과의에게 때가 끼고 녹슨 주사기를 장착시켜 [하나도 안 아플 거야](../features/actions/this-wont-hurt-a-bit.md)를 시전할 수 있게 한다. (재충전: 턴마다.)

- **[내 천공기를 다오](../features/actions/hand-me-my-trepan.md) (추가 행동)**: 외과의에게 독이 묻은 천공기를 장착시켜 [공포 천공기](../features/actions/terror-trepan.md)를 시전할 수 있게 한다. (재충전: 턴마다.)

- **[내 거머리를 다오](../features/actions/hand-me-my-leech.md) (추가 행동)**: 외과의에게 피를 잔뜩 빨아 부푼, 물어뜯는 거머리를 장착시켜 [거머리](../features/actions/lethal-leech.md)를 시전할 수 있게 한다. (재충전: 턴마다.)

## 비고

- 이 상태는 영향받은 간호사를 무장 해제하면 제거할 수 있다.

## 외과의의 선택받은 자의 출처

- [수술 도구 요청](../features/actions/request-surgical-instrument.md)
