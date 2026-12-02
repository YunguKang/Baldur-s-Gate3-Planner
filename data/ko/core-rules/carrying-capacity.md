---
id: carrying-capacity
title_en: Carrying capacity
title_ko: 운반 한도
translation: {status: draft, translator: fable, glossary: 0.2-draft}
section: core-rules
source_url: https://bg3.wiki/wiki/Carrying_capacity
source_revision: 445165
source_lastmod: '2026-11-16T20:50:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Gameplay mechanics
---

# 운반 한도 (Carrying capacity)

**운반 한도**는 캐릭터가 얼마나 많은 무게를 운반할 수 있는지를 나타내는 수치다.

- 이 값에 가까워지면 이동과 그 밖의 능력에 페널티가 적용된다.
  - 이 값의 80%를 넘으면 [과적](../conditions/encumbered.md) 상태가 된다.
  - 이 값의 93.33%(물론 순환소수)를 넘으면 [심한 과적](../conditions/heavily-encumbered.md) 상태가 된다.
  - (한도가 줄어들지 않은 상태에서) 이 값의 100%를 넘는 것은 일반적으로 의도된 상황이 아니지만, [보관함](../items/other/containers.md)을 이용하면 가능한 경우가 있다.
- 처음에는 (40+10×근력)kg, 또는 같은 값인 (80+20×근력)lb로 계산되며, 근력이 변할 때마다 그에 맞게 갱신된다.
  - 이 값에는 아래 표의 수정치 중 **가장 높은 것 하나**만 곱할 수 있다. 여러 효과는 중첩되지 *않으며*, [바프락의 탐욕](https://bg3.wiki/wiki/Vaprak's_Greed)과 [인간의 다재다능](https://bg3.wiki/wiki/Human_Versatility)의 경우만 예외다.
    - 예를 들어 근력이 27이고 [황소의 힘](https://bg3.wiki/wiki/Bull's_Strength_(condition))을 가진 캐릭터의 운반 한도는 2.00×(40+(10×27))kg=620kg(또는 1240 lbs)이다. 여기에 더해 인간이거나, [축소](https://bg3.wiki/wiki/Reduced) 또는 [확대](https://bg3.wiki/wiki/Enlarged) 상태가 되거나, [거상의 영약](https://bg3.wiki/wiki/Elixir_of_The_Colossus_(condition))이나 [야수의 면모: 곰](https://bg3.wiki/wiki/Aspect_of_the_Beast:_Bear)을 얻어도 이 값은 더 변하지 않는다.
    - 그 결과 인간은 사실상 운반 한도 감소에 면역이다.

| 효과 | 수정치 | 출처 | 지속 시간 |
|---|---|---|---|
| [축소](https://bg3.wiki/wiki/Reduced) | x0.75 | [축소의 기름](https://bg3.wiki/wiki/Oil_of_Diminution) | 지속 시간: 2턴 |
| [축소](https://bg3.wiki/wiki/Reduced) | x0.75 | [세탄](https://bg3.wiki/wiki/Sethan) ([세탄: 축소](https://bg3.wiki/wiki/Sethan:_Reduce)) | 지속 시간: 5턴 |
| [축소](https://bg3.wiki/wiki/Reduced) | x0.75 | [축소](https://bg3.wiki/wiki/Reduce) | 지속 시간: 10턴 |
| [확대](https://bg3.wiki/wiki/Enlarged) | x1.25 | [확대](https://bg3.wiki/wiki/Enlarge) | 지속 시간: 10턴 |
| [확대](https://bg3.wiki/wiki/Enlarged) | x1.25 | [확대 (두에르가)](https://bg3.wiki/wiki/Enlarge_(duergar)) | 지속 시간: 10턴 |
| [확대](https://bg3.wiki/wiki/Enlarged) | x1.25 | [빅보이의 장난감](https://bg3.wiki/wiki/Bigboy's_Chew_Toy) ([덩치 큰 친구가 누구야?](https://bg3.wiki/wiki/Whossa_Large_Fellow%3F)) | 지속 시간: 10턴 |
| [거상의 영약](https://bg3.wiki/wiki/Elixir_of_The_Colossus_(condition)) | x1.25 | [거상의 영약](https://bg3.wiki/wiki/Elixir_of_the_Colossus) | 지속 시간: [긴 휴식](https://bg3.wiki/wiki/Long_rest)까지 |
| [인간의 다재다능](https://bg3.wiki/wiki/Human_Versatility) | x1.25 | [인간](../races/human.md) 지속 효과 종족 특성. | 영구 |
| [바프락의 탐욕](https://bg3.wiki/wiki/Vaprak's_Greed) | x1.25 | [거인 (바바리안 하위 클래스)](../classes/subclasses/giant-barbarian-subclass.md) 지속 효과. | 해당 하위 클래스를 사용하는 동안 |
| [바프락의 탐욕](https://bg3.wiki/wiki/Vaprak's_Greed) + [인간의 다재다능](https://bg3.wiki/wiki/Human_Versatility) | x1.50 |  | 특수한 경우 |
| [황소의 힘](https://bg3.wiki/wiki/Bull's_Strength_(condition)) | x2.00 | [능력 강화: 황소의 힘](https://bg3.wiki/wiki/Bull's_Strength) | 지속 시간: [긴 휴식](https://bg3.wiki/wiki/Long_rest)까지 |
| [황소의 힘](https://bg3.wiki/wiki/Bull's_Strength_(condition)) | x2.00 | [강력한 옷](https://bg3.wiki/wiki/The_Mighty_Cloth) | 장착하는 동안 |
| [야수의 면모: 곰](https://bg3.wiki/wiki/Aspect_of_the_Beast:_Bear) | x2.00 | [야생의 심장](../classes/subclasses/wildheart.md) 동물 면모 선택. | 선택되어 있는 동안 |
| [아스트랄 중력](https://bg3.wiki/wiki/Astral_Gravity) | x3.00 | (상황에 따라) | [아스트랄계](https://bg3.wiki/wiki/Astral_Plane)에 있는 동안 |
