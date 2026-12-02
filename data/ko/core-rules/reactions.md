---
id: reactions
title_en: Reactions
title_ko: 반응
translation: {status: draft, translator: fable, glossary: 0.2-draft}
section: core-rules
source_url: https://bg3.wiki/wiki/Reactions
source_revision: 429142
source_lastmod: '2026-11-26T21:30:44Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Resources
- Gameplay mechanics
---

# 반응 (Reactions)

**반응**은 발동 조건에 대응해 취하는 행동으로, 다른 크리처의 턴에 발동되더라도 취할 수 있다.

일부 반응은 행동하는 크리처가 [반응](resources.md) 자원을 소모해야 하고, 그렇지 않은 반응도 있다. 소모하지 않는 반응은 대체로 [신성한 강타](https://bg3.wiki/wiki/Divine_Smite), [무모한 공격](https://bg3.wiki/wiki/Reckless_Attack), [암습](https://bg3.wiki/wiki/Sneak_Attack)처럼 반응 시스템을 이용하는 클래스 특성이다.[1]

## 반응 탭

반응은 캐릭터 시트의 주문책 페이지에 있는 *반응 탭*에서 캐릭터별로 관리한다. 단축바의 활성 반응 중 하나를 누르거나 단축키(기본값: L)를 눌러 탭을 바로 열 수도 있다.

반응은 자동으로 취하도록 설정할 수도 있고, 게임이 플레이어에게 먼저 묻도록 설정할 수도 있다.

반응을 취할 때 자원이 소모되면 그 자원이 반응 이름 아래에 표시된다.

## 제한

캐릭터의 반응 중 하나라도 확인을 묻도록 되어 있으면 같은 사건에 둘 이상의 반응을 적용할 수 없다. UI가 캐릭터당 둘 이상의 반응을 선택하지 못하게 막는다.

한 사건으로 발동되는 반응의 집합은 그중 어느 것도 효과를 내기 전에 결정된다. 따라서 평소라면 반응을 무시했을 명중 굴림이나 내성 굴림은 (예: 굴림이 성공했고 반응이 아군이 주는 굴림 보너스인 경우) 다른 반응으로 굴림 결과가 바뀌더라도 그 반응을 무시한다.

다음 예를 보자.

1. 주문을 시전하는 적의 범위 안에 있는 캐릭터가 [주문 반격](https://bg3.wiki/wiki/Counterspell)과 [사이오닉 역류](https://bg3.wiki/wiki/Psionic_Backlash)를 둘 다 확인을 묻도록 설정해 두었다. 둘 다 같은 주문 시전 사건에 발동되고 사용자 입력이 필요하므로 게임 엔진은 둘 중 하나를 고르게 한다. 이 캐릭터는 같은 사건에 주문 반격으로 주문을 무효화하고 사이오닉 역류로 피해를 줄 수는 없다.
2. 아군이 난이도 15의 내성 굴림에서 16을 굴렸다. 굴림이 처음에는 성공했으므로 실패한 내성을 돕는 반응은 (야생 마법 소서러의 [행운 비틀기](https://bg3.wiki/wiki/Bend_Luck) 등) 반응 대기열에서 제외된다. 그 뒤 적 바드가 [신랄한 말](https://bg3.wiki/wiki/Cutting_Words)로 굴림을 13으로 낮춰 실패하게 만들어도, 사용할 수 있는 반응의 집합은 어느 것도 처리되기 전에 확정되었으므로 행운 비틀기는 여전히 쓸 수 없다.

### 반응이 무시하는 사건

피해나 내성 굴림에 발동되는 반응은 대체로 행동의 즉각적인 내장 효과에만 발동된다.[2] 피해와 내성 굴림이 다음에서 비롯된 경우 반응 시스템은 이를 무시한다.

- 상태. 지면 효과와 그 밖의 [지역](areas.md) 효과 포함 (예: [연소](../conditions/burning.md) 피해, 얼음에서 미끄러지지 않기 위한 내성, [인간형 포박](https://bg3.wiki/wiki/Hold_Person)을 일찍 끝내기 위한 내성은 무시된다)
- 수류탄, 통, 그 밖의 아이템의 폭발. 화살과 발사된 폭죽은 제외
- 공격이나 주문이 아닌 대부분의 반응 (예: [기회 공격](../features/passive/opportunity-attack.md)과 [지옥의 질책](https://bg3.wiki/wiki/Hellish_Rebuke)은 반응을 발동시킬 수 있지만 [끈기](https://bg3.wiki/wiki/Tenacity) 피해는 그렇지 않다)[3]
- 지속 효과 특성 (아래에 적은 경우 제외)
- 특수한 무기 적중 효과("weapon functors"). [서서 무기](https://bg3.wiki/wiki/Finish_the_Masterwork_Weapon#Quest_rewards)의 [침묵](../conditions/silenced.md)에 대한 내성 등

[집중](concentration.md) 내성과 [죽음 내성](death-saving-throw.md)은 무시된다.

지속 효과 특성의 내성 굴림은 다음을 제외하고 무시된다.

- [반향](https://bg3.wiki/wiki/Reverberation)[4]
- [억압의 기름](https://bg3.wiki/wiki/Oil_of_Bane)과 [축소의 기름](https://bg3.wiki/wiki/Oil_of_Diminution) 도포[4]
- [단순한 독소](https://bg3.wiki/wiki/Simple_Toxin), [뱀 송곳니 독소](https://bg3.wiki/wiki/Serpent_Fang_Toxin), [와이번 독소](https://bg3.wiki/wiki/Wyvern_Toxin), [보라 벌레 독소](https://bg3.wiki/wiki/Purple_Worm_Toxin) 도포[4]
- 다음 장비가 주는 지속 효과 특성:

- [불나방 망토](https://bg3.wiki/wiki/Cindermoth_Cloak)
- [광대 망치](https://bg3.wiki/wiki/Clown_Hammer)
- [어둠 전위의 장갑](https://bg3.wiki/wiki/Dark_Displacement_Gloves)
- [결함 있는 지옥황혼 갑옷](https://bg3.wiki/wiki/Flawed_Helldusk_Armour)
- [곤트르 마엘](https://bg3.wiki/wiki/Gontr_Mael)
- [농혈 장갑](https://bg3.wiki/wiki/Ichorous_Gloves)
- [집행관의 시미터](https://bg3.wiki/wiki/Justiciar's_Scimitar)
- [마코헤시키르](https://bg3.wiki/wiki/Markoheshkir) ([산성](https://bg3.wiki/wiki/Adrip_with_Kereska's_Acid))
- [애도의 서리](https://bg3.wiki/wiki/Mourning_Frost)
- [자연의 올가미](https://bg3.wiki/wiki/Nature's_Snare)
- [독살자의 장갑](https://bg3.wiki/wiki/Poisoner's_Gloves)

- 다음 NPC 지속 효과 특성:

- [부우알의 신도](../conditions/boooals-faithful-condition.md)
- [부식성 타격](https://bg3.wiki/wiki/Caustic_Strikes)
- [눈부신 일격](https://bg3.wiki/wiki/Dazzling_Blows)
- [어인 신도](https://bg3.wiki/wiki/Fishfolk_Faithful)
- [공포의 형상](https://bg3.wiki/wiki/Form_of_Dread)[4]
- [숲의 손아귀](https://bg3.wiki/wiki/Grasp_of_the_Forest)
- [전염성 광기](https://bg3.wiki/wiki/Infectious_Madness)
- [기생충 감염](https://bg3.wiki/wiki/Infested)
- [덩굴 형상](https://bg3.wiki/wiki/Tanglevine_Form)

### 반응 막기

여러 상태가 크리처의 많은 반응을, 심지어 [전설적 행동](https://bg3.wiki/wiki/Legendary_actions)까지도 취하지 못하게 막을 수 있다. 여기에는 다음이 포함된다.[5]

- [겁에 질림](../conditions/fearful.md) 같은 모든 [도주 상태](https://bg3.wiki/wiki/Fleeing_(status_group))
- [인간형 포박](https://bg3.wiki/wiki/Hold_Person_(condition)) 같은 모든 [행동불능 상태](https://bg3.wiki/wiki/Incapacitated_(status_group))
- 모든 [투명 상태](https://bg3.wiki/wiki/SG_Invisible). [저주받은 유령](https://bg3.wiki/wiki/Accursed_Spectre_(reaction)), [눈부신 매복](../features/actions/blinding-ambush-melee.md), [기묘한 마법 격동](https://bg3.wiki/wiki/Weird_Magic_Surge)을 제외한 모든 반응을 막는다
- [변장](https://bg3.wiki/wiki/SG_Disguise)과 [별의 형상](https://bg3.wiki/wiki/Starry_Form)을 제외한 모든 [변이 상태](https://bg3.wiki/wiki/Polymorphed_(status_group)) *[참고: 버그]*
- [올가미에 걸림](https://bg3.wiki/wiki/Ensnared) 같은 모든 [포박 상태](https://bg3.wiki/wiki/Restrained_(status_group))
- 모든 [기절 상태](https://bg3.wiki/wiki/Stunned_(status_group)), 즉 [기절](https://bg3.wiki/wiki/Stunned)
- [넘어짐](../conditions/prone.md) 같은 모든 [의식 불명 상태](https://bg3.wiki/wiki/Unconscious_(status_group))

다른 상태들은 크리처가 [반응](resources.md) 자원을 쓰지 못하게 막는다. 여기에는 다음이 포함된다.

- [하다르의 팔](https://bg3.wiki/wiki/Arms_of_Hadar_(condition))
- [멍해짐](../conditions/dazed.md)
- [전격의 손아귀](https://bg3.wiki/wiki/Shocking_Grasp_(condition))
- [감속](https://bg3.wiki/wiki/Slowed)
- [기습당함](../conditions/surprised.md)

뒤쪽의 이 상태들은 영향받은 크리처가 [반응](resources.md) 자원을 소모하지 않는 반응을 취하는 것은 막지 않는다. 그런 반응으로는 특히 [명예 모드](https://bg3.wiki/wiki/Honour_mode)에서 보스가 쓰는 [전설적 행동](https://bg3.wiki/wiki/Legendary_actions)이 있다. 이 행동은 반응처럼 발동되지만 다른 자원을 쓰므로 이 상태들의 영향을 받지 않는다.

## 모든 반응 목록

| 반응 | 비용 | 효과 |
|---|---|---|
| [원소 흡수](https://bg3.wiki/wiki/Absorb_Elements) | 반응 | [짧은 휴식](https://bg3.wiki/wiki/Short_Rest)마다 한 번 원소 피해를 흡수한다. 자신을 대상으로 한 다음 원소 공격의 피해를 절반만 받고, 다음 공격에서 그 원소 유형의 피해를 추가로 1d6 준다. |
| [저주받은 유령](https://bg3.wiki/wiki/Accursed_Spectre_(reaction)) | 반응 | 쓰러진 [저주받은](https://bg3.wiki/wiki/Hexblade's_Curse_(condition)) 대상의 영혼에서 저주받은 유령을 일으켜 곁에서 싸우게 한다. 쓰러진 크리처의 크기에 따라 [허약한 유령](https://bg3.wiki/wiki/Feeble_Spectre), [평범한 유령](https://bg3.wiki/wiki/Mundane_Spectre), [원초의 유령](https://bg3.wiki/wiki/Primordial_Spectre) 중 무엇을 일으킬지 결정된다. |
| [아다만틴 반향](https://bg3.wiki/wiki/Legendary_Action:_Adamantine_Reverberation_(condition)) |  | 타격을 받은 뒤 진동하여 [임시 생명력](https://bg3.wiki/wiki/Temporary_Hit_Points) 10을 얻고, 임시 생명력이 남아 있는 동안 이동 속도가 두 배가 된다. |
| [주술의 갑옷](https://bg3.wiki/wiki/Armour_of_Hexes) | 반응 | [헥스블레이드의 저주](https://bg3.wiki/wiki/Hexblade's_Curse_(Condition))로 저주한 크리처가 자신을 공격하면 그 공격을 무효화할 수 있다. 성공 확률은 50%다. |
| [바드의 공격](https://bg3.wiki/wiki/Bardic_Attack) | 바드의 고양감 | 자신의 [명중 굴림](attacks.md)에 +1d6 보너스를 더한다. |
| [바드의 방어](https://bg3.wiki/wiki/Bardic_Defence) | 바드의 고양감 | 자신의 [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)에 +1d6 보너스를 더한다. |
| [현혹의 질책](https://bg3.wiki/wiki/Beguiling_Rebuke_(reaction)) |  | 공격자와 그 주변 아군을 [현혹](../conditions/beguiled.md)하여 다시 자신을 공격하지 못하게 할 수 있다. |
| [행운 비틀기](https://bg3.wiki/wiki/Bend_Luck_(passive_feature)) | 반응 + 마술 점수 2 | 아군이 [명중 굴림](attacks.md)이나 [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)을 할 때 +1d4 보너스를 받는다. |
| [행운 비틀기](https://bg3.wiki/wiki/Bend_Luck_(passive_feature)) | 반응 + 마술 점수 2 | 적이 [명중 굴림](attacks.md)이나 [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)을 할 때 -1d4 페널티를 받는다. |
| [눈부신 매복](https://bg3.wiki/wiki/Legendary_Action:_Blinding_Ambush_(condition)) |  | [사냥당함](https://bg3.wiki/wiki/Hunted) 상태의 크리처가 자신을 공격하거나 자신에게 주문을 시전할 때 그 크리처를 [실명](../conditions/blinded.md)시키려 시도하고 5d10 [광휘](https://bg3.wiki/wiki/Radiant) 피해를 준다. |
| [방벽의 질책](https://bg3.wiki/wiki/Rebuke_of_the_Mighty) | 반응 | 크리처가 자신에게 피해를 주면 그 크리처에게 2d4 [역장](https://bg3.wiki/wiki/Force) 피해를 주고 [넘어짐](https://bg3.wiki/wiki/Prone_(Condition)) 상태로 만들 수 있다. |
| [배우자 소환](https://bg3.wiki/wiki/Legendary_Action:_Call_Consort_(condition)) |  | 전투에서 자신을 지키도록 [짝을 소환](https://bg3.wiki/wiki/Call_Consort)한다. |
| [매혹](https://bg3.wiki/wiki/Charm) | 반응 | 자신을 공격하는 적을 [매혹](../conditions/charmed.md)하여 그 적의 다음 턴까지 자신을 공격하지 못하게 한다. |
| [해파리 구름: 공격](https://bg3.wiki/wiki/Cloud_of_Jellyfish:_Attack) |  | 무리를 이용해 같은 대상을 공격하고 1d6 [번개](../unsorted/lightning.md) 피해를 준다. |
| [해파리 구름: 강력한 감전 침](https://bg3.wiki/wiki/Cloud_of_Jellyfish:_Mighty_Shocking_Sting) |  | 무리를 이용해 대상을 [감전](https://bg3.wiki/wiki/Shocked_(Condition))시키고 [무장 해제](../conditions/disarmed.md)한다. |
| [해파리 구름: 강력한 순간이동](https://bg3.wiki/wiki/Cloud_of_Jellyfish:_Mighty_Teleport) |  | 무리를 이용해 5 m (17 ft) 이내의 새 위치로 [순간이동](https://bg3.wiki/wiki/Cloud_of_Jellyfish:_Mighty_Teleport_(class_action))하고 [방어력](armour-class.md)에 일시적으로 +2 보너스를 얻는다. |
| [해파리 구름: 감전 침](https://bg3.wiki/wiki/Cloud_of_Jellyfish:_Shocking_Sting) |  | 무리를 이용해 대상을 [감전](https://bg3.wiki/wiki/Shocked_(Condition))시킨다. |
| [해파리 구름: 순간이동](https://bg3.wiki/wiki/Cloud_of_Jellyfish:_Teleport) |  | 무리를 이용해 새 위치로 [순간이동](https://bg3.wiki/wiki/Cloud_of_Jellyfish:_Teleport_(class_action))한다. |
| [통제된 혼돈](https://bg3.wiki/wiki/Controlled_Chaos) | 반응 | 주변의 주문 시전자에게 [야생 마법 격동](https://bg3.wiki/wiki/Wild_Magic_(passive_feature))을 일으킨다. |
| [비대한 격노](https://bg3.wiki/wiki/Berserk) |  | 생명력이 줄어들면 뼈를 울리는 포효를 내질러 주변의 모두를 밀쳐 내고 [광폭화](../conditions/berserk-condition.md)한다. |
| [길한 우주의 징조: 명중 굴림](https://bg3.wiki/wiki/Cosmic_Omen_of_Weal:_Attack_Roll) | 반응 + 우주의 징조 | [명중 굴림](attacks.md)에 +1d6 보너스를 더한다. |
| [길한 우주의 징조: 내성 굴림](https://bg3.wiki/wiki/Cosmic_Omen_of_Weal:_Saving_Throw) | 반응 + 우주의 징조 | [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)에 +1d6 보너스를 더한다. |
| [흉한 우주의 징조: 명중 굴림](https://bg3.wiki/wiki/Cosmic_Omen_of_Woe:_Attack_Roll) | 반응 + 우주의 징조 | [명중 굴림](attacks.md)에서 1d6을 뺀다. |
| [흉한 우주의 징조: 내성 굴림](https://bg3.wiki/wiki/Cosmic_Omen_of_Woe:_Saving_Throw) | 반응 + 우주의 징조 | [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)에서 1d6을 뺀다. |
| [주문 반격](https://bg3.wiki/wiki/Counterspell) | 반응 + 3레벨 주문 슬롯 | 주문이 시전되는 것을 막는다. 그 주문이 주문 반격에 쓴 [주문 슬롯](https://bg3.wiki/wiki/Spell_slot)보다 높은 레벨이면 막기 위해 굴림을 해야 한다. |
| [교활한 연계](https://bg3.wiki/wiki/Cunning_Combo) | 반응 | "가까운 거리에서 대상을 쏘면 [반응](resources.md)으로 그 대상에게 추가 근접 공격을 할 수 있다. |
| [휘는 사격](https://bg3.wiki/wiki/Curving_Shot) | 추가 행동 | [추가 행동](resources.md)을 써서 그다음으로 가까운 대상을 같은 공격으로 공격한다. |
| [신랄한 말](https://bg3.wiki/wiki/Cutting_Words) | 반응 + 바드의 고양감 | 대상은 [명중 굴림](attacks.md), [능력 판정](abilities.md) 또는 주는 피해에 -1d6 페널티를 받는다. |
| [원소 약화](https://bg3.wiki/wiki/Dampen_Elements) | 반응 | 자신이나 아군이 산성, 냉기, 화염, 번개, 천둥 피해에 맞으면 반응을 써서 그 공격의 피해를 절반으로 줄일 수 있다. |
| [방어적 공격](https://bg3.wiki/wiki/Defensive_Attack) |  | 라운드가 시작될 때 무기의 추가 공격 보너스를 1 줄여 [방어력](armour-class.md)과 [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)을 1 올릴 수 있다. |
| [방어적 결투가](https://bg3.wiki/wiki/Defensive_Duellist) | 반응 | 근접 공격을 받을 때 [숙련 보너스](https://bg3.wiki/wiki/Proficiency_Bonus)를 [방어력](armour-class.md)에 더해 공격이 빗나가게 할 수 있다. |
| [투사체 쳐내기](https://bg3.wiki/wiki/Deflect_Missiles) | 반응 | 원거리 무기 공격의 피해를 1d10 + 민첩 [수정치](https://bg3.wiki/wiki/Modifier) + 몽크 레벨만큼 줄인다.피해가 0으로 줄면 [기 점수](https://bg3.wiki/wiki/Ki_Point)를 써서 [투사체를 되받아칠](https://bg3.wiki/wiki/Deflect_Missiles:_Redirect) 수 있다. |
| [투사체 쳐내기: 되받아치기](https://bg3.wiki/wiki/Deflect_Missiles) | 기 점수 | 원거리 무기 공격의 투사체를 잡아 [투사체 쳐내기: 되받아치기](https://bg3.wiki/wiki/Deflect_Missiles:_Redirect)로 공격자에게 되쏜다. |
| [파괴의 분노](https://bg3.wiki/wiki/Destructive_Wrath) | 신성 변환 충전 | 천둥이나 번개 피해를 굴릴 때 [신성 변환 충전](https://bg3.wiki/wiki/Channel_Divinity_Charge)을 써서 대신 최대 피해를 줄 수 있다. |
| [신성한 충성](https://bg3.wiki/wiki/Divine_Allegiance) | 반응 | 1.5 m (5 ft) 이내의 아군이 피해를 받으면 [반응](resources.md)을 써서 마법으로 아군의 생명력을 자신의 것으로 대신할 수 있다. 자신이 2 × (팔라딘 레벨)의 [광휘](https://bg3.wiki/wiki/Radiant) 피해를 받는 대가로 아군의 [생명력](hit-points.md)을 2 × (팔라딘 레벨)만큼 치유한다. |
| [신성한 응징](https://bg3.wiki/wiki/Divine_Retaliation) |  | 자신이나 아군을 공격한 적에게 반격한다. |
| [신성한 강타](https://bg3.wiki/wiki/Divine_Smite_(reaction)) | 1레벨 주문 슬롯 | 무기가 2d8 [광휘](https://bg3.wiki/wiki/Radiant) 피해를 추가로 주며, [악마](../races/fiend.md)나 [언데드](https://bg3.wiki/wiki/Undead)를 공격할 때는 [광휘](https://bg3.wiki/wiki/Radiant) 피해가 1d8 늘어난다. |
| [치명타 시 신성한 강타](https://bg3.wiki/wiki/Divine_Smite_on_Critical_Hit) | 1레벨 주문 슬롯 | 무기가 4d8 [광휘](https://bg3.wiki/wiki/Radiant) 피해를 추가로 주며, [악마](../races/fiend.md)나 [언데드](https://bg3.wiki/wiki/Undead)를 공격할 때는 [광휘](https://bg3.wiki/wiki/Radiant) 피해가 2d8 늘어난다. |
| [치명타 시 신성한 일격: 냉기](https://bg3.wiki/wiki/Divine_Strike_on_Critical:_Cold) |  | 추가로 2d8 [냉기](../unsorted/cold.md) 피해를 준다. |
| [치명타 시 신성한 일격: 화염](https://bg3.wiki/wiki/Divine_Strike_on_Critical:_Fire) |  | 추가로 2d8 [화염](../unsorted/fire.md) 피해를 준다. |
| [치명타 시 신성한 일격: 번개](https://bg3.wiki/wiki/Divine_Strike_on_Critical:_Lightning) |  | 추가로 2d8 [번개](../unsorted/lightning.md) 피해를 준다. |
| [치명타 시 신성한 일격: 사령](https://bg3.wiki/wiki/Divine_Strike_on_Critical:_Necrotic) |  | 추가로 2d8 [사령](https://bg3.wiki/wiki/Necrotic) 피해를 준다. |
| [치명타 시 신성한 일격: 독](https://bg3.wiki/wiki/Divine_Strike_on_Critical:_Poison) |  | 추가로 2d8 [독](https://bg3.wiki/wiki/Poison) 피해를 준다. |
| [치명타 시 신성한 일격: 광휘](https://bg3.wiki/wiki/Divine_Strike_on_Critical:_Radiant) |  | 추가로 2d8 [광휘](https://bg3.wiki/wiki/Radiant) 피해를 준다. |
| [치명타 시 신성한 일격: 천둥](https://bg3.wiki/wiki/Divine_Strike_on_Critical:_Thunder) |  | 추가로 2d8 [천둥](https://bg3.wiki/wiki/Thunder) 피해를 준다. |
| [치명타 시 신성한 일격: 무기 (근접)](https://bg3.wiki/wiki/Divine_Strike:_Weapon_(Melee)) |  | 추가로 2d8 [무기](https://bg3.wiki/wiki/Weapon) 피해를 준다. |
| [치명타 시 신성한 일격: 무기 (원거리)](https://bg3.wiki/wiki/Divine_Strike:_Weapon_(Ranged)) |  | 추가로 2d8 [무기](https://bg3.wiki/wiki/Weapon) 피해를 준다. |
| [신성한 일격: 냉기](https://bg3.wiki/wiki/Divine_Strike:_Cold) |  | 추가로 1d8 [냉기](../unsorted/cold.md) 피해를 준다. |
| [신성한 일격: 화염](https://bg3.wiki/wiki/Divine_Strike:_Fire) |  | 추가로 1d8 [화염](../unsorted/fire.md) 피해를 준다. |
| [신성한 일격: 번개](https://bg3.wiki/wiki/Divine_Strike:_Lightning) |  | 추가로 1d8 [번개](../unsorted/lightning.md) 피해를 준다. |
| [신성한 일격: 사령](https://bg3.wiki/wiki/Divine_Strike:_Necrotic) |  | 추가로 1d8 [사령](https://bg3.wiki/wiki/Necrotic) 피해를 준다. |
| [신성한 일격: 독](https://bg3.wiki/wiki/Divine_Strike:_Poison) |  | 추가로 1d8 [독](https://bg3.wiki/wiki/Poison) 피해를 준다. |
| [신성한 일격: 광휘](https://bg3.wiki/wiki/Divine_Strike:_Radiant) |  | 추가로 1d8 [광휘](https://bg3.wiki/wiki/Radiant) 피해를 준다. |
| [신성한 일격: 천둥](https://bg3.wiki/wiki/Divine_Strike:_Thunder) |  | 추가로 1d8 [천둥](https://bg3.wiki/wiki/Thunder) 피해를 준다. |
| [신성한 일격: 무기 (근접)](https://bg3.wiki/wiki/Divine_Strike:_Weapon_(Melee)) |  | 추가로 1d8 [무기](https://bg3.wiki/wiki/Weapon) 피해를 준다. |
| [신성한 일격: 무기 (원거리)](https://bg3.wiki/wiki/Divine_Strike:_Weapon_(Ranged)) |  | 추가로 1d8 [무기](https://bg3.wiki/wiki/Weapon) 피해를 준다. |
| [주정뱅이의 행운](https://bg3.wiki/wiki/Drunkard's_Luck) | 기 점수 2 | [능력 판정](abilities.md), [명중 굴림](attacks.md), [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)을 할 때 그 굴림에 [불리점](advantage.md)이 있으면 [기 점수](https://bg3.wiki/wiki/Ki_Point) 2를 써서 그 굴림의 불리점을 없앨 수 있다. |
| [원소 친화: 저항](https://bg3.wiki/wiki/Elemental_Affinity:_Resistance) | 마술 점수 | 자신의 용의 혈통과 일치하는 피해를 주는 주문을 시전할 때 [마술 점수](https://bg3.wiki/wiki/Sorcery_Point) 1을 써서 그 피해 유형에 대한 [저항](https://bg3.wiki/wiki/Resistance)을 얻을 수 있다. |
| [원소 반격](https://bg3.wiki/wiki/Elemental_Retort_(passive_feature)) | 반응 | 공격을 받으면 영향받은 개체는 빨아들인 마법을 끌어내 [원소 반격](https://bg3.wiki/wiki/Elemental_Retort)을 시전할 수 있다. |
| [엔트로피 보호막](https://bg3.wiki/wiki/Entropic_Ward) | 반응 | 자신을 향한 [명중 굴림](attacks.md)에 [불리점](advantage.md)을 준다.공격이 빗나가면 1턴 동안 그 공격자에 대한 다음 명중 굴림에 [이점](advantage.md)을 얻는다. |
| [처형자](https://bg3.wiki/wiki/Executioner_(condition)) |  | [긴 휴식](https://bg3.wiki/wiki/Long_Rest)마다 한 번, 크리처를 처치하면 다음 [명중 굴림](attacks.md)이 [치명타](critical-hit.md)가 된다. |
| [광신도의 응징](https://bg3.wiki/wiki/Legendary_Action:_Fanatic_Retaliation_(condition)) |  | 쓰러진 [방추거미줄 광신도](https://bg3.wiki/wiki/Spindleweb_Fanatic)의 복수로, 처치한 자를 [침묵](../conditions/silenced.md)시킬 수 있는 사이오닉 탄막을 퍼붓는다. |
| [나방 떼: 공격](https://bg3.wiki/wiki/Flurry_of_Moths:_Attack) |  | 무리를 이용해 같은 대상을 공격하고 1d6 [정신](https://bg3.wiki/wiki/Psychic) 피해를 준다. |
| [나방 떼: 실명의 무리](https://bg3.wiki/wiki/Flurry_of_Moths:_Blinding_Swarm) |  | 무리를 이용해 대상을 [실명](../conditions/blinded.md)시킨다. |
| [나방 떼: 강력한 실명의 무리](https://bg3.wiki/wiki/Flurry_of_Moths:_Mighty_Blinding_Swarm) |  | 무리를 이용해 대상을 [실명](../conditions/blinded.md)시키고 [감속](https://bg3.wiki/wiki/Slowed_(Condition))시킨다. |
| [나방 떼: 강력한 순간이동](https://bg3.wiki/wiki/Flurry_of_Moths:_Mighty_Teleport) |  | 무리를 이용해 5 m (17 ft) 이내의 새 위치로 [순간이동](https://bg3.wiki/wiki/Flurry_of_Moths:_Mighty_Teleport_(class_action))하고 [방어력](armour-class.md)에 일시적으로 +2 보너스를 얻는다. |
| [나방 떼: 순간이동](https://bg3.wiki/wiki/Flurry_of_Moths:_Teleport) |  | 무리를 이용해 새 위치로 [순간이동](https://bg3.wiki/wiki/Flurry_of_Moths:_Teleport_(class_action))한다. |
| [균류 감염](https://bg3.wiki/wiki/Fungal_Infestation_(reaction)) | 반응 + 균류 감염 충전 | 적이 죽으면 그 시체를 곰팡이가 슬고 뒤덮인 좀비로 바꾼다. |
| [고무](https://bg3.wiki/wiki/Legendary_Action:_Devoted_Galvanism_(condition)) |  | 적이 아군 하나를 주문이나 능력의 대상으로 삼으면 5 m (17 ft) 이내의 모든 하수인에게 [행동 연쇄](https://bg3.wiki/wiki/Action_Surge_(condition))를 [부여](https://bg3.wiki/wiki/Galvanise)한다. |
| [망자의 시선](https://bg3.wiki/wiki/Legendary_Action:_Gaze_of_the_Dead_(condition)) |  | 텅 빈 눈을 크리처에게 돌려 [겁에 질리게](../conditions/frightened.md) 한다. |
| [거인 살해자](https://bg3.wiki/wiki/Giant_Killer) | 반응 | 대형 이상의 크리처가 자신을 공격하면 근접 공격으로 반격할 수 있다. |
| [기스양키 쳐내기](https://bg3.wiki/wiki/Githyanki_Parry) | 반응 | 비무장 공격과 무기 공격을 쳐내 피해를 10 줄인다. |
| [거미줄 무덤](https://bg3.wiki/wiki/Legendary_Action:_Gossamer_Tomb_(condition)) |  | 자신의 새끼를 공격하는 크리처를 [기생충 감염](https://bg3.wiki/wiki/Infested_(Ettercap)) 거미줄 덩어리로 [가둔다](https://bg3.wiki/wiki/Gossamer_Tomb). |
| [상급 쿠시고 반격](https://bg3.wiki/wiki/Greater_Kushigo_Counter) | 반응 | 착용자는 반응을 써서 공격이 빗나간 공격자에게 비무장 타격을 할 수 있다. |
| [인도된 일격](https://bg3.wiki/wiki/Guided_Strike) | 신성 변환 충전 | 자신의 [명중 굴림](attacks.md)에 +10 보너스를 얻는다. |
| [폭풍의 심장: 번개](https://bg3.wiki/wiki/Heart_of_the_Storm) |  | [번개](../unsorted/lightning.md) 피해를 주는 1레벨 이상의 주문을 시전하면 작은 국지성 폭풍을 일으킨다. 6 m (20 ft) 이내의 모든 적이 (소서러 레벨 / 2)의 [번개](../unsorted/lightning.md) 피해를 받는다. |
| [폭풍의 심장: 천둥](https://bg3.wiki/wiki/Heart_of_the_Storm) |  | [천둥](https://bg3.wiki/wiki/Thunder) 피해를 주는 1레벨 이상의 주문을 시전하면 작은 국지성 폭풍을 일으킨다. 6 m (20 ft) 이내의 모든 적이 (소서러 레벨 / 2)의 [천둥](https://bg3.wiki/wiki/Thunder) 피해를 받는다. |
| [심장 비틀기](https://bg3.wiki/wiki/Legendary_Action:_Heartwrench_(condition)) |  | 자신이나 아군이 [심장 형상 파악](https://bg3.wiki/wiki/Heartform_Mapped) 상태의 크리처에게 맞은 뒤 정신 탄막으로 대상을 [찢는다](https://bg3.wiki/wiki/Heartwrench). |
| [지옥의 질책](https://bg3.wiki/wiki/Hellish_Rebuke) | 반응 + 1레벨 주문 슬롯 | 다음 공격자에게 2d10 [화염](../unsorted/fire.md) 피해를 주는 불꽃으로 대응한다. |
| [무리의 일격](https://bg3.wiki/wiki/Legendary_Action:_Hordestrike_(condition)) |  | 하수인이 자신의 명령에 따라 공격할 때 [억압](../conditions/bane-condition.md)을 걸고 4d8 [역장](https://bg3.wiki/wiki/Force) 피해를 주는 유령 망치를 날린다. |
| [환영 분신](https://bg3.wiki/wiki/Illusory_Self) | 반응 | 자신과 공격자의 타격 사이에 자신의 환영 분신을 끼워 넣어 공격이 빗나가게 한다. |
| [향상된 수호의 섬광](https://bg3.wiki/wiki/Improved_Warding_Flare) | 반응 | 아군의 공격자에게 [불리점](advantage.md)을 주어 공격이 빗나가게 할 수 있다. |
| [불굴](https://bg3.wiki/wiki/Indomitable) |  | [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)에 실패할 때마다 다시 굴려 새 결과를 대신 쓸 수 있다. |
| [지옥의 저항](https://bg3.wiki/wiki/Infernal_Resistance) | 반응 | [긴 휴식](https://bg3.wiki/wiki/Long_Rest)마다 한 번, [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)에 실패하면 대신 성공할 수 있다. |
| [본능적 매혹](https://bg3.wiki/wiki/Instinctive_Charm) | 반응 | 자신을 공격하는 적을 [매혹](../conditions/charmed.md)한다. 그 적은 가능하면 새로운 대상을 공격한다. |
| [끼어드는 수호자](https://bg3.wiki/wiki/Interposing_Protector) | 반응 | 성스러운 정의로 공격자에게 [셀루네의 분노](https://bg3.wiki/wiki/Sel%C3%BBne's_Ire_(spell))로 반격한다. |
| [쿠시고 반격](https://bg3.wiki/wiki/Kushigo_Counter) | 반응 | [끈기 있는 방어](https://bg3.wiki/wiki/Patient_Defence_(Condition))가 활성화된 동안: 착용자는 반응을 써서 공격이 빗나간 공격자에게 비무장 타격을 할 수 있다. |
| [도약하는 정전기](https://bg3.wiki/wiki/Legendary_Action:_Leaping_Static_(condition)) |  | 공격자를 번개로 쳐서 3d8 [번개](../unsorted/lightning.md) 피해를 준다. 대상에게서 번개 줄기가 세 개 더 튀어 나가 18 m (60 ft) 이내의 다른 캐릭터를 최대 세 명까지 감전시킨다. |
| [전설적 저항](https://bg3.wiki/wiki/Legendary_Resistance) |  | 자신의 [내성 굴림](https://bg3.wiki/wiki/Saving_Throw) 결과를 10 올린다. |
| [전설적 저항](https://bg3.wiki/wiki/Legendary_Resistance:_Incapacitation) |  | 자신의 군중 제어 [내성 굴림](https://bg3.wiki/wiki/Saving_Throw) 결과를 10 올린다. |
| [벌 군단: 공격](https://bg3.wiki/wiki/Legion_of_Bees:_Attack) |  | 무리를 이용해 같은 대상을 공격하고 1d6 [관통](https://bg3.wiki/wiki/Piercing) 피해를 준다. |
| [벌 군단: 밀쳐내기](https://bg3.wiki/wiki/Legion_of_Bees:_Knockback) |  | 무리를 이용해 대상을 5 m (17 ft) 뒤로 밀어낸다 |
| [벌 군단: 강력한 밀쳐내기](https://bg3.wiki/wiki/Legion_of_Bees:_Mighty_Knockback) |  | 무리를 이용해 대상을 5 m (17 ft) 뒤로 밀어내고 [넘어짐](https://bg3.wiki/wiki/Prone_(Condition)) 상태로 만든다. |
| [벌 군단: 강력한 순간이동](https://bg3.wiki/wiki/Legion_of_Bees:_Mighty_Teleport) |  | 무리를 이용해 새 위치로 [순간이동](https://bg3.wiki/wiki/Legion_of_Bees:_Mighty_Teleport_(class_action))한다. |
| [벌 군단: 순간이동](https://bg3.wiki/wiki/Legion_of_Bees:_Teleport) |  | 무리를 이용해 새 위치로 [순간이동](https://bg3.wiki/wiki/Legion_of_Bees:_Teleport_(class_action))한다. |
| [머나먼 영역의 행운](https://bg3.wiki/wiki/Luck_of_the_Far_Realms) | 반응 | 적에 대한 [명중 굴림](attacks.md)이 성공하면 그 적중을 [치명타](critical-hit.md)로 바꿀 수 있다. |
| [행운아: 공격자의 주사위 다시 굴리기](https://bg3.wiki/wiki/Lucky:_Reroll_Attacker's_Die) | 행운 점수 | [행운 점수](https://bg3.wiki/wiki/Luck_Point)를 써서 크리처가 [명중 굴림](attacks.md)을 다시 굴리게 한다. |
| [행운아: 이점으로 다시 굴리기](https://bg3.wiki/wiki/Lucky:_Reroll_with_Advantage) | 행운 점수 | [행운 점수](https://bg3.wiki/wiki/Luck_Point)를 써서 자신의 [명중 굴림](attacks.md)이나 [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)에 [이점](advantage.md)을 얻는다. |
| [마법사 살해자](https://bg3.wiki/wiki/Mage_Slayer:_Attack_Caster) | 반응 | 적이 자신의 근처에서 주문을 시전하면 [반응](resources.md)으로 그 적을 공격한다. |
| [투나라스의 정신 발톱](https://bg3.wiki/wiki/Mind-Claws_Available) |  | 블라키스의 분노가 남긴 흔적의 메아리를 사악한 사이오닉 칼날로 소환한다. |
| [정신 강탈 연결](https://bg3.wiki/wiki/Legendary_Action:_Mind-Claw_of_Tu'narath) |  | 투나라스의 정신 발톱의 대상에게 [정신 강탈 연결](https://bg3.wiki/wiki/Mindsteal_Link)을 시전한다. |
| [투사체 낚아채기](https://bg3.wiki/wiki/Missile_Snaring) | 반응 | 원거리 무기의 피해를 1d10 + 민첩 [수정치](abilities.md)만큼 줄인다. |
| [안개 탈출](https://bg3.wiki/wiki/Misty_Escape) | 반응 | 피해를 받으면 [투명](https://bg3.wiki/wiki/Invisible_(Misty_Escape)_(Condition)) 상태가 된다. 다음 턴에 [안개 걸음](https://bg3.wiki/wiki/Misty_Step)을 시전할 수 있지만 그러면 투명이 풀린다. |
| [살의의 반격](https://bg3.wiki/wiki/Murderous_Retort_(Sarevok)) |  | 공격자에게 즉시 반격한다. [죽음을 부르는 자의 유산](https://bg3.wiki/wiki/Deathbringer's_Legacy_(condition,_Sarevok))이 활성화되어 있으면 대신 [죽음을 부르는 자의 맹공](https://bg3.wiki/wiki/Deathbringer_Assault_(Sarevok))을 쓴다. |
| [살의의 반격](https://bg3.wiki/wiki/Murderous_Retort_(Orin)) |  | 공격자에게 즉시 반격한다. [죽음을 부르는 자의 유산](https://bg3.wiki/wiki/Deathbringer's_Legacy_(condition,_Orin))이 활성화되어 있으면 대신 [죽음을 부르는 자의 맹공](https://bg3.wiki/wiki/Deathbringer_Assault_(Orin))을 쓴다. |
| [기회 공격](../features/passive/opportunity-attack.md) | 반응 | 자신의 공격 범위 밖으로 이동하는 적을 공격한다. |
| [평화화](https://bg3.wiki/wiki/Pacify) |  | 적중당한 뒤 공격자에게 [프타리스의 평화주의](https://bg3.wiki/wiki/Ptarian_Pacifism_(Condition))를 건다. |
| [마비 치명타](https://bg3.wiki/wiki/Paralysing_Critical) |  | [긴 휴식](https://bg3.wiki/wiki/Long_Rest)마다 한 번, 인간형에게 [치명타](critical-hit.md)를 내면 대상을 2턴 동안 [마비](https://bg3.wiki/wiki/Paralysed_(Condition))시킬 수 있다. |
| [장병기의 대가: 기회 공격](https://bg3.wiki/wiki/Polearm_Master:_Opportunity_Attack) | 반응 | 크리처가 자신의 공격 범위에 들어올 때마다 [기회 공격](../features/passive/opportunity-attack.md)을 한다. |
| [예지 주사위](https://bg3.wiki/wiki/Portent_Die) |  | 근처에서 일어난 [명중 굴림](attacks.md)이나 [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)의 주사위를 예지 주사위로 바꾼다. |
| [투영된 보호막](https://bg3.wiki/wiki/Projected_Ward) | 반응 | 근처의 아군이 피해를 받으면 자신의 비전 보호막을 써서 그 충전 수만큼 피해를 줄인 뒤 충전 1을 잃는다. |
| [보호](https://bg3.wiki/wiki/Protection) | 반응 | 방패가 있을 때, 자신이 1.5 m (5 ft) 이내에 있으면 아군을 향한 공격에 [불리점](advantage.md)을 준다. 공격자를 볼 수 있어야 한다. |
| [사이오닉 역류](https://bg3.wiki/wiki/Psionic_Backlash) | 반응 | 근처의 적이 주문을 시전하면 반응을 써서 그 주문의 레벨당 1d4 [정신](https://bg3.wiki/wiki/Psychic) 피해를 준다. |
| [사이오닉 지배](https://bg3.wiki/wiki/Psionic_Dominance) | 반응 | 18 m (60 ft) 이내의 적이 자신의 [숙련 보너스](https://bg3.wiki/wiki/Proficiency_Bonus) 이하 레벨의 주문으로 자신을 대상으로 삼으면 반응을 써서 그 주문을 무효화할 수 있다. |
| [사이오닉 환영](https://bg3.wiki/wiki/Legendary_Action:_Psionic_Visage_(condition)) |  | 자신을 지킬 정신 분신 3개를 소환한다. 분신이 하나라도 남아 있는 동안 타격, 관통, 참격 피해에 [면역](https://bg3.wiki/wiki/Immune)이 되지만 정신 피해에는 [취약](https://bg3.wiki/wiki/Vulnerable)해진다. |
| [난봉꾼의 암습](https://bg3.wiki/wiki/Rakish_Sneak_Attack_(reaction)) |  | 자신이 [이점](advantage.md)을 가진 적에게 추가 피해를 준다. 대상의 2 m (7 ft) 이내에 다른 전투 참가자가 없거나, 5 m (17 ft) 이내에 다른 전투 참가자가 없고 그 범위 안에 아군이 있으면 이점 없이도 이 공격을 쓸 수 있다. |
| [난봉꾼의 암습 (치명타)](https://bg3.wiki/wiki/Rakish_Sneak_Attack_(Critical_Hit)) |  | 자신이 [이점](advantage.md)을 가진 적에게 추가 피해를 준다. 대상의 2 m (7 ft) 이내에 다른 전투 참가자가 없거나, 5 m (17 ft) 이내에 다른 전투 참가자가 없고 그 범위 안에 아군이 있으면 이점 없이도 이 공격을 쓸 수 있다. |
| [무모한 공격](https://bg3.wiki/wiki/Reckless_Attack_(passive_feature)) |  | 자신의 턴이 끝날 때까지 [명중 굴림](attacks.md)에 [이점](advantage.md)을 얻지만, 적도 자신에 대해 이점을 얻는다. |
| [공격 전환](https://bg3.wiki/wiki/Redirect_Attack) | 반응 + 기 점수 | 크리처의 근접 공격이 자신에게 빗나가면 [반응](https://bg3.wiki/wiki/Reaction)으로 [기 점수](https://bg3.wiki/wiki/Ki_Point) 1을 써서 공격자에게 비무장 공격을 한다. |
| [바로 네 뒤에](https://bg3.wiki/wiki/Right_Behind_You) | 반응 | 자신의 워락이 대상을 공격하면 그 대상 옆에 나타난다. |
| [회피의 반지](https://bg3.wiki/wiki/Dextrous_Evasion) | 반응 | 민첩 [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)을 할 때 반응을 써서 대신 성공할 수 있다. |
| [반격](https://bg3.wiki/wiki/Riposte_(passive_feature)) | 반응 + 전투 우위 주사위 | 크리처의 근접 공격이 자신에게 빗나가면 강력한 [반격](https://bg3.wiki/wiki/Riposte)으로 응수할 수 있으며, 근접 무기를 들고 있으면 1d8 피해를 추가로 준다. |
| [영혼 희생](https://bg3.wiki/wiki/Legendary_Action:_Soul_Sacrifice_(condition)) |  | 최근에 죽은 인간형의 영혼을 블라키스에게 바치고 그 대가로 강화된 힘을 얻는다. |
| [상실의 성역](https://bg3.wiki/wiki/Legendary_Action:_Sanctuary_of_Loss_(condition)) |  | 자신이나 아군이 공격받은 뒤 위해로부터 [방패](https://bg3.wiki/wiki/Sanctuary_of_Loss)한다. 이 보호는 보호받는 크리처가 공격하면 약해진다. 비코니아는 [심장 비틀기](https://bg3.wiki/wiki/Heartwrench)를 쓰고도 이 보호를 유지할 수 있다. |
| [보호의 스카라베](https://bg3.wiki/wiki/Necromantic_Evasion) | 반응 | [긴 휴식](https://bg3.wiki/wiki/Long_Rest)마다 한 번, 사령술 주문이나 언데드 적이 시전한 주문에 대한 [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)에 실패하면 [반응](resources.md)을 써서 대신 성공할 수 있다. |
| [두 번째 기회](https://bg3.wiki/wiki/Second_Chance) | 반응 | [긴 휴식](https://bg3.wiki/wiki/Long_Rest)마다 한 번, [반응](resources.md)을 써서 [명중 굴림](attacks.md)이나 [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)을 [이점](advantage.md)을 받고 굴릴 수 있다. |
| [자폭 프로토콜](https://bg3.wiki/wiki/Failsafe_Protocol) |  | [자폭](https://bg3.wiki/wiki/Self-Detonation_Protocol)으로 끝나는 초읽기를 시작한다. |
| [자폭 프로토콜](https://bg3.wiki/wiki/Failsafe_Protocol) |  | [자폭](https://bg3.wiki/wiki/Self-Detonation_Protocol)으로 끝나는 초읽기를 시작한다. |
| [파수꾼](https://bg3.wiki/wiki/Sentinel:_Vengeance) | 반응 | 아군이 근처의 크리처에게 공격받으면 그 공격자를 타격할 수 있다. |
| [사이오닉 환영 분쇄](https://bg3.wiki/wiki/Psionic_Visages) |  | 타격을 받으면 첫 번째 사이오닉 환영을 [폭발](https://bg3.wiki/wiki/Shatter_Visage)시켜 공격자의 정신을 부수고 3만큼 뒤로 밀어낸다. |
| [방패](https://bg3.wiki/wiki/Shield_(spell)) | 반응 + 1레벨 주문 슬롯 | 적에게 적중당하려 할 때 [방어력](armour-class.md)을 5 올린다. [마법 화살](../spells/level-1/magic-missile.md)의 피해를 받지 않는다. |
| [방패 타격](https://bg3.wiki/wiki/Shield_Bash) | 반응 | 근접 공격에 맞으면 공격자는 민첩 [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)에 성공하지 못하면 [넘어짐](https://bg3.wiki/wiki/Prone_(condition)) 상태가 된다. |
| [방패의 대가: 막기](https://bg3.wiki/wiki/Shield_Master:_Block) | 반응 | 주문 공격으로부터 자신을 방패로 막는다. 주문에 대한 민첩 [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)에 실패하면 피해를 절반만 받는다. 성공하면 피해를 받지 않는다. |
| [암습](https://bg3.wiki/wiki/Sneak_Attack_(reaction)) |  | 자신이 [이점](advantage.md)을 가진 적에게 추가 피해를 준다. |
| [암습 (치명타)](https://bg3.wiki/wiki/Sneak_Attack_(Critical_Hit)) |  | 자신이 [이점](advantage.md)을 가진 적에게 추가 피해를 준다. |
| [방어의 노래: 1](https://bg3.wiki/wiki/Song_of_Defence) | 1레벨 주문 슬롯 | 받는 피해에서 5를 뺀다. |
| [방어의 노래: 2](https://bg3.wiki/wiki/Song_of_Defence) | 2레벨 주문 슬롯 | 받는 피해에서 10을 뺀다. |
| [방어의 노래: 3](https://bg3.wiki/wiki/Song_of_Defence) | 3레벨 주문 슬롯 | 받는 피해에서 15를 뺀다. |
| [방어의 노래: 4](https://bg3.wiki/wiki/Song_of_Defence) | 4레벨 주문 슬롯 | 받는 피해에서 20을 뺀다. |
| [방어의 노래: 5](https://bg3.wiki/wiki/Song_of_Defence) | 5레벨 주문 슬롯 | 받는 피해에서 25를 뺀다. |
| [방어의 노래: 6](https://bg3.wiki/wiki/Song_of_Defence) | 6레벨 주문 슬롯 | 받는 피해에서 30을 뺀다. |
| [영혼 승천](https://bg3.wiki/wiki/Soul_Ascension_(reaction)) |  | 몸부림치는 영혼의 기둥으로 아군 캠비온을 [승천](https://bg3.wiki/wiki/Hellfire_Cambion_(Condition))시키며, 기둥 안에 든 악마가 아닌 모든 존재에게 6d10 [사령](https://bg3.wiki/wiki/Necrotic) 피해를 준다. |
| [영혼 포획의 은혜](https://bg3.wiki/wiki/Soul_Catching_Boon) |  | 다음 [명중 굴림](attacks.md)에 +5 보너스를 얻는다. |
| [영혼 포획의 기량](https://bg3.wiki/wiki/Soul_Catching_Prowess) |  | 다음 [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)에 +5 보너스를 얻는다. |
| [유령의 형상](https://bg3.wiki/wiki/Spectral_Aspect) |  | 타격을 받은 뒤 [유령의 형상](https://bg3.wiki/wiki/Spectral_Aspect_(Condition))을 취한다. |
| [그림자 분열](https://bg3.wiki/wiki/Splinter_Shadow) | 반응 | 광휘 피해를 주지 않는 근접 공격을 받으면 자신의 일부를 떼어 내 그림자에서 새로운 분신을 만들어 낸다. |
| [폭풍의 격노](https://bg3.wiki/wiki/Storm's_Fury_(passive_feature)) | 반응 | 근접 공격에 맞으면 공격자에게 번개 피해를 주고 뒤로 밀어낼 수 있다. |
| [승화](https://bg3.wiki/wiki/Legendary_Action:_Sublimation_(condition)) |  | 적들을 순금으로 바꾸려 시도한다. |
| [최상급 기스양키 쳐내기](https://bg3.wiki/wiki/Supreme_Githyanki_Parry) | 반응 | 비무장 공격과 무기 공격을 쳐내 피해를 20 줄인다. |
| [끈기](https://bg3.wiki/wiki/Tenacity) | 반응 | 근접 공격이 빗나가도 [근력](abilities/strength.md) [수정치](https://bg3.wiki/wiki/Modifier)만큼의 [타격](https://bg3.wiki/wiki/Bludgeoning) 피해(최소 1)를 준다. |
| [죽음의 황무지](https://bg3.wiki/wiki/Legendary_Action:_The_Dead_Wastes_(condition)) |  | 새 시체에서 사령 균열을 [연다](https://bg3.wiki/wiki/The_Dead_Wastes). 균열은 각자의 턴이 시작될 때 언데드의 [생명력](hit-points.md)을 4d6 치유하고 살아 있는 크리처에게 4d6 [사령](https://bg3.wiki/wiki/Necrotic) 피해를 준다. |
| [혼돈의 조류](https://bg3.wiki/wiki/Tides_of_Chaos) | 혼돈의 조류 충전 | 다음 [명중 굴림](attacks.md), [능력 판정](abilities.md), [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)에 [이점](advantage.md)을 얻는다. 이후 [야생 마법](https://bg3.wiki/wiki/Wild_Magic_(passive_feature)) 격동이 일어날 확률이 높아진다. |
| [쏟아지는 언데드의 힘](https://bg3.wiki/wiki/Legendary_Action:_Torrential_Undeath_(condition)) |  | 턴마다 한 번, 적중당하면 영적 에너지의 탄막을 터뜨려 언데드에게 [수호 망령](https://bg3.wiki/wiki/Guardian_Wraiths)을 부여하고 다른 크리처는 [분노한 영혼](https://bg3.wiki/wiki/Wrathful_Spirits)으로 괴롭힌다. |
| [죽음의 손길](https://bg3.wiki/wiki/Touch_of_Death) | 신성 변환 충전 | 근접 공격으로 크리처를 적중시킬 때 [신성 변환 충전](https://bg3.wiki/wiki/Channel_Divinity_Charge)을 써서 추가 [사령](https://bg3.wiki/wiki/Necrotic) 피해를 줄 수 있다. |
| [정밀 타격 반격](https://bg3.wiki/wiki/True_Strike_Riposte) | 반응 | 크리처의 근접 공격이 자신에게 빗나가면 반격하고 [정밀 타격](https://bg3.wiki/wiki/True_Strike_(Condition))을 얻을 수 있다. |
| [투나라스의 포옹](https://bg3.wiki/wiki/Legendary_Action:_Tu'narath's_Embrace_(condition)) |  | [행동불능 상태](https://bg3.wiki/wiki/Incapacitated_(status_group))의 대상이 된 아군을 [포옹](https://bg3.wiki/wiki/Tu'narath's_Embrace_(condition))으로 보호하며, 이 포옹은 [임시 생명력](https://bg3.wiki/wiki/Temporary_Hit_Points) 50도 준다. |
| [폭군의 낙인](https://bg3.wiki/wiki/Legendary_Action:_Tyrannical_Branding_(condition)) |  | 대상에게 [폭군의 저주](https://bg3.wiki/wiki/Tyrannical_Curse)를 건다. |
| [굳건한 보호](https://bg3.wiki/wiki/Unflinching_Protection) | 반응 | 아군이 적에게 적중당하려 할 때 [반응](resources.md)을 써서 그 공격이 자동으로 빗나가게 할 수 있다. [긴 휴식](https://bg3.wiki/wiki/Long_Rest)마다 한 번 쓴다. |
| [불안정한 역류](https://bg3.wiki/wiki/Unstable_Backlash) | 반응 | [격노](https://bg3.wiki/wiki/Rage_(condition)) 중에 피해를 받거나 [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)에 실패하면 또 다른 [야생 마법 효과](https://bg3.wiki/wiki/Wild_Magic_table_(barbarian))를 발동시킨다. 이 효과가 현재의 야생 마법 효과를 대체한다. |
| [용맹한 공격](https://bg3.wiki/wiki/Valiant_Attack) | 바드의 고양감 | 자신의 [명중 굴림](attacks.md)에 +1d6 보너스를 더한다. |
| [용맹한 피해](https://bg3.wiki/wiki/Valiant_Damage) | 바드의 고양감 | 자신의 무기 공격에 +1d6 피해를 추가로 더한다. |
| [용맹한 방어](https://bg3.wiki/wiki/Valiant_Defence) | 바드의 고양감 | 자신의 [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)이나 [방어력](armour-class.md)에 +1d6 보너스를 더한다. |
| [흡혈 무리](https://bg3.wiki/wiki/Legendary_Action:_Vampiric_Swarm_(condition)) |  | 적이 다가올 때마다 흡혈박쥐 무리를 불러낸다. 대상은 뒤로 밀려나고 [무리에 뒤덮임](https://bg3.wiki/wiki/Swarmed_(Condition)) 상태가 될 수 있다. |
| [복수심에 찬 아버지](https://bg3.wiki/wiki/Vengeful_Father_(passive_feature)) |  | 가족이 죽거나 생명력이 낮아지면 [격노](https://bg3.wiki/wiki/Owlbear's_Rage_(Tactician)_(Condition))에 들어간다. [복수심에 찬 아버지](https://bg3.wiki/wiki/Vengeful_Father)를 사용한다. |
| [복수심에 찬 놀이 친구](https://bg3.wiki/wiki/Legendary_Action:_Vengeful_Playmate_(condition)) |  | 소환된 그림자가 파괴된 뒤 한 구역을 [쇠약의 정적](https://bg3.wiki/wiki/The_Wasting_Quiet_(condition))으로 [뒤덮는다](https://bg3.wiki/wiki/Vengeful_Playmate). |
| [상실의 통곡](https://bg3.wiki/wiki/Wail_of_Loss) |  | 말루스 쏜이 모든 조수에게 동시에 [상실의 통곡](https://bg3.wiki/wiki/Wail_of_Loss_(Assistant))을 시전하게 했다. |
| [전쟁 시전자: 기회 주문](https://bg3.wiki/wiki/War_Caster:_Opportunity_Spell) | 반응 | 범위 밖으로 이동하는 크리처에게 [전격의 손아귀](https://bg3.wiki/wiki/Shocking_Grasp)를 시전한다. |
| [전쟁 신의 축복](https://bg3.wiki/wiki/War_God's_Blessing) | 반응 + 신성 변환 충전 | 근처의 아군의 [명중 굴림](attacks.md)에 +10 보너스를 준다. |
| [수호의 섬광](https://bg3.wiki/wiki/Warding_Flare) | 반응 | 공격자에게 [불리점](advantage.md)을 주어 공격이 빗나가게 할 수 있다. |
| [시드는 베기](https://bg3.wiki/wiki/Withering_Cut) | 반응 | 근접 무기로 크리처를 적중시키면 반응을 써서 [숙련 보너스](https://bg3.wiki/wiki/Proficiency_Bonus)만큼 추가 사령 피해를 줄 수 있다. |
| [폭풍의 분노: 번개](https://bg3.wiki/wiki/Wrath_of_the_Storm) | 반응 | 근처의 적이 자신을 공격하면 2d8 [번개](../unsorted/lightning.md) 피해를 주는 [폭풍의 분노: 번개](https://bg3.wiki/wiki/Wrath_of_the_Storm:_Lightning)로 반격할 수 있다. |
| [폭풍의 분노: 천둥](https://bg3.wiki/wiki/Wrath_of_the_Storm) | 반응 | 근처의 적이 자신을 공격하면 2d8 [천둥](https://bg3.wiki/wiki/Thunder) 피해를 주는 [폭풍의 분노: 천둥](https://bg3.wiki/wiki/Wrath_of_the_Storm:_Thunder)으로 반격할 수 있다. |

## 버그

- 내성 굴림에 대한 반응은 [비틀거리는](https://bg3.wiki/wiki/Staggering_Smite), [천둥의](https://bg3.wiki/wiki/Thunderous_Smite), [분노의](https://bg3.wiki/wiki/Wrathful_Smite) 강타와 [큰 놈 쓰러뜨리기](https://bg3.wiki/wiki/Topple_the_Big_Folk)의 내성 굴림을 무시한다.
- 대부분의 반응은 보통 [변이](https://bg3.wiki/wiki/Polymorphed)와 [야생 변신](../features/actions/wild-shape.md) 같은 형태 변화 상태에서 비활성화된다 (단, [변장](https://bg3.wiki/wiki/Disguise_Self_(condition))이나 [별 형상](https://bg3.wiki/wiki/Starry_Form)은 해당하지 않는다). 그러나 크리처가 변장이나 별의 형상 상태를 동시에 가지고 있으면 잘못 활성화된다.

## 비고 및 참고 자료

1. ↑ *발더스 게이트 3*에서 반응으로 구현된 많은 클래스 특성은 *발더스 게이트 3*의 기반인 D&D 5판에서는 반응이 아니다. 이 변경은 반응이 개발 후반부에야 게임에 추가되었기 때문일 수 있다.
2. ↑ 이 제한은 `InterruptContext` 플래그 `OnPostRoll`과 `OnPreDamage`에 내재된 것이다. `OnPostRoll` 반응은 지속 효과 특성의 `StatsFunctors`에 있는 `SavingThrow()` 호출에는 발동될 수 있지만 `Conditions`에 있는 호출에는 발동되지 않는다. `OnPostRoll` 반응은 함수 인자 안에 중첩된 `SavingThrow()` 호출을 무시한다.
3. ↑ 더 정확히는 내장된 반응 효과만 무시된다. 반응이 `UseSpell()`을 통해 시작한 행동은 무시되지 않는다.
4. ↑ 4.0 4.1 4.2 4.3 관련 내성 굴림은 숨겨진 지속 효과 특성이 수행한다.
5. ↑ `Mods/Shared/Scripts/thoth/helpers/CommonConditions.khn`의 `IsAbleToReact` 정의, `EnableCondition` 필드 데이터(변이의 경우), `InterruptWhileInvisible` 플래그에서 확인한 내용이다. 반응은 변이와 `IsAbleToReact`를 둘 다 확인하거나, 하나만 확인하거나, 어느 것도 확인하지 않을 수 있다.
