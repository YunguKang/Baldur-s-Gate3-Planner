---
id: maimed
title_en: Maimed
title_ko: 불구
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Maimed
source_revision: 443966
source_lastmod: '2026-11-28T13:54:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has tick type
- Has status properties
- Bugs
- Conditions
uids:
- CRIPPLED
- CRIPPLED
---

# 불구 (Maimed)

**불구**

- 영향을 받은 크리처의 [이동 속도](../core-rules/resources.md)가 0으로 감소한다.
- 영향을 받은 크리처는 민첩 [내성 굴림](../core-rules/saving-throws.md)에 [불리점](../core-rules/advantage.md)을 받는다.
- 이 상태는 치유로 제거된다.

## 기술 정보

UID

`CRIPPLED`

[중첩 ID](../core-rules/conditions.md): `CRIPPLED`

[상태 그룹](../core-rules/status-groups.md): [SG_Condition](technical/sg-condition.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[추가 속성](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md)

## 비고

- 이 상태는 게임 파일에서 `CRIPPLED`로 되어 있지만 표시 이름은 불구(Maimed)다. 현지화 문자열에 "Maimed"가 해당 문자열의 버전 2로 표시되어 있어, 개발 도중 이름이 바뀌었을 수 있다.
- [자유 행동의 반지](../equipment/rings/ring-of-free-action.md)는 불구에 면역을 부여한다.

## 버그

- 이 상태에는 [SG_Restrained](technical/restrained-status-group.md) 같은 적절한 [상태 그룹](../core-rules/status-groups.md)이 없어, [이동의 자유](freedom-of-movement-condition.md)를 가진 크리처에게도 적용될 수 있다.

## 불구의 출처

- [야수의 형상: 울버린](../features/passive/aspect-of-the-beast-wolverine.md)
- [불구의 일격](../features/actions/maiming-strike.md)
- [주 손 공격 (강철 감시자)](../features/actions/main-hand-attack-steel-watcher.md)
- [다중 공격 (강철 감시자 타이탄)](../features/actions/multiattack-steel-watcher-titan.md)
