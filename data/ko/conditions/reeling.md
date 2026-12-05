---
id: reeling
title_en: Reeling
title_ko: 비틀거림
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Reeling
source_revision: 447693
source_lastmod: '2026-11-28T13:54:22Z'
retrieved: '2026-12-01'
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
- MAG_ATTACK_DEBUFF
- MAG_ATTACK_DEBUFF
---

# 비틀거림 (Reeling)

**비틀거림**

- 강력한 일격을 받았거나 단단한 금속을 때린 충격에서 회복하는 중이다. 남은 턴마다 [명중 굴림](../core-rules/attacks.md)에 -1 페널티를 받는다.
- 비틀거림의 최대 지속 시간: 10턴.

## 기술 정보

UID

`MAG_ATTACK_DEBUFF`

[중첩 ID](../core-rules/conditions.md): `MAG_ATTACK_DEBUFF`

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[이미 적용된 경우](../core-rules/conditions.md): 지속 시간에 더함

[중첩 우선순위](../core-rules/conditions.md): 1

[추가 속성](../core-rules/conditions.md): [MultiplyEffectsByDuration](technical/status-properties-multiplyeffectsbyduration.md)

## 비고

- 비틀거림 상태인 크리처가 다음 공격을 하면 명중 여부와 관계없이 남은 비틀거림 중첩이 모두 제거된다. 따라서 중첩을 더 쌓을 수 있는 아이템은 [거인파쇄기](../equipment/weapons/giantbreaker.md)뿐이다. [아다만틴](../disambiguation/adamantine.md) 아이템으로 비틀거림을 받으려면 크리처가 공격을 해야 하므로, 새 중첩을 얻기 전에 기존 중첩이 지워진다. `MAG_ATTACK_DEBUFF`에는 `"RemoveConditions" "IsAttack()"`와 `"RemoveEvents" "OnAttack"`이 들어 있다. 공격 대상이 무엇인지는 상관없다.
- 크리처에게 [다중 공격](../disambiguation/multiattack.md) 행동이 있으면, 지속 시간이 바뀌기 전에 다중 공격의 모든 공격에 명중 페널티가 적용된다.

## 비틀거림의 출처

- [아다만틴 반동](../features/passive/adamantine-backlash.md)
- [아다만틴 방패](../features/passive/adamantine-shield-passive-feature.md)
- [강타자](../features/passive/heavy-hitter.md)
- [강렬한 아다만틴 반동](../features/passive/intense-adamantine-backlash.md)
