---
id: bladesong-damage-charge
title_en: Bladesong Damage Charge
title_ko: 검의 노래 피해 충전
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Bladesong_Damage_Charge
source_revision: 442216
source_lastmod: '2026-11-28T13:57:05Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack priority (temp)
- Has stack type
- Has status properties
- Conditions
- Patch 8 content
uids:
- BLADESONG_DAMAGE_CHARGE
- BLADESONG_DAMAGE_CHARGE
---

# 검의 노래 피해 충전 (Bladesong Damage Charge)

**검의 노래 피해 충전**

- [검의 노래 절정](../features/actions/bladesong-climax.md)을 사용할 때 적에게 주는 피해를 1d6 [역장](../core-rules/damage-types/force.md)만큼 늘려 주는 충전이다.
- 무기 공격이 아닌 1레벨 이상의 주문을 시전하면 이 충전을 쌓을 수 있다.

## 기술 정보

UID

`BLADESONG_DAMAGE_CHARGE`

[중첩 ID](../core-rules/conditions.md): `BLADESONG_DAMAGE_CHARGE`

[이미 적용된 경우](../core-rules/conditions.md): 지속 시간에 더함

[추가 속성](../core-rules/conditions.md): [FreezeDuration](technical/status-properties-freezeduration.md)

## 비고

- [달빛 광선 이동](../spells/level-2/move-moonbeam.md)이나 [마녀의 화살 발동](../spells/level-0/activate-witch-bolt.md) 같은 일부 재시전 가능 주문은 충전 생성에 포함되지 않는다. 다만 제외 목록이 완전하지는 않아서, [번개 소환 발동](../spells/level-3/activate-call-lightning.md) 같은 다른 무료 재시전은 충전을 *생성한다*.[1]

## 검의 노래 피해 충전의 출처

- [검의 노래](../features/actions/bladesong.md)

## 각주

1. ↑ `Mods/Shared/Scripts/thoth/helpers/CommonConditions.khn`에 있는 `IsRecastSpell()`의 정의에 따름.
