---
id: infested-ettercap
title_en: Infested (Ettercap)
title_ko: 기생충 감염 (에터캡)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Infested_(Ettercap)
source_revision: 446906
source_lastmod: '2026-11-28T13:54:33Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- SPIDER_INFESTATION
- SPIDER_INFESTATION
---

# 기생충 감염 (에터캡) (Infested (Ettercap))

**기생충 감염**

- 작은 거미들이 온몸에 들끓어 매 턴 1d4 관통 피해와 1d4 독 피해를 준다.
- 근접 공격에 맞으면 감염이 공격자에게 퍼진다. 죽으면 감염이 주변의 모든 크리처에게 퍼진다.
- [화염](../core-rules/damage-types/fire.md) 또는 [산성](../core-rules/damage-types/acid.md) 피해로 제거된다.
- [에터캡](../creatures/ettercap-creature.md)이나 거미에게는 해를 주지 않는다.

[질병](technical/diseased-status-group.md)

## 기술 정보

UID

`SPIDER_INFESTATION`

[중첩 ID](../core-rules/conditions.md): `SPIDER_INFESTATION`

[상태 그룹](../core-rules/status-groups.md): [SG_Disease](https://bg3.wiki/wiki/SG_Disease)

[추가 속성](../core-rules/conditions.md): [ApplyToDead](technical/status-properties-applytodead.md)

## 지속 효과: 기생충 감염

[기생충 감염](../features/passive/infested.md)

작은 거미들이 온몸에 들끓어 매 턴 1~4 [관통](../core-rules/damage-types/piercing.md) 및 1~4 [독](../core-rules/damage-types/poison.md) 피해를 준다.

근접 공격에 맞으면 감염이 공격자에게 퍼진다. 죽으면 감염이 주변의 모든 크리처에게 퍼진다.

화염이나 산성으로 제거된다.

[에터캡](../races/ettercap.md)이나 거미에게는 해를 주지 않는다.

## 기생충 감염의 출처

- [기생충 감염](../features/passive/infested.md)
- [거미줄 무덤](../features/actions/gossamer-tomb.md)

## 기생충 감염 상태인 크리처

- [에터캡 (크리처)](../creatures/ettercap-creature.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `SPIDER_INFESTATION`을 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [기생충 감염](infested-bursting-brood.md) | • 작은 거미들이 온몸에 들끓어 매 턴 1d4 관통 피해와 1d4 사령 피해를 준다.<br>• 자신의 턴이 시작될 때 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)을 해 감염을 제거해 볼 수 있다. |
| 기생충 감염 | • 작은 거미들이 온몸에 들끓어 매 턴 1d4 관통 피해와 1d4 독 피해를 준다.<br>• 근접 공격에 맞으면 감염이 공격자에게 퍼진다. 죽으면 감염이 주변의 모든 크리처에게 퍼진다.<br>• [화염](../core-rules/damage-types/fire.md) 또는 [산성](../core-rules/damage-types/acid.md) 피해로 제거된다.<br>• [에터캡](../creatures/ettercap-creature.md)이나 거미에게는 해를 주지 않는다. |
