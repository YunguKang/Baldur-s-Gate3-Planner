---
id: willing-whip
title_en: Willing Whip
title_ko: 자발적 채찍질
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/passive
source_url: https://bg3.wiki/wiki/Willing_Whip
source_revision: 433452
source_lastmod: '2026-11-28T13:23:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Passive item features
- Bugs
- Passive features
uids:
- GOB_PainPriest_Scourge_Passive
---

# 자발적 채찍질 (Willing Whip)

**자발적 채찍질**은 사령 피해에 대한 저항을 부여하지만 근처의 모든 크리처에게 사령 피해를 주는 지속 효과 특성이다.

## 설명

[사령](../../core-rules/damage-types/necrotic.md) 피해에 대한 [저항](../../core-rules/resistances.md)을 부여합니다. 착용자를 포함한 근처 대상에게 추가로 1d6 [사령](../../core-rules/damage-types/necrotic.md)[DRS](../../core-rules/damage-mechanics.md) 피해를 줍니다.

## 기술 정보

UID

`GOB_PainPriest_Scourge_Passive`

스탯 펑터 컨텍스트: `OnDamage`

## 습득 방법

무기로 부여:

- [로비아타의 채찍](../../equipment/weapons/loviatars-scourge.md)

사용하는 크리처:

- [압디락](../../creatures/abdirak.md)

## 비고

- 효과 범위는 명중당한 크리처를 중심으로 하며, 반경은 2 m (7 ft)이다.
- 이 지속 효과가 부여하는 저항 덕분에 착용자는 0~3 [사령](../../core-rules/damage-types/necrotic.md) 피해만 받는다(소수점 이하 피해는 버린다). 하지만 근처 아군은 피해를 온전히 받는다.
- [지옥황혼 갑옷](../../equipment/armour/helldusk-armour.md)은 이 지속 효과로 착용자가 받게 되는 사령 피해를 사실상 모두 무효로 만든다.
- 여러 [강타](../../spells/other/smite.md) 주문이나 [굉음의 칼날](../../spells/level-0/booming-blade.md)처럼 피해를 여러 번 주는 공격은 자발적 채찍질을 여러 번 발동시킨다.
  - 마찬가지로 [호랑이의 피의 갈증](../actions/tigers-bloodlust.md)처럼 여러 크리처를 대상으로 하는 무기 공격은 명중할 때마다 이 지속 효과를 따로 발동시키므로, 착용자와 근처의 모든 크리처가 상당한 피해를 받을 수 있다.
- 이 특성은 생명력이 낮은 적이 뭉쳐 있을 때 특히 유용하다. 그런 적들은 그대로 두면 파티에게 [치명타](../../core-rules/critical-hit.md)를 낼 기회를 많이 얻을 수 있다.
- [2막](../../quests/acts/act-two.md)의 [폐허가 된 전장](../../locations/ruined-battlefield.md) X: 30 Y: 114에서 [그림자 저주에 걸린 큰까마귀](../../creatures/shadow-cursed-raven.md) 떼와 싸울 때 [레이젤](../../creatures/laezel.md)이 파티에 있으면, 이 지속 효과의 효과 범위 피해로 피해를 거의 또는 전혀 받지 않으면서 [군인](../../backgrounds/soldier.md)의 [펜타크러시](../../backgrounds/soldier.md) [고양감](../../core-rules/inspiration.md)을 쉽게 얻을 수 있다.

## 버그

- [번개 충전](../../conditions/lightning-charges.md)이나 ([냉담한 빛의 반지](../../equipment/rings/callous-glow-ring.md)의) [냉담한 빛](callous-glow.md) 같은 일부 피해 라이더는 일반 공격과 자발적 채찍질 효과 양쪽에 더해지므로, 철퇴를 든 착용자도 다치게 한다.
- 이 무기에 맞은 크리처 가까이에 있는 크리처는 매번 피해를 받지만, 효과 범위 반경의 경계에 있는 크리처는 가끔 피해를 받지 않는다. 이는 [참격 곡예 (근접)](../actions/slashing-flourish-melee.md) 같은 넓은 범위 공격에서 특히 두드러진다.
- [쌍수 전문가](dual-wielder.md) 재주로 로비아타의 채찍과 [도리깨](../../equipment/other/flails.md) 또는 [모닝스타](../../equipment/other/morningstars.md)를 쌍수 무기 사용 중일 때, 철퇴 공격이 빗나가면 [끈기](tenacity.md)가 발동해 [타격](../../core-rules/damage-types/bludgeoning.md) 피해를 주고 자발적 채찍질을 발동시킬 수 있다.
