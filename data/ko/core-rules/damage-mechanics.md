---
id: damage-mechanics
title_en: Damage mechanics
title_ko: 피해 메커니즘
translation: {status: draft, translator: fable, glossary: 0.2-draft}
section: core-rules
source_url: https://bg3.wiki/wiki/Damage_mechanics
source_revision: 441506
source_lastmod: '2026-11-26T21:47:36Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
---

# 피해 메커니즘 (Damage mechanics)

|  | 이 문서는 위키 양식에 더 잘 맞도록 교정하거나 형식을 다듬어야 한다. 사유는 명시되지 않았다. |
|---|---|

공격, 주문, 함정 또는 그 밖의 해로운 효과 하나가 여러 번의

피해 굴림

으로 이어지는 경우가 많다. 이 여러 굴림에서 최종 피해를 산출하기는 어려울 수 있는데, 숨겨진 메커니즘이 있기 때문이다. 커뮤니티에서는 이를 흔히 다음과 같이 부른다.

피해 "원천"

그리고

피해 "라이더".

피해 "원천" 대신 피해 "인스턴스"라는 용어를 쓰기도 하지만, 이 문서에서는 피해 원천과 피해 라이더라는 용어만 사용한다. 게임은 무엇이 피해 원천이고 무엇이 피해 라이더인지, 둘이 어떻게 상호작용하는지 플레이어에게 알려 주지 않는다. 이 문서는 피해 원천과 피해 라이더의 메커니즘상 차이와 상호작용 방식을 설명하고, 어떤 효과와 능력이 각 범주에 속하는지 나열한다.

## 피해 원천(DS)과 피해 라이더(DR)

**피해 원천**은 하나 이상의 대상에게 직접 피해를 주는 공격이나 그 밖의 효과다. [무기](../equipment/weapons/weapons.md)로 대상을 타격하는 것, 여러 [주문](../spells/spells.md), [연금술사의 불](https://bg3.wiki/wiki/Alchemist's_Fire) 같은 투척 아이템이 그 예다. 피해 원천은 대개 [행동](resources.md)(예: [수류탄](../items/consumables/grenades.md) 같은 물체 던지기), [추가 행동](resources.md)(예: 쌍수 무기 사용 중 보조 손 무기로 공격하기) 또는 [반응](https://bg3.wiki/wiki/Reaction)(예: [지옥의 질책](https://bg3.wiki/wiki/Hellish_Rebuke) 주문)을 사용해야 한다.

**피해 라이더**는 원천이 주는 피해에 더해지는 것이다. 라이더는 독립적으로 피해를 줄 수 없으며, "올라탈" 수 있는 적용 가능한 피해 원천이 있어야 한다. 피해 라이더의 예로는 워락의 [섬뜩한 파동](../spells/level-0/eldritch-blast.md)이나 무기 공격의 피해에 피해를 더하는 [주술](https://bg3.wiki/wiki/Hex) 주문, 무기에 발라 무기 공격에 추가 피해를 주는 [도포제](../items/consumables/coatings.md), 6레벨 [용의 혈통](https://bg3.wiki/wiki/Draconic_Bloodline)이 알맞은 [피해 유형](damage.md)의 주문에 적용하는 [원소 친화](https://bg3.wiki/wiki/Elemental_Affinity:_Damage), 격노 중인 [바바리안](../classes/barbarian.md)이 무기 공격에 더하는 격노 추가 피해가 있다. 많은 피해 라이더는 지속 효과 특성이나 다른 종류의 버프에서 얻는다. 피해를 주는 효과의 적용 가능한 피해 라이더는 모두 그 효과에 포함된 피해 원천에 적용된다.

## 피해 원천으로 취급되는 피해 라이더(DRS)

위에서 설명한 일반적인 경향을 따르지 않는 피해 라이더도 있다. 이들도 적용되려면 피해 원천에 "올라타야" 하지만, 피해를 계산할 때는 피해 라이더가 아니라 피해 원천으로 취급된다. 즉 이러한 "**피해 원천으로 취급되는 피해 라이더**"는 피해를 일으킨 같은 능력(예: 공격이나 주문)의 일부로서 일반 피해 라이더를 한 번 더 적용시킬 수 있다.

**명예 모드에서는 거의 모든 DRS 효과가 일반 피해 라이더처럼 취급되므로, 명예 모드 플레이어에게는 아래 정보의 상당 부분이 해당되지 않는다. 자세한 내용은 [문서화되지 않은 패치 5 변경 사항](https://bg3.wiki/wiki/Guide:Undocumented_Patch_5_updates#Honour_mode) 참고.**

### 계산 예시

근력 20, [술집 싸움꾼](https://bg3.wiki/wiki/Tavern_Brawler) 재주, [번개 충전](https://bg3.wiki/wiki/Lightning_Charges), [투척의 반지](https://bg3.wiki/wiki/Ring_of_Flinging)를 가진 캐릭터가 [번개 찌르개](https://bg3.wiki/wiki/Lightning_Jabber)로 [주술](https://bg3.wiki/wiki/Hex)의 영향을 받는 대상에게 투척 무기 공격을 한다.

**피해 원천(DS):**

- [번개 찌르개](https://bg3.wiki/wiki/Lightning_Jabber)를 사용한 투척 무기 공격은 1d6(피해 주사위) + 1(무기 강화) + 5(근력 수정치) 관통 피해를 준다

**피해 라이더(DR):**

- [번개 충전](https://bg3.wiki/wiki/Lightning_Charges)은 각 피해 원천에 번개 피해 +1을 더한다
- [투척의 반지](https://bg3.wiki/wiki/Ring_of_Flinging)는 각 피해 원천에 사용한 무기와 같은 유형(이 예시에서는 관통)의 피해 1d4를 더한다.
- [주술](https://bg3.wiki/wiki/Hex)은 각 피해 원천에 사령 피해 1d6을 더한다.
- [술집 싸움꾼](https://bg3.wiki/wiki/Tavern_Brawler)은 투척 무기 공격에 캐릭터의 근력 수정치를 한 번 더 더한다

**피해 원천으로 취급되는 피해 라이더(DRS):**

- [번개 찌르개](https://bg3.wiki/wiki/Lightning_Jabber)의 지속 효과 [투척: 번개 피해](https://bg3.wiki/wiki/Throwing:_Lightning_Damage)가 주는 추가 피해 1d4는 피해 원천으로 취급되는 피해 라이더다. 즉 위에 나열한 모든 피해 라이더를 두 번째로 발동시킨다.

**총 피해 계산:**

적용되는 총 피해를 구하려면 각 DS와 DRS를 놓고, 그 각각에 피해 라이더를 적용한다. 이 예시에서는 창을 던지는 일반 피해 원천에 모든 피해 라이더를 더해 계산한 다음, [번개 찌르개](https://bg3.wiki/wiki/Lightning_Jabber)의 추가 번개 피해에 모든 피해 라이더를 다시 적용해 계산한다.

[번개 찌르개](https://bg3.wiki/wiki/Lightning_Jabber)를 던질 때의 추가 번개 피해를 *DRS*로 취급하면, 위 상황의 피해 굴림은 (저항을 무시하고) 평균 총 36의 피해를 내며 계산은 다음과 같다.

- 1d6(평균 3.5)(무기 피해 주사위) + 1(무기 강화) + 5(근력 수정치) [관통](https://bg3.wiki/wiki/Piercing), [번개 찌르개](https://bg3.wiki/wiki/Lightning_Jabber) 투척 무기 공격, [DS]
  - [투척의 반지](https://bg3.wiki/wiki/Ring_of_Flinging)의 [관통](https://bg3.wiki/wiki/Piercing) 피해 +1d4(평균 2.5), [DR]
  - [번개 충전](https://bg3.wiki/wiki/Lightning_Charges)의 [번개](../unsorted/lightning.md) 피해 +1, [DR]
  - [주술](https://bg3.wiki/wiki/Hex)의 [사령](https://bg3.wiki/wiki/Necrotic) 피해 +1d6(평균 3.5), [DR]
  - 근력 20인 캐릭터의 [술집 싸움꾼](https://bg3.wiki/wiki/Tavern_Brawler)에 의한 [관통](https://bg3.wiki/wiki/Piercing) 피해 +5, [DR]

- [번개 찌르개](https://bg3.wiki/wiki/Lightning_Jabber)를 던질 때의 추가 효과에 의한 [번개](../unsorted/lightning.md) 피해 +1d4(평균 2.5), [DRS]
  - [투척의 반지](https://bg3.wiki/wiki/Ring_of_Flinging)의 [관통](https://bg3.wiki/wiki/Piercing) 피해 +1d4(평균 2.5), [DR]
  - [번개 충전](https://bg3.wiki/wiki/Lightning_Charges)의 [번개](../unsorted/lightning.md) 피해 +1, [DR]
  - [주술](https://bg3.wiki/wiki/Hex)의 [사령](https://bg3.wiki/wiki/Necrotic) 피해 +1d6(평균 3.5), [DR]
  - 근력 20인 캐릭터의 [술집 싸움꾼](https://bg3.wiki/wiki/Tavern_Brawler)에 의한 [관통](https://bg3.wiki/wiki/Piercing) 피해 +5, [DR]

이 사소한 차이가 미치는 영향을 보여 주는 *가상의* 상황으로, 위 상황에서 [번개 찌르개](https://bg3.wiki/wiki/Lightning_Jabber)를 던질 때의 추가 번개 피해가 DR로 취급된다고 가정해 보자. 이 *가상의* 상황에서 위 피해 굴림은 (저항을 무시하고) 평균 총 24의 피해를 내며 계산은 다음과 같다.

- 1d6(평균 3.5)(무기 피해 주사위) + 1(무기 강화) + 5(근력 수정치) [관통](https://bg3.wiki/wiki/Piercing), [번개 찌르개](https://bg3.wiki/wiki/Lightning_Jabber) 투척 무기 공격, [DS]
  - [투척의 반지](https://bg3.wiki/wiki/Ring_of_Flinging)의 [관통](https://bg3.wiki/wiki/Piercing) 피해 +1d4(평균 2.5), [DR]
  - [번개 충전](https://bg3.wiki/wiki/Lightning_Charges)의 [번개](../unsorted/lightning.md) 피해 +1, [DR]
  - [주술](https://bg3.wiki/wiki/Hex)의 [사령](https://bg3.wiki/wiki/Necrotic) 피해 +1d6(평균 3.5), [DR]
  - 근력 20인 캐릭터의 [술집 싸움꾼](https://bg3.wiki/wiki/Tavern_Brawler)에 의한 [관통](https://bg3.wiki/wiki/Piercing) 피해 +5, [DR]
  - [번개 찌르개](https://bg3.wiki/wiki/Lightning_Jabber)를 던질 때의 추가 효과에 의한 [번개](../unsorted/lightning.md) 피해 +1d4(평균 2.5), 이것이 일반적인 피해 라이더로 취급되는 *가상의* 상황 [DR]

이것은 기본 원리를 보여 주기 위한 간단한 예시다. 여러 DR과 DRS 효과를 조합하면 한 번의 공격으로 수백(조건이 갖춰진 극단적인 경우에는 수천 이상)의 피해를 줄 수 있다.

## DRS 효과

다음은 DRS 효과가 있는 아이템과 능력, 그리고 해당 DRS 효과의 목록이다. *아래 효과 대부분은 명예 모드 난이도에서는 일반 피해 라이더로 취급되는 것으로 보이므로, 아래 표는 다른 난이도 설정에만 적용해야 한다.*

| 아이템 | 획득 막 | 관련 효과 | 비고 |
|---|---|---|---|
| [산성 화살](https://bg3.wiki/wiki/Arrow_of_Acid) | 모든 막 | 무기 피해 + 2d4 [산성](https://bg3.wiki/wiki/Acid) 피해를 준다 ([민첩 내성 굴림](https://bg3.wiki/wiki/Saving_Throw)으로 무효화). 영구적인 [산성](https://bg3.wiki/wiki/Acid_(surface)) 표면을 만든다. | 해당 없음 |
| [화염 화살](https://bg3.wiki/wiki/Arrow_of_Fire) | 모든 막 | 무기 피해 + 2d4 [화염](../unsorted/fire.md) 피해를 준다 ([민첩 내성 굴림](https://bg3.wiki/wiki/Saving_Throw)으로 무효화). 2턴 동안 [화염](https://bg3.wiki/wiki/Fire_(surface)) 표면을 만든다. | 해당 없음 |
| [얼음 화살](https://bg3.wiki/wiki/Arrow_of_Ice) | 모든 막 | 무기 피해 + 2d4 [냉기](../unsorted/cold.md) 피해를 준다 ([민첩 내성 굴림](https://bg3.wiki/wiki/Saving_Throw)으로 무효화). 2턴 동안 [얼음](https://bg3.wiki/wiki/Ice)을 만든다. | 해당 없음 |
| [번개 화살](https://bg3.wiki/wiki/Arrow_of_Lightning) | 모든 막 | 무기 피해 + 2d4 [번개](../unsorted/lightning.md) 피해를 준다 ([민첩 내성 굴림](https://bg3.wiki/wiki/Saving_Throw)으로 무효화). | 해당 없음 |
| [준비 태세](https://bg3.wiki/wiki/Prepared) | 모든 막 | [이동](https://bg3.wiki/wiki/Movement_Speed) 6 m / 20 ft를 소모해, 턴이 끝날 때까지 무기 공격이 명중할 때마다 추가 물리 피해(최소 1)를 준다. | 모든 [대형 도끼](https://bg3.wiki/wiki/Greataxes)에서 사용할 수 있는 [무기 행동](https://bg3.wiki/wiki/Weapon_Actions). 짧은 휴식 때 재충전된다 |
| [암살자의 손길](https://bg3.wiki/wiki/Assassin's_Touch) | 1막 | **죽음 같은 잠:** [의식 불명](../conditions/knocked-out.md) 또는 [수면](../conditions/sleeping.md) 상태인 크리처에게 추가로 **1d4 [사령](https://bg3.wiki/wiki/Necrotic)** 피해를 준다. | 해당 없음 |
| [깊은 굴착자: 깊이 파기](https://bg3.wiki/wiki/Deep_Delver) | 1막 | 명중 시 **파쇄**를 건다. **파쇄** 상태인 대상을 공격하면 추가로 1d4 [관통](https://bg3.wiki/wiki/Piercing) 피해를 준다. | 해당 없음 |
| [용의 손아귀: 산 채로 불태우기](https://bg3.wiki/wiki/Dragon's_Grasp) | 1막 | [연소](../conditions/burning.md) 상태인 대상에게 추가로 1d4 [참격](https://bg3.wiki/wiki/Slashing) 피해를 준다. | 여러 번 적용될 수 있다. |
| [박멸자의 도끼: 애완동물의 재앙](https://bg3.wiki/wiki/Exterminator's_Axe) | 1막 | 식물, 곤충 또는 소형 크리처에게 추가로 1d6 [화염](../unsorted/fire.md) 피해를 준다. | 해당 없음 |
| [불지피개: 산 채로 불태우기](https://bg3.wiki/wiki/Firestoker) | 1막 | [연소](../conditions/burning.md) 상태인 대상에게 추가로 1d4 [관통](https://bg3.wiki/wiki/Piercing) 피해를 준다. | 여러 번 적용될 수 있다. |
| [호피: 활력의 일격](https://bg3.wiki/wiki/Hoppy) | 1막 | **활력의 일격:** 적을 강타해 상처를 입히고 자신의 부상을 치유합니다. 명중 시 [생명력](hit-points.md)을 1d6 치유합니다. [숙련 보너스](https://bg3.wiki/wiki/Proficiency_Bonus)만큼 추가 [사령](https://bg3.wiki/wiki/Necrotic) 피해를 줍니다. | 이 무기 고유의 [무기 행동](https://bg3.wiki/wiki/Weapon_Actions)이다. 다른 모든 무기 행동과 마찬가지로 짧은 휴식 때 재충전된다. |
| [로비아타의 채찍: 자발적 채찍질](https://bg3.wiki/wiki/Loviatar's_Scourge) | 1막 | **자발적 채찍질:** [사령](https://bg3.wiki/wiki/Necrotic) 피해에 대한 저항을 부여한다. 사용자를 포함한 주변 대상에게 추가로 1d6 [사령](https://bg3.wiki/wiki/Necrotic) 피해를 준다. | 이 피해는 기본 무기 공격에 적용되는 여러 피해 라이더의 혜택을 받지 못한다. 예를 들어 강타 공격의 일부로 사용할 때, 주문에 적용되는 추가 피해는 자발적 채찍질 능력이 주는 피해에 적용되지 않는다. |
| [의식 단검: 피의 희생](https://bg3.wiki/wiki/Ritual_Dagger) | 1막 | **피의 희생:** 고통은 힘으로 가는 길입니다. 1d4 [참격](https://bg3.wiki/wiki/Slashing) 피해를 받고 [명중 굴림](attacks.md)과 [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)에 +1d4 보너스를 받습니다. | 스스로 입는 피해에 피해 라이더가 적용된다. |
| [첫 피의 소검](https://bg3.wiki/wiki/Shortsword_of_First_Blood) | 1막 | **온전한 자 꺾기:** 생명력이 가득 찬 대상에게 추가로 1d8 [관통](https://bg3.wiki/wiki/Piercing) 피해를 준다. | 대상의 생명력이 최대여야 한다. 이 무기 자체로 하는 공격에만 적용된다. |
| [폭발 펜던트: 번개 폭발](https://bg3.wiki/wiki/The_Blast_Pendant) | 1막 | **번개 폭발:** [긴 휴식](https://bg3.wiki/wiki/Long_Rest)당 한 번, 추가 행동으로 혈관 속의 전기를 집중시킬 수 있습니다. 다음 번개 주문이나 소마법이 남은 [번개 충전](https://bg3.wiki/wiki/Lightning_Charges)만큼 추가 [번개](../unsorted/lightning.md) 번개 피해를 줍니다. 명중 시 번개 충전을 모두 소모합니다. | 긴 휴식당 한 번 사용할 수 있으며 번개 주문이나 소마법에만 적용된다. |
| [매우 무거운 대형 도끼: 거대한 가르기](https://bg3.wiki/wiki/Very_Heavy_Greataxe) | 1막 또는 2막 | **거대한 가르기:** 온 힘을 다해 무기를 휘두릅니다. 여러 대상을 공격할 수 있지만 [균형 상실](https://bg3.wiki/wiki/Off_Balance) 상태가 됩니다. | 이 무기 고유의 [무기 행동](https://bg3.wiki/wiki/Weapon_Actions)이다. 다른 모든 무기 행동과 마찬가지로 짧은 휴식 때 재충전된다. |
| [피 묻은 대형 도끼: 끈질긴 복수](https://bg3.wiki/wiki/Blooded_Greataxe) | 1막 | 사용자의 [생명력](hit-points.md)이 50% 이하이면 추가로 1d4 [참격](https://bg3.wiki/wiki/Slashing) 피해를 준다. | 해당 없음 |
| [팔라 알루브: 비명](https://bg3.wiki/wiki/Phalar_Aluve) | 1막 | 6m 범위 안의 모든 적은 매력, 지혜, 지능 내성 굴림에 1d4 페널티를 받는다. 영향을 받은 크리처는 추가로 1d4 [천둥](https://bg3.wiki/wiki/Thunder) 피해를 받는다. 장착을 해제하면 검은 비명을 멈춘다. | 이 무기 고유의 [무기 행동](https://bg3.wiki/wiki/Weapon_Actions)이다. 다른 모든 무기 행동과 마찬가지로 짧은 휴식 때 재충전된다. |
| [영혼파괴자 대검: 영혼파괴자](https://bg3.wiki/wiki/Soulbreaker_Greatsword) | 1막 | **영혼파괴자:** 적의 육체와 영혼을 찢어 추가로 4 [정신](https://bg3.wiki/wiki/Psychic) 피해를 주고, [기절](https://bg3.wiki/wiki/Stunned_(condition))시킬 수도 있습니다. | 이 무기 고유의 [무기 행동](https://bg3.wiki/wiki/Weapon_Actions)이다. 다른 모든 무기 행동과 마찬가지로 짧은 휴식 때 재충전된다. |
| [번개 찌르개](https://bg3.wiki/wiki/Lightning_Jabber) | 2막 | **투척: 번개 피해:** 대상에게 던지면 추가로 1d4 [번개](../unsorted/lightning.md) 피해를 준다. | 던졌을 때만 작동한다. |
| [정신과 육체의 분쇄자: 정신 강철의 거장](https://bg3.wiki/wiki/Render_of_Mind_and_Body) | 2막 | 사용자가 [이점](advantage.md)을 받고 공격하면 추가로 1d8 [정신](https://bg3.wiki/wiki/Psychic) 피해를 준다 | 이 무기 자체로 하는 공격에만 적용된다. |
| [쥐 방망이](https://bg3.wiki/wiki/Rat_Bat) | 2막 | 이름 없는 능력이 모든 일반 공격에 1d6 [관통](https://bg3.wiki/wiki/Piercing)을 더한다 | 기본 무기는 타격 피해를 주지만 DRS는 관통 피해를 준다 |
| [달빛 글레이브: 달빛 나비](https://bg3.wiki/wiki/Moonlight_Glaive) | 2막 | **달빛 나비:** 적을 타격해 달처럼 창백한 환영 나비 떼를 불러내고, 대상에 대한 공격에 [이점](advantage.md)을 얻습니다. [숙련 보너스](https://bg3.wiki/wiki/Proficiency_Bonus)만큼 추가 [정신](https://bg3.wiki/wiki/Psychic) 피해를 줍니다. 대상이 환영에서 멀어지면 1d6 [정신](https://bg3.wiki/wiki/Psychic) 피해를 받습니다. | 이 무기 고유의 [무기 행동](https://bg3.wiki/wiki/Weapon_Actions)이다. 다른 모든 무기 행동과 마찬가지로 짧은 휴식 때 재충전된다. |
| [주먹에 취한 녀석](https://bg3.wiki/wiki/Punch-Drunk_Bastard) | 2막 | **술꾼의 격노:** [알코올](https://bg3.wiki/wiki/Alcohol_(condition)) 상태일 때 [명중 굴림](attacks.md)에 [이점](advantage.md)을 받습니다. 또한 공격할 때마다 폭발을 일으켜 3m / 10ft에 1d4 [천둥](https://bg3.wiki/wiki/Thunder) 피해를 줍니다. | 이 피해는 기본 무기 공격에 적용되는 여러 피해 라이더의 혜택을 받지 못한다. 예를 들어 강타 공격의 일부로 사용할 때, 주문에 적용되는 추가 피해는 술꾼의 격노 능력이 주는 피해에 적용되지 않는다. |
| [심판관의 시미터: 그림자에 젖은 일격](https://bg3.wiki/wiki/Justiciar's_Scimitar) | 2막 | **그림자에 젖은 일격:** 적을 타격하며 피해에 [숙련 보너스](https://bg3.wiki/wiki/Proficiency_Bonus)를 더합니다. 또한 공격이 명중하면 추가로 1d6 [정신](https://bg3.wiki/wiki/Psychic) 피해를 줍니다. 이 공격은 은폐를 깨지 않습니다. | 이 무기 고유의 [무기 행동](https://bg3.wiki/wiki/Weapon_Actions)이다. 다른 모든 무기 행동과 마찬가지로 짧은 휴식 때 재충전된다. |
| [생명력 강탈의 검](https://bg3.wiki/wiki/Sword_of_Life_Stealing) | 2막 | [치명타](critical-hit.md) 시 대상이 구조물이나 언데드가 아니라면 추가로 10 [사령](https://bg3.wiki/wiki/Necrotic) 피해를 받는다. 또한 [임시 생명력](https://bg3.wiki/wiki/Temporary_Hit_Points) 10을 얻는다. | 생명력 강탈 치명타 지속 효과는, 설명은 모든 치명타에 작동하는 것처럼 읽히지만 생명력 강탈의 검으로 치명타를 낼 때만 작동하도록 코딩되어 있다. |
| [언데드의 파멸: 불경한 징벌](https://bg3.wiki/wiki/The_Undead_Bane) | 3막 | **불경한 징벌:** 굴복시키는 분노로 타격하며 피해 굴림에 [숙련 보너스](https://bg3.wiki/wiki/Proficiency_Bonus)를 더합니다. [악마](../races/fiend.md)나 [언데드](https://bg3.wiki/wiki/Undead) 크리처에 명중하면 추가로 2d6 [참격](https://bg3.wiki/wiki/Slashing) 피해를 주고 [억압](../conditions/bane-condition.md)을 걸 수도 있습니다. 언데드와 [구조물](https://bg3.wiki/wiki/Construct)은 [출혈](../conditions/bleeding.md)하지 않습니다. | 이 무기 고유의 [무기 행동](https://bg3.wiki/wiki/Weapon_Actions)이다. 다른 모든 무기 행동과 마찬가지로 짧은 휴식 때 재충전된다. 이 무기의 언데드 및 악마 대상 특수 추가 피해는 무기의 기본 피해와 불경한 징벌 무기 행동이 주는 피해 양쪽에 적용된다. |
| [분화구 살점 장갑: 분화구 같은 상처](https://bg3.wiki/wiki/Craterflesh_Gloves) | 3막 | [치명타](critical-hit.md)를 낼 때마다 추가로 1d6 [역장](https://bg3.wiki/wiki/Force) 피해를 준다. | 해당 없음 |
| [추적자 장갑: 속임수 공격](https://bg3.wiki/wiki/Stalker_Gloves) | 3막 | [암습](https://bg3.wiki/wiki/Sneak_Attack_(Melee))이 추가로 1d4 [역장](https://bg3.wiki/wiki/Force) 피해를 준다 | 해당 없음 |
| [지옥불 대형 도끼: 지옥화염 가르기](https://bg3.wiki/wiki/Hellfire_Greataxe) | 3막 | **지옥화염 가르기:** 지옥의 화염을 내뿜으며 적을 타격합니다. 내성 성공 시: 대상은 절반의 피해를 받습니다. 지옥불은 [화염](../unsorted/fire.md) 피해에 대한 [저항](damage.md)과 [면역](damage.md)을 무시합니다. | 이 무기 고유의 [무기 행동](https://bg3.wiki/wiki/Weapon_Actions)이다. 다른 모든 무기 행동과 마찬가지로 짧은 휴식 때 재충전된다. 이 무기 행동은 주문에 추가 피해를 더하는 효과에 대해 주문으로 간주된다. 추가 피해는 기본 무기 피해와 추가 화염 피해에 각각 따로 적용된다. |
| [신성한 별: 여명 폭발 타격](https://bg3.wiki/wiki/The_Sacred_Star) | 3막 | **여명 폭발 타격:** [숙련 보너스](https://bg3.wiki/wiki/Proficiency_Bonus)만큼 추가 [광휘](https://bg3.wiki/wiki/Radiant) 피해를 줍니다. 명중 시 주위 3m / 10ft 범위에 빛이 터져 나옵니다. 빛 속의 적은 난이도 13 [건강](abilities/constitution.md) [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)에 성공하지 못하면 [실명](../conditions/blinded.md) 상태가 됩니다. | 이 무기 고유의 [무기 행동](https://bg3.wiki/wiki/Weapon_Actions)이다. 다른 모든 무기 행동과 마찬가지로 짧은 휴식 때 재충전된다. |
| [발두란의 거인 학살자: 큰 놈 쓰러뜨리기](https://bg3.wiki/wiki/Balduran's_Giantslayer) | 3막 | [숙련 보너스](https://bg3.wiki/wiki/Proficiency_Bonus)만큼 추가 피해를 준다. 명중 시 대형, 거대형, 초대형 크리처는 추가로 2d6 [참격](https://bg3.wiki/wiki/Slashing) 피해를 받고 [근력](abilities/strength.md) [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)에 성공하지 못하면 [넘어짐](https://bg3.wiki/wiki/Prone_(condition)) 상태가 된다. | 이 무기 고유의 [무기 행동](https://bg3.wiki/wiki/Weapon_Actions)이다. 다른 모든 무기 행동과 마찬가지로 짧은 휴식 때 재충전된다. |
| [진홍빛 장난: 붉은 핏줄의 야만](https://bg3.wiki/wiki/Crimson_Mischief) | 3막 | (주 무기 손에 들었을 때만) [이점](advantage.md)을 받고 공격하면 대상이 추가로 7 [관통](https://bg3.wiki/wiki/Piercing) 피해를 받는다. | 기본 공격의 피해 원천 대부분에 적용된다. 레인저의 거한 학살자 능력 등 일부 DRS에는 적용되지 않는다. |
| [결투가의 특권: 시드는 베기](https://bg3.wiki/wiki/Duellist's_Prerogative) | 3막 | (주 무기 손에 들었을 때만) 근접 무기로 명중하면 [반응](https://bg3.wiki/wiki/Reaction)을 사용해 [숙련 보너스](https://bg3.wiki/wiki/Proficiency_Bonus)만큼 추가 [사령](https://bg3.wiki/wiki/Necrotic) 피해를 준다. | 해당 없음 |
| [니룰나: 미풍의 연결](https://bg3.wiki/wiki/Nyrulna) | 3막 | **미풍의 연결:** 이 무기는 던지면 손으로 돌아옵니다. 이 삼지창은 강제로 떨어뜨리게 할 수 없습니다. 던지면 대상을 중심으로 6m/20ft 범위에 폭발을 일으켜 3d4 [천둥](https://bg3.wiki/wiki/Thunder) 피해를 줍니다. | 던졌을 때만 작동한다. 이 피해는 기본 무기 공격에 적용되는 여러 피해 라이더의 혜택을 받지 못한다. |
| [아스트랄계의 은검: 영혼파괴자](https://bg3.wiki/wiki/Silver_Sword_of_the_Astral_Plane) | 1막 또는 3막 | **영혼파괴자:** 적의 육체와 영혼을 찢어 추가로 4 [정신](https://bg3.wiki/wiki/Psychic) 피해를 주고, [기절](https://bg3.wiki/wiki/Stunned_(condition))시킬 수도 있습니다. | 이 무기 고유의 [무기 행동](https://bg3.wiki/wiki/Weapon_Actions)이다. 다른 모든 무기 행동과 마찬가지로 짧은 휴식 때 재충전된다. |

| 클래스 | 획득 레벨 | 관련 효과 | 비고 |
|---|---|---|---|
| [로그](../classes/rogue.md) | 1 | [암습](https://bg3.wiki/wiki/Sneak_Attack_(Melee)): [이점](advantage.md)을 가진 적에게 추가로 1d6 피해를 줍니다. 대상의 `1.5m / 5ft` 이내에 아군이 있고 [불리점](advantage.md)이 없을 때도 암습을 사용할 수 있습니다. | 암습은 자동 반응을 사용할 때만 피해 원천으로 취급된다. 암습 행동을 사용하면 피해 라이더로 취급된다. |
| [팔라딘](../classes/paladin.md) | 2 | [신성한 강타](https://bg3.wiki/wiki/Divine_Smite): 타격할 때 무기에서 신성한 힘이 뿜어져 나와 추가로 2d8 [광휘](https://bg3.wiki/wiki/Radiant) 피해를 줍니다. 악마와 언데드에게는 추가로 1d8 [광휘](https://bg3.wiki/wiki/Radiant) 피해를 줍니다. | 해당 없음 |
| [사냥꾼](../classes/subclasses/hunter.md) | 3 | [거한 학살자](https://bg3.wiki/wiki/Colossus_Slayer): 턴당 한 번, 대상의 생명력이 최대치보다 낮으면 무기 공격이 추가로 1d8 [물리](https://bg3.wiki/wiki/Physical) 피해를 줍니다 | 공격 중 이를 발동시키는 부분의 피해 원천마다 여러 번 적용될 수 있다. 공격 전체일 수도 있고 일부일 수도 있다. |
| [클레릭](../classes/cleric.md) | 8 | [신성한 일격](https://bg3.wiki/wiki/Divine_Strike): 턴당 한 번, 무기 피해에 더해 1d8 피해를 줍니다(피해 유형은 클레릭 권역에 따라 다름). | [전쟁 권역](https://bg3.wiki/wiki/War_Domain)의 1d8 [물리](https://bg3.wiki/wiki/Physical) 변형은 반응으로 발동될 때만 피해 원천으로 취급된다. [신성한 일격](https://bg3.wiki/wiki/Divine_Strike)의 다른 모든 변형은 반응으로 사용하든 직접 사용하든 피해 원천으로 작동한다. |
| [그림자의 길](https://bg3.wiki/wiki/Way_of_Shadow) | 11 | [그림자 일격](https://bg3.wiki/wiki/Shadow_Strike): 숨음 상태에서 적에게 순간이동해, 그림자 자체의 스멀거리는 정신적 흉포함으로 타격하여 추가로 3d8 [정신](https://bg3.wiki/wiki/Psychic) 피해를 줍니다. | 해당 없음 |
| [워락](../classes/warlock.md) | 12 | [생명 흡수자](https://bg3.wiki/wiki/Lifedrinker): 근접 공격이 [매력](abilities/charisma.md) 수정치만큼 추가 사령 피해를 줍니다. | 해당 없음 |

| 능력 | 능력 종류 | 관련 효과 | 비고 |
|---|---|---|---|
| [섬뜩한 파동](../spells/level-0/eldritch-blast.md) | 소마법 | 탁탁 튀는 에너지 광선을 불러냅니다. 대상에게 1d10 [역장](https://bg3.wiki/wiki/Force) 피해를 줍니다. 이 소마법은 레벨 5와 10에 광선을 하나씩 더 발사합니다. | 발사하는 광선마다 피해 원천이 하나씩 있다. |
| [올가미 타격 (근접)](https://bg3.wiki/wiki/Ensnaring_Strike_(Melee)) 및 [올가미 타격 (원거리)](https://bg3.wiki/wiki/Ensnaring_Strike_(Ranged)) | 1레벨 [주문](../spells/spells.md) | 공격이 가시 덩굴을 소환해 무기 피해를 주고 대상을 [속박](../conditions/ensnared-ensnaring-strike.md)할 수도 있습니다. 속박된 크리처는 이동할 수 없고 매 턴 시작 시 1d6 [관통](https://bg3.wiki/wiki/Piercing) 피해를 받습니다. 아군이 [돕기 행동](../features/actions/help.md)을 사용해 덩굴을 뜯어내려 할 수 있습니다. | 올가미 타격는 주문 기반 추가 피해가 무기 기반 피해 라이더와 함께 원천으로서 따라붙게 한다. 대부분의 피해 라이더는 지속 피해에 적용되지 않는다. |
| [가시 우박](https://bg3.wiki/wiki/Hail_of_Thorns) | 1레벨 [주문](../spells/spells.md) | 가시를 일제히 쏩니다. 가시는 무기 피해 [물리](https://bg3.wiki/wiki/Physical)를 주고 폭발해, 대상과 주변 크리처에게 추가로 1d10 [관통](https://bg3.wiki/wiki/Piercing) 피해를 줍니다. | 최초 명중과 폭발은 별개의 피해 원천이다. |
| [사냥꾼의 표식](https://bg3.wiki/wiki/Hunter's_Mark) | 1레벨 [주문](../spells/spells.md) | 크리처를 사냥감으로 표시해, 무기 공격으로 명중할 때마다 추가로 1d6 [물리](https://bg3.wiki/wiki/Physical) 피해를 줍니다. | 투척 무기 공격과 함께 사용할 때만 해당한다. |
| [얼음 칼](../spells/level-1/ice-knife.md) | 1레벨 [주문](../spells/spells.md) | 얼음 조각을 던져 1d10 [관통](https://bg3.wiki/wiki/Piercing) 피해를 줍니다. 조각은 폭발해 근처의 모두에게 2d6 [냉기](../unsorted/cold.md) 피해를 줍니다. [얼음](https://bg3.wiki/wiki/Ice) 표면을 남깁니다. 빗나가도 얼음 조각은 폭발합니다. | 관통 피해와 냉기 피해는 별개의 피해 원천이다. |
| [마법 화살](../spells/level-1/magic-missile.md) | 1레벨 [주문](../spells/spells.md) | 마법 역장으로 된 화살 **세** 발을 만들어, 각각 대상에게 1d4 + 1 [역장](https://bg3.wiki/wiki/Force) 피해를 줍니다. 화살은 항상 대상에 명중하며 각각 따로 대상을 지정할 수 있습니다. | 발사하는 화살 각각이 별개의 피해 원천이다. |
| [타오르는 강타](https://bg3.wiki/wiki/Searing_Smite) | 1레벨 [주문](../spells/spells.md) | 무기가 백열하는 빛으로 타오릅니다. 무기 피해에 더해 추가로 1d6 [화염](../unsorted/fire.md) 피해를 주고 대상에게 [타오르는 강타](https://bg3.wiki/wiki/Searing_Smite_(condition)) 표식을 남깁니다. **타오르는 강타** 상태인 대상은 [건강](abilities/constitution.md) [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)에 성공할 때까지 매 턴 1d6 [화염](../unsorted/fire.md) 피해를 받습니다. | 무기 피해와 추가 화염 피해는 별개의 피해 원천이다. 타오르는 강타는 주문 기반 추가 피해가 무기 기반 피해 라이더와 함께 원천으로서 따라붙게 한다. 대부분의 피해 라이더는 지속 피해에 적용되지 않는다. |
| [천둥의 강타](https://bg3.wiki/wiki/Thunderous_Smite) | 1레벨 [주문](../spells/spells.md) | 타격할 때 무기가 천둥소리를 울려 대상을 3 m (10 ft) 밀어내고 [넘어짐](../conditions/prone.md) 상태로 만들 수도 있습니다. 또한 무기가 추가로 2d6 [천둥](https://bg3.wiki/wiki/Thunder) 피해를 줍니다. | 무기 피해와 추가 천둥 피해는 별개의 피해 원천이다. 천둥의 강타는 주문 기반 추가 피해가 무기 기반 피해 라이더와 함께 원천으로서 따라붙게 한다. |
| [마녀의 화살](https://bg3.wiki/wiki/Witch_Bolt) | 1레벨 [주문](../spells/spells.md) | 번개 줄기로 자신과 대상을 연결합니다. 매 턴 발동해 추가로 1d12 [번개](../unsorted/lightning.md) 피해를 줍니다. | 추가 발동은 대부분의 피해 라이더가 적용되며 별개의 피해 원천이다. |
| [분노의 강타](https://bg3.wiki/wiki/Wrathful_Smite) | 1레벨 [주문](../spells/spells.md) | 타격할 때 무기가 분노를 흡수해 대상을 [공포](../conditions/frightened.md)에 빠뜨릴 수도 있습니다. 또한 무기가 추가로 1d6 [정신](https://bg3.wiki/wiki/Psychic) 피해를 줍니다. | 무기 피해와 추가 정신 피해는 별개의 피해 원천이다. 분노의 강타는 주문 기반 추가 피해가 무기 기반 피해 라이더와 함께 원천으로서 따라붙게 한다. |
| [낙인의 강타](https://bg3.wiki/wiki/Branding_Smite) | 2레벨 [주문](../spells/spells.md) | 타격할 때 무기가 아스트랄 광채로 빛나며 대상에게 빛의 표식을 남겨 [투명](https://bg3.wiki/wiki/Invisible) 상태가 되지 못하게 할 수도 있습니다. 또한 무기가 추가로 2d6 [광휘](https://bg3.wiki/wiki/Radiant) 피해를 줍니다. | 무기 피해와 추가 광휘 피해는 별개의 피해 원천이다. 낙인의 강타는 주문 기반 추가 피해가 무기 기반 피해 라이더와 함께 원천으로서 따라붙게 한다. |
| [금속 가열](https://bg3.wiki/wiki/Heat_Metal) | 2레벨 [주문](../spells/spells.md) | 금속 [무기](../equipment/weapons/weapons.md)나 [갑옷](../equipment/armour/armour.md)을 벌겋게 달궈, 닿아 있는 크리처가 그것을 놓거나 [명중 굴림](attacks.md)과 [능력 판정](abilities.md)에 [불리점](advantage.md)을 받게 합니다. 크리처가 금속 방어구만 착용하고 있다면 항상 불리점을 받습니다. 크리처가 여전히 금속에 닿아 있으면, 이후 턴에 [추가 행동](resources.md)으로 [금속 가열 재적용](https://bg3.wiki/wiki/Reapply_Heat_Metal)을 사용해 다시 2d8 [화염](../unsorted/fire.md) 피해를 주고 크리처가 놓거나 불리점을 받게 할 수 있습니다. | 추가 발동은 대부분의 피해 라이더가 적용되며 별개의 피해 원천이다. |
| [작열 광선](https://bg3.wiki/wiki/Scorching_Ray) | 2레벨 [주문](../spells/spells.md) | 화염 광선 **3**개를 쏩니다. 각 광선은 2d6 [화염](../unsorted/fire.md) 피해를 줍니다. | 각 광선은 별개의 피해 원천이다. |
| [실명의 강타](https://bg3.wiki/wiki/Blinding_Smite) | 3레벨 [주문](../spells/spells.md) | 천상의 섬광을 일으켜 대상을 [실명](../conditions/blinded.md)시킬 수도 있습니다. 또한 무기가 추가로 3d8 [광휘](https://bg3.wiki/wiki/Radiant) 피해를 줍니다. | 무기 피해와 추가 광휘 피해는 별개의 피해 원천이다. 실명의 강타는 주문 기반 추가 피해가 무기 기반 피해 라이더와 함께 원천으로서 따라붙게 한다. |
| [번개 소환](https://bg3.wiki/wiki/Call_Lightning) | 3레벨 [주문](../spells/spells.md) | 번개를 불러 내려 사거리와 효과 범위 안의 모든 대상에게 3d10 [번개](../unsorted/lightning.md) 피해를 줍니다. | 추가 발동은 대부분의 피해 라이더가 적용되며 별개의 피해 원천이다. |
| [번개 화살](https://bg3.wiki/wiki/Lightning_Arrow) | 3레벨 [주문](../spells/spells.md) | 이 주문으로 시전자는 명중 시 터지는 전기 화살을 쏘아 주변 크리처에게 추가 번개 피해를 줄 수 있다. | 최초 명중과 폭발은 별개의 피해 원천이다. |
| [얼음 폭풍](https://bg3.wiki/wiki/Ice_Storm) | 4레벨 [주문](../spells/spells.md) | 우박과 얼음의 폭풍을 하늘에서 쏟아지게 해 땅을 뒤덮고 범위 안의 모든 물체와 크리처를 타격하여 [타격](https://bg3.wiki/wiki/Bludgeoning) 및 [냉기](../unsorted/cold.md) 피해를 줍니다. 또한 2턴 동안 지속되는 [얼음](https://bg3.wiki/wiki/Ice) 표면을 만듭니다. | 타격 피해와 냉기 피해는 별개의 피해 원천이다. |
| [전략 교과: 전쟁의 기예](https://bg3.wiki/wiki/Curriculum_of_Strategy:_Artistry_of_War) | 5레벨 [주문](../spells/spells.md) | 전략의 대가 6명의 환영을 소환합니다. 각 환영은 선택한 대상을 타격해 2d6 + 6 [역장](https://bg3.wiki/wiki/Force) 피해를 줍니다(총 12d6 + 36 [역장](https://bg3.wiki/wiki/Force)). | 여섯 환영 각각이 별개의 피해 원천이다. |
| [파괴의 파도](https://bg3.wiki/wiki/Destructive_Wave) | 5레벨 [주문](../spells/spells.md) | 신성하거나 사악한 천둥의 충격파를 일으켜 주변 크리처에게 피해를 주고 [넘어짐](../conditions/prone.md) 상태로 만들 수도 있습니다. 이 주문은 5d6 [천둥](https://bg3.wiki/wiki/Thunder) 피해와 5d6 [광휘](https://bg3.wiki/wiki/Radiant) 또는 5d6 [사령](https://bg3.wiki/wiki/Necrotic) 피해를 줍니다. | 천둥 피해와 광휘 또는 사령 피해는 별개의 피해 원천이다. |
| [화염 강타](https://bg3.wiki/wiki/Flame_Strike) | 5레벨 [주문](../spells/spells.md) | 이 주문으로 시전자는 선택한 위치에 신성한 화염 기둥을 만들어 5d6 [화염](../unsorted/fire.md) 피해와 5d6 [광휘](https://bg3.wiki/wiki/Radiant) 피해를 줄 수 있다. | 화염 피해와 광휘 피해는 별개의 피해 원천이다. |
| [태양 광선](https://bg3.wiki/wiki/Sunbeam) | 6레벨 [주문](../spells/spells.md) | 이 주문으로 시전자는 빛줄기를 쏘아 그 경로에 있는 모든 것을 실명시키고 6d8 [광휘](https://bg3.wiki/wiki/Radiant) 피해를 줄 수 있다. 이후 턴에는 주문 슬롯을 소모하지 않고 [태양 광선 재시전](https://bg3.wiki/wiki/Recast_Sunbeam)을 사용할 수 있다. | 추가 발동은 대부분의 피해 라이더가 적용되며 별개의 피해 원천이다. |

## 기술적 세부 사항

게임의 모든 효과를 정의하는 스크립트는 `Gustav.pak`과 `Shared.pak` 안의 `.txt` 파일에 들어 있다. ([모딩: 파일 압축 해제 및 변환](https://bg3.wiki/wiki/Modding:Unpacking_and_converting_files) 참고). 이 스크립트에서 피해 라이더 효과는 몇 가지 피해 함수 중 하나로 구현된다. 그 함수는 다음과 같다.

- `WeaponDamage()`, `CharacterWeaponDamage()`, `CharacterUnarmedDamage()`:<br>기본적이고 얌전하게 동작하는 피해 보너스는 이 함수로 구현된다. 보너스는 발동시킨 공격에*만* 적용되고 다른 것에는 적용되지 않는다.<br>효과 예시: [부식의 반지](https://bg3.wiki/wiki/Caustic_Band)의 [산성](https://bg3.wiki/wiki/Acid) 2.
- `DamageBonus()`:<br>이 함수를 쓰는 피해 라이더는 독립된 피해 인스턴스마다 추가 피해를 적용한다. `DealDamage()`를 쓰는 피해 라이더(아래 참고)와 결합하면 한 번의 공격이 수많은 독립된 피해 인스턴스를 만들 수 있다. 이 경우 `DamageBonus()`는 추가 피해를 여러 번 적용하지만 `WeaponDamage()`는 한 번만 적용한다.<br>효과 예시: [냉담한 빛의 반지](https://bg3.wiki/wiki/Callous_Glow_Ring)의 [광휘](https://bg3.wiki/wiki/Radiant) 2.
- `DealDamage()`:<br>이 함수는 피해를 주는 모든 공격, 주문, 상태 효과가 피해를 적용하는 데 쓴다. "**피해 원천으로 취급되는 피해 라이더**"가 추가 피해를 적용하는 데도 쓴다. 이 함수는 적용 가능한 `DamageBonus()` 효과로 독립적으로 증폭될 수 있는 별개의 피해 인스턴스를 만든다. 나아가 `DealDamage()`를 쓰는 피해 라이더는 경우에 따라 서로를 발동시켜, 예상보다 훨씬 많은 피해 인스턴스를 만들 수 있다.<br>효과 예시: [거한 학살자](https://bg3.wiki/wiki/Colossus_Slayer)의 [물리](https://bg3.wiki/wiki/Physical) 1d8.

이 함수들은 각각 피해 유형을 선택적으로 지정할 수 있다. 지정하지 않으면 피해 유형은 발동시킨 `DealDamage()` 인스턴스에서 물려받는다.

## 잠재적 버그

다음은 전부를 망라하지는 않는 목록으로, "피해 라이더"와 "피해 원천으로 취급되는 피해 라이더"의 구분에 버그가 여럿 있을 수 있고 따라서 이 능력 중 다수가 향후 패치에서 바뀔 수 있음을 시사한다.

- [패치 3](https://bg3.wiki/wiki/Patch_Notes)은 [번개 충전](https://bg3.wiki/wiki/Lightning_Charges_(condition))을 "피해 원천으로 취급되는 피해 라이더"에서 "피해 라이더"로 바꾸었다.
- [패치 5](https://bg3.wiki/wiki/Patch_Notes)의 패치 노트는 투척 무기와 관련한 [술집 싸움꾼](https://bg3.wiki/wiki/Tavern_Brawler) 변경을 언급하는데, 이를 "피해 원천으로 취급되는 피해 라이더"에서 "피해 라이더"로 바꾸려는 의도였을 가능성이 높지만 실제로는 아무 변경도 이루어지지 않았다. 대신 드워프 투척자, 번개 찌르개, 사냥꾼의 표식이 비슷한 방식으로 수정되어, 이들은 스스로 피해 라이더를 적용하지는 않으면서 여전히 일부 다른 DRS 효과를 발동시킬 수 있다.
- [암습](https://bg3.wiki/wiki/Sneak_Attack_(Disambiguation))은 캐릭터가 암습 행동을 사용하면 피해 라이더로 취급되지만, 자동 반응 시스템으로 암습이 적용되면 "피해 원천으로 취급되는 피해 라이더"로 취급된다.
