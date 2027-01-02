# Occultism — przerób surowców w tierze 3 i 4

**ATM10AERO 0.7.1 · Minecraft 1.21.1 · Occultism 1.224.4**

Zweryfikowano 2027-01-01 na podstawie przepisów i tagów
z zainstalowanej paczki, jej skryptów KubeJS, tabel łupów rud oraz ustawień
`config/occultism-server.toml` Rosharu i QuestionMarka. Oba serwery mają takie
same mnożniki opisanych duchów. Wyniki są wyliczeniami z tych danych.

Zestawienie obejmuje grupy rud dostępne w paczce, surowe metale, pyły,
kamienie szlachetne i dodatkowe przemiany Crushera oraz Crystallizera.
Podane ciągi służą maksymalizacji ilości materiału z posiadanej rudy przy
użyciu kopania i duchów Occultism. Wiersze z dodatkowymi maszynami podają
nazwę potrzebnego moda lub urządzenia.

## Spis treści

- [Szybki wybór linii](#szybki-wybór-linii)
- [Co zmienia tier 4](#co-daje-przejście-z-tieru-3-na-tier-4)
- [Metale z Raw](#metale--gotowe-sztabki-z-raw)
- [Kamienie szlachetne, Quartz, Coal i Redstone](#kamienie-szlachetne-quartz-coal-i-redstone)
- [Wyjątki: Black Quartz, Dark Gem, siarka, sól i Saltpeter](#wyjątki-zmieniające-wybór-metody)
- [Surowce Modern Industrialization](#surowce-modern-industrialization)
- [Pozostałe rudy](#pozostałe-rudy-z-paczki)
- [Wyższe poziomy Fortune](#wyższe-poziomy-fortune)
- [Odzyskiwanie klejnotów z pyłów](#gotowe-pyły-do-odzyskiwania-w-crystallizerze)
- [Dodatkowe przemiany](#dodatkowe-surowce-i-przydatne-przemiany)
- [Clumps z Mekanism](#clumps-z-mekanism)
- [Gotowe sztabki i stopy](#gotowe-sztabki-i-stopy-jako-wejście-crushera)
- [Przepływ przedmiotów](#jak-ustawić-przepływ-przedmiotów)
- [Sześć tagów filtrów Pipez](#sześć-tagów-filtrów-pipez)

## Jak czytać zestawienie

- **Ore** oznacza cały blok rudy, np. Copper Ore lub Deepslate Copper Ore.
- **Raw** oznacza wydobytą bryłkę, np. Raw Copper.
- **Block of Raw…** zawiera 9 bryłek Raw.
- **Dust / Powdered…** oznacza pył. Różne mody mogą nadawać mu różne nazwy.
- **Ingot** oznacza gotową sztabkę, a **Block of…** zwykle zawiera 9 sztabek.
- Liczby w tabelach odnoszą się do **jednego przedmiotu wskazanego jako wejście**.
- Główne tabele porównujące kopanie zakładają **Fortune III** i średni uzysk z wielu bloków.
  Wynik gwarantowany z przepisu ma zwykłą liczbę. Średnia losowego kopania
  jest oznaczona znakiem **≈**.
- Wyższe Fortune może zmienić zwycięską metodę. Progi są w sekcji
  [Wyższe poziomy Fortune](#wyższe-poziomy-fortune).

Gotowe tagi automatyzacji mają osobny profil: **diamentowy kilof z Fortune VIII
i Crushery T3**, z możliwością przełączenia na T4. Szczegóły są w sekcji
[Sześć tagów filtrów Pipez](#sześć-tagów-filtrów-pipez).

## Szybki wybór linii

Poniższy skrót odpowiada porównaniu z Fortune III. Gotowe filtry niżej mają
osobny, przeliczony profil Fortune VIII.

| Co przerabiasz | Zalecana kolejność |
| --- | --- |
| Metale mające Raw, np. Iron, Gold, Copper | Fortune → Raw → Crusher → Dust → Smelter → sztabki |
| Diamond, Emerald, Quartz i większość pozostałych kryształów | Silk Touch → Ore → Crusher → Dust → Crystallizer → kryształy |
| Coal | Silk Touch → Coal Ore → Crusher → Coal Dust → Crystallizer → Coal |
| Redstone | Silk Touch → Redstone Ore → Crusher → gotowy Redstone |
| Ancient Debris | Wydobyty Ancient Debris → Crusher → Netherite Scrap Dust → Smelter → Netherite Scrap |
| Black Quartz | Silk Touch → Black Quartz Ore → Crusher → Black Quartz Dust → Crystallizer → Black Quartz |
| Dark Gem, siarka Railcraft, Saltpeter | Zastosuj osobne wiersze z sekcji wyjątków |

**Block of Raw Copper i Block of Copper to różne wejścia.** Pierwszy zawiera
9 surowych bryłek i zachowuje bonus Crushera. Drugi zawiera gotowe sztabki:
rozłożenie go na 9 sztabek i zmielenie da łącznie 9 pyłów. Ponowne mielenie
gotowego metalu zachowuje ilość, więc linię kończ na produkcie z tabeli.

## Co daje przejście z tieru 3 na tier 4

| Duch | Tier 3 — Afrit | Tier 4 — Marid |
| --- | --- | --- |
| Crusher, mnożnik bazowej liczby wyników przepisu | ×2 | ×3 |
| Crystallizer, mnożnik bazowej liczby wyników przepisu | ×2 | ×3 |
| Crusher, współczynnik czasu przepisu | 0,5 | 0,3 |
| Crystallizer, współczynnik czasu przepisu | 0,3 | 0,1 |
| Smelter, współczynnik czasu przepisu | 0,1 | 0,01 |

**Zwykła linia metali zachowuje kolejność i rośnie z 4 do 6 sztabek na Raw.**
Linia Diamond Ore → Crusher → Crystallizer rośnie z 6 do 9 diamentów na rudę.
Smelter zachowuje liczbę wyników określoną przez przepis i zyskuje szybkość.
Współczynniki czasu dotyczą samego przetwarzania. Chodzenie, podnoszenie
i odkładanie przedmiotów wpływają na tempo całej instalacji.

Przemiana pyłu w kamień szlachetny ma zwykle stałe **1 → 1**. Taka konwersja
zachowuje ten przelicznik także w tierze 4. Bonus do ilości pochodzi wtedy
z etapu przerobu całej rudy przez Crushera.

## Metale — gotowe sztabki z Raw

**Dla poniższych materiałów kieruj Raw → Crusher → Dust → Smelter.**
Najpierw wydobądź rudę kilofem z Fortune, jeżeli sam decydujesz o sposobie
jej zebrania. Każdy materiał ma również przepis na bezpośrednie kruszenie
całej rudy. Z jednej rudy powstają wtedy 4 pyły w T3 lub 6 w T4.

| Surowiec | Wejście | Sztabki po Crusherze i Smelterze T3 | Sztabki po Crusherze i Smelterze T4 |
| --- | --- | ---: | ---: |
| Allthemodium | 1 Raw | 4 | 6 |
| Aluminum | 1 Raw | 4 | 6 |
| Antimony | 1 Raw | 4 | 6 |
| Azure Silver | 1 Raw | 4 | 6 |
| Copper | 1 Raw | 4 | 6 |
| Crimson Iron | 1 Raw | 4 | 6 |
| Gold | 1 Raw | 4 | 6 |
| Iesnium | 1 Raw | 4 | 6 |
| Iridium | 1 Raw | 4 | 6 |
| Iron | 1 Raw | 4 | 6 |
| Lead | 1 Raw | 4 | 6 |
| Nickel | 1 Raw | 4 | 6 |
| Osmium | 1 Raw | 4 | 6 |
| Platinum | 1 Raw | 4 | 6 |
| Silver | 1 Raw | 4 | 6 |
| Tin | 1 Raw | 4 | 6 |
| Unobtainium | 1 Raw | 4 | 6 |
| Uranium | 1 Raw | 4 | 6 |
| Vibranium | 1 Raw | 4 | 6 |
| Zinc | 1 Raw | 4 | 6 |

**Przykłady**

- 64 Raw Iron → **256 Iron Ingots w T3** albo **384 w T4**.
- 1 Block of Raw Copper → **36 Copper Ingots w T3** albo **54 w T4**.
- Zwykła ruda miedzi daje przy kopaniu 2–5 Raw Copper już bez Fortune.
  Z Fortune III zakres wynosi 2–20 Raw Copper, czyli **8–80 sztabek w T3**.
- Zwykła ruda żelaza lub złota z Fortune III daje 1–4 Raw, czyli
  **4–16 sztabek w T3** albo **6–24 w T4**.

Wszystkie powyższe metale mają przepis na **Block of Raw… → Crusher**.
Przelicznik wynosi **36 pyłów w T3** i **54 w T4** na blok zawierający 9 Raw.
To wygodny sposób podawania większych zapasów do przerobu.

**Iesnium** wymaga odpowiedniego kilofa z Occultism do zebrania rudy.
**Aluminum z boksytu** ma osobną drogę opisaną niżej.
**Yellorite / Raw Yellorium** korzysta w tej paczce również z tagów uranu,
więc można skierować Raw Yellorium do uranowej linii Crusher → Smelter.
Końcowy przedmiot zależy od ujednolicania materiałów paczki.

### Nether Gold Ore

**Silk Touch → Nether Gold Ore → Crusher → Gold Dust → Smelter.**
Jedna ruda daje **4 sztabki w T3** albo **6 w T4**.
Kopanie tej odmiany daje samorodki, dlatego do tej linii zachowaj cały blok.

### Ancient Debris

**Ancient Debris → Crusher → Netherite Scrap Dust → Smelter → Netherite Scrap.**
Jedna sztuka Ancient Debris daje **4 Netherite Scrap w T3** albo **6 w T4**.
Do otrzymania całego bloku przy kopaniu wystarczy odpowiedni kilof.
Fortune zachowuje pojedynczy drop Ancient Debris.

## Kamienie szlachetne, Quartz, Coal i Redstone

Dla podanych rud najlepszy średni uzysk przy Fortune III daje zachowanie
całego bloku i przepuszczenie go przez wskazaną linię.
Przepisy obejmują odpowiednie odmiany Deepslate i inne odmiany należące
do tego samego tagu rudy.

| Materiał końcowy | Kolejność od 1 bloku rudy | Wynik T3 | Wynik T4 |
| --- | --- | ---: | ---: |
| Arcane Crystal | Silk Touch → Crusher → Dust → Crystallizer | **6** | **9** |
| Cinnabar | Silk Touch → Crusher → Dust → Crystallizer | **6** | **9** |
| Diamond | Silk Touch → Crusher → Dust → Crystallizer | **6** | **9** |
| Emerald | Silk Touch → Crusher → Dust → Crystallizer | **6** | **9** |
| Fluorite | Silk Touch → Crusher → Dust → Crystallizer | **12** | **18** |
| Lapis Lazuli | Silk Touch → Crusher → Dust → Crystallizer | **18** | **27** |
| Peridot | Silk Touch → Crusher → Dust → Crystallizer | **6** | **9** |
| Nether Quartz | Silk Touch → Crusher → Dust → Crystallizer | **6** | **9** |
| Ruby | Silk Touch → Crusher → Dust → Crystallizer | **6** | **9** |
| Sapphire | Silk Touch → Crusher → Dust → Crystallizer | **6** | **9** |
| Coal | Silk Touch → Crusher → Coal Dust → Crystallizer | **4** | **6** |
| Redstone | Silk Touch → Crusher → magazyn | **8** | **12** |

**64 Diamond Ore lub Deepslate Diamond Ore → 384 Diamonds w T3 albo 576 w T4.**
**64 Lapis Ore → 1152 Lapis Lazuli w T3 albo 1728 w T4.**

Bezpośredni Crystallizer też przyjmuje większość tych rud. Dla Diamond,
Emerald, Quartz, Ruby, Sapphire, Peridot, Cinnabar i Arcane Crystal daje
**4 sztuki w T3** albo **6 w T4** na rudę. Dla Lapis daje **12 / 18**,
a dla Fluorite **8 / 12**. Ten wariant wymaga jednego etapu.

Crystallizer T4 przerabiający Diamond Ore bezpośrednio daje tyle samo
diamentów co pełna linia Crusher T3 → Crystallizer T3. Pełna linia T4
podnosi uzysk do 9.

## Wyjątki zmieniające wybór metody

### Black Quartz

**Silk Touch → Black Quartz Ore → Crusher → Black Quartz Dust → Crystallizer.**
Wynik to **6 Black Quartz w T3** i **9 w T4** na rudę.
Odczyt działającego QuestionMarka potwierdził `neovitae:black_quartz_dust`
w `c:dusts/black_quartz`; ten wariant jest tworzony dynamicznie i nie był widoczny
w poprzednim odczycie samych JAR-ów. Bezpośredni Crystallizer nadal działa,
ale daje mniej: 4 / 6. Przy Fortune VIII lepsza pozostaje pełna linia Crushera.

### Dark Gem z EvilCraft

| Wariant | Zalecana kolejność | Wynik z 1 rudy |
| --- | --- | ---: |
| T3 z Fortune III | Fortune III → gotowe Dark Gems + Dark Gem Crushed → dodatkowy pył do Crystallizera | **≈8,5 Dark Gem łącznie** |
| T4 z Fortune III | Silk Touch → Crusher T4 → Dark Gem Crushed → Crystallizer | **9 Dark Gem** |

Ruda Dark Gem przy Fortune III daje średnio **6 gotowych klejnotów**
oraz **2,5 Dark Gem Crushed**. Crystallizer odzyskuje z każdej sztuki
Dark Gem Crushed jeden Dark Gem. Gwarantowany przerób rudy przez Crushera
daje 6 w T3 i 9 w T4. Dlatego przy założonym Fortune III zmienia się wybór.
Od **Fortune IV** kopanie ponownie wygrywa średnim uzyskiem także z T4.

### Sulfur, Salt i Saltpeter

| Ruda | Zalecana metoda T3 przy Fortune III | Wynik T3 na rudę | Zalecana metoda T4 przy Fortune III | Wynik T4 na rudę |
| --- | --- | ---: | --- | ---: |
| Sulfur Ore — AllTheOres | Silk Touch → Crusher → gotowy Sulfur / pył | **6** | Silk Touch → Crusher | **9** |
| Sulfur Ore — Railcraft | Fortune III → gotowy Sulfur Dust | **≈7,7** | Silk Touch → Crusher | **9** |
| Salt Ore — AllTheOres / Modern Industrialization | Silk Touch → Crusher → gotowa sól | **4** | Silk Touch → Crusher | **6** |
| Saltpeter Ore — Railcraft | Fortune III → gotowy Saltpeter Dust | **≈8,8** | Fortune III → gotowy Saltpeter Dust | **≈8,8** |

Rudy siarki z AllTheOres i Railcraft mają różne zwykłe dropy mimo wspólnego
przepisu Crushera. Dla siarki Railcraft **Fortune IV** daje już średnio
więcej niż 9 pyłów z Crushera T4. Bezpośrednie kruszenie Saltpeter Ore
daje tylko 4 pyły w T3 lub 6 w T4.

## Surowce Modern Industrialization

| Surowiec | Zalecana kolejność | Wynik po Crusherze T3 | Wynik po Crusherze T4 | Dalszy etap |
| --- | --- | ---: | ---: | --- |
| Titanium | Fortune → Raw Titanium → Crusher | 4 Titanium Dust na Raw | 6 na Raw | Przetwarzanie hutnicze MI |
| Tungsten | Fortune → Raw Tungsten → Crusher | 4 Tungsten Dust na Raw | 6 na Raw | Przetwarzanie hutnicze MI |
| Bauxite | Silk Touch → Bauxite Ore → Crusher | 4 Bauxite Dust na rudę | 6 na rudę | Electrolyzer z MI |
| Monazite | Silk Touch → Monazite Ore → Crusher | 4 Monazite Dust na rudę | 6 na rudę | Centrifuge z MI |
| Lignite Coal — celem jest pył | Silk Touch → Lignite Coal Ore → Crusher | 4 Lignite Coal Dust na rudę | 6 na rudę | Pył do przepisów MI |
| Lignite Coal — celem są bryłki | Fortune → gotowy Lignite Coal | Zależnie od Fortune | Zależnie od Fortune | Bryłki do magazynu |

Titanium Dust i Tungsten Dust wymagają receptur MI. Smelter Occultism
obsługuje receptury Minecraft Furnace, Blast Furnace, Smoker i Campfire.
**Blast Furnace z Modern Industrialization jest osobną maszyną.**

Z 10 Bauxite Dust Electrolyzer MI otrzymuje **4 Aluminum Dust** i dodatkowo
3 Titanium Tiny Dust. Aluminum Dust można następnie skierować do Smeltera.
To wydajniejsza droga do aluminium niż przepis MI zamieniający jeden
Bauxite Dust w jeden Aluminum Nugget.

Z 9 Monazite Dust Centrifuge MI otrzymuje po **3 pyły Neodymium, Yttrium
i Cadmium**, z dodatkową szansą na hel.

Titanium i Tungsten mają również przepisy na całe bloki Raw, dające
36 pyłów w T3 albo 54 w T4.

## Pozostałe rudy z paczki

Poniższe surowce mają własne sposoby wydobycia i obróbki. Wskazana kolejność
jest wspólna dla T3 i T4. Wyższy Smelter przyspiesza obsługiwany przetop.

| Surowiec / grupa rud | Zalecana kolejność w tej paczce |
| --- | --- |
| Anglesite — Extreme Reactors | Fortune → Anglesite Crystal → magazyn |
| Benitoite — Extreme Reactors | Fortune → Benitoite Crystal → magazyn |
| Bort — Silent Gear | Fortune → Bort → magazyn |
| Cloggrum — Undergarden | Fortune → Raw Cloggrum → Smelter → Cloggrum Ingot, 1 na Raw |
| Dimensional Shards — RFTools | Fortune → Dimensional Shard → magazyn |
| Draconium — Draconic Evolution | Fortune → Draconium Dust → Smelter → Draconium Ingot, 1 na pył |
| Froststeel — Undergarden | Fortune → Raw Froststeel → Smelter → Froststeel Ingot, 1 na Raw |
| Hellforged / Dungeon Ore — NeoVitae | Fortune → Raw Demonite → Smelter → Hellforged Ingot, 1 na Raw |
| Inferium — Mystical Agriculture / Agradditions | Fortune → Inferium Essence → magazyn |
| Prosperity — Mystical Agriculture / Agradditions | Fortune → Prosperity Shard → magazyn |
| Regalium — Undergarden | Fortune → Regalium Crystal → magazyn |
| Rogdorium — Undergarden | Fortune → Rogdorium → magazyn |
| Runic Stone / Runic Deepslate / Runic Darkstone — Forbidden & Arcanus | Fortune → Rune → magazyn |
| Sal Ammoniac — Theurgy | Fortune → Sal Ammoniac Crystal → magazyn |
| Soulium — Mystical Agriculture | Fortune → Soulium Dust → crafting z Prosperity Ingot |
| Stella Arcanum — Forbidden & Arcanus | Wydobądź blok → 1 Stellarite Piece. Drop ma stałą ilość |
| Uraninite, odmiany Poor / zwykła / Dense — Powah | Fortune → Raw Uraninite → Smelter → Uraninite, 1 na Raw |
| Utherium — Undergarden | Fortune → Utheric Cluster → magazyn |
| Xychorium — wszystkie kolory z XyCraft | Fortune → kryształ odpowiedniego koloru → magazyn |

Te grupy mają receptury lub dropy użyte powyżej, a ich rudy i wydobyte
surowce nie mają kompletnej ścieżki mnożenia przez Crushera Occultism
w aktualnej paczce. Powah Uraninite ma własną drogę, odrębną od uranowej
linii Raw Uranium opisanej wcześniej.

Soulium Ingot powstaje w craftingu z **1 Prosperity Ingot i 2 Soulium Dust**.
W tabeli zachowano ten etap zamiast kierowania pyłu do Smeltera.

## Wyższe poziomy Fortune

Poniższe progi dotyczą **średniej z wielu bloków**. Od wskazanego poziomu
kopanie Fortune daje więcej gotowego materiału niż zachowanie rudy
i użycie zalecanej linii Occultism. Podano dokładnie odmianę rudy,
której dotyczy porównanie.

| Ruda | Fortune wygrywa z linią T3 od | Fortune wygrywa z linią T4 od |
| --- | --- | --- |
| Diamond, Emerald, Nether Quartz, Arcane Crystal, Ruby, Sapphire, Peridot, Cinnabar — standardowy pojedynczy drop z mnożnikiem Fortune | **XI** | **XVII** |
| Coal Ore — standardowy pojedynczy drop | **VII** | **XI** |
| Lapis Ore z Minecraft — bazowo 4–9 | **V** | **VIII** |
| Redstone Ore z Minecraft — bazowo 4–5 | **VIII** | **XVI** |
| Fluorite Ore z Mekanism — bazowo 2–4 | **VII** | **XI** |
| Black Quartz Ore z Actually Additions — porównanie z pełną linią Crusher → Dust → Crystallizer | **XI** | **XVII** |
| Dark Ore z EvilCraft — z odzyskaniem dodatkowego Dark Gem Crushed | **I** | **IV** |
| Sulfur Ore z Railcraft — bazowo 2–5 | **II** | **IV** |
| Saltpeter Ore z Railcraft — bazowo 3–5 | **I** | **II** |

Przy metalu z postacią Raw dodatkowy uzysk z Fortune nadal przechodzi
przez Crushera. Zwiększenie poziomu Fortune zwiększa więc wejście do
tej samej linii Raw → Dust → sztabka.

## Gotowe pyły do odzyskiwania w Crystallizerze

**Każdy poniższy przepis ma przelicznik 1 pył → 1 produkt zarówno w T3,
jak i T4.** To zestawienie przydaje się także przy porządkowaniu pyłów
z innych maszyn.

| Pył / przedmiot wejściowy | Produkt Crystallizera |
| --- | --- |
| Amethyst Dust | Amethyst Shard |
| Arcane Crystal Dust | Arcane Crystal |
| Certus Quartz Dust | Certus Quartz Crystal |
| Black Quartz Dust (NeoVitae) | Black Quartz |
| Charcoal Dust | Charcoal |
| Cinnabar Dust | Cinnabar |
| Coal Dust | Coal |
| Dark Gem Crushed | Dark Gem |
| Diamond Dust | Diamond |
| Emerald Dust | Emerald |
| Ender Pearl Dust | Ender Pearl |
| Entro Dust | Entro Crystal |
| Fluix Dust | Fluix Crystal |
| Fluorite Dust | Fluorite |
| Lapis Dust | Lapis Lazuli |
| Peridot Dust | Peridot |
| Quartz Dust | Quartz |
| Ruby Dust | Ruby |
| Sapphire Dust | Sapphire |

## Dodatkowe surowce i przydatne przemiany

| Wejście | Kolejność | Wynik T3 | Wynik T4 |
| --- | --- | ---: | ---: |
| 1 Blaze Rod | Crusher → Blaze Powder | 8 | 12 |
| 1 Breeze Rod | Crusher → Wind Charge | 8 | 12 |
| 1 Bone | Crusher → Bone Meal | 8 | 12 |
| 1 Demon's Dream Fruit | Crusher → Demon's Dream Seeds | 4 | 6 |
| 1 Prismarine Shard | Crystallizer → Prismarine Crystals | 2 | 3 |
| 1 Quartz Block | Crystallizer → Quartz | 4 | 4 |
| 1 Amethyst Block | Crystallizer → Amethyst Shard | 4 | 4 |
| 1 Obsidian | Crystallizer → Crying Obsidian | Dostępne od T4 | 1 |
| 1 Amethyst Cluster | Crystallizer → Budding Amethyst | Dostępne od T4 | 1 |

Amethyst Cluster do ostatniego przepisu zbierz Silk Touchem.

### Pyły bloków i ich odtwarzanie

| Materiał | Crusher T3 i T4 | Dalszy etap |
| --- | --- | --- |
| Obsidian | 1 blok → 1 Obsidian Dust | Crystallizer T3 lub T4 → 1 Obsidian |
| Ice | 1 blok → 1 Ice Dust | Crystallizer T3 lub T4 → 1 Ice |
| Packed Ice | 1 blok → 1 Packed Ice Dust | Crystallizer T3 lub T4 → 1 Packed Ice |
| Blue Ice | 1 blok → 1 Blue Ice Dust | Crystallizer T3 lub T4 → 1 Blue Ice |
| Calcite | 1 blok → 1 Calcite Dust | Crystallizer T3 lub T4 → 1 Calcite |
| Blackstone | 1 blok → 1 Blackstone Dust | Crystallizer T3 lub T4 → 1 Blackstone |
| End Stone | 1 blok → 1 End Stone Dust | Crystallizer T3 lub T4 → 1 End Stone |
| Otherstone | 1 blok → 1 Other Cobblestone | Bruk do magazynu lub przepisów |
| Otherrock | 1 blok → 1 Other Cobblerock | Bruk do magazynu lub przepisów |
| Sky Stone | 1 blok → 1 Sky Stone Dust | Pył do receptur AE2 |
| Brick | 1 cegła → 1 Brick Dust | Pył do przepisów |
| Carbon Plate | 1 płytka → 1 Carbon Dust | Pył do przepisów |
| Coal Coke | 1 sztuka → 1 Coal Coke Dust | Pył do przepisów |
| Netherite Scrap | 1 sztuka → 1 Netherite Scrap Dust | Smelter → 1 Netherite Scrap |
| Echo Shard | Przepis Crushera dostępny od T4, 1 sztuka → 1 Echo Dust | Crystallizer T4 → 1 Echo Shard |

Gotowe filtry `direct_storage` zachowują **Otherstone i Otherrock jako całe
bloki w magazynie**, pomijając pokazane wyżej kruszenie 1 → 1 na bruk.

Jeżeli masz **Burnt Otherstone** albo **Burnt Otherrock**, Crystallizer T3
lub T4 odtworzy odpowiednio **Otherstone** albo **Otherrock** w stosunku
1 → 1. Te spalone materiały mają osobne źródło opisane w JEI.

Przy Coal i Charcoal przemiana gotowej bryłki w pył i z powrotem zachowuje
ilość 1 → 1. Zwielokrotnienie Coal pochodzi z kruszenia całej rudy.

## Clumps z Mekanism

Jeżeli masz już półprodukt **Clump**, dostępna jest dodatkowa droga
**Clump → Crusher Occultism → Dirty Dust → Enrichment Chamber Mekanism
→ Dust → Smelter → sztabki**.

Jeden Clump daje **4 Dirty Dust w T3** albo **6 w T4**. Końcowy uzysk
wynosi odpowiednio 4 lub 6 sztabek po oczyszczeniu pyłu. Dotyczy następujących
materiałów mających w tej paczce aktywne przepisy i tagi Clump oraz Dirty Dust.

Allthemodium, Aluminum, Copper, Gold, Iridium, Iron, Lead, Nickel, Osmium, Platinum, Silver, Tin, Unobtainium, Uranium, Vibranium, Zinc.

## Gotowe sztabki i stopy jako wejście Crushera

**Dla każdego materiału poniżej 1 sztabka daje 1 pył zarówno w T3, jak i T4.**
Te przepisy służą do przygotowania pyłu do craftingu. Zwielokrotnienie
pochodzi z właściwej rudy, Raw lub Clump. Blok z 9 gotowych sztabek możesz
rozłożyć na sztabki, a następnie otrzymać łącznie 9 pyłów.

| Materiał | Odzyskanie sztabki z pyłu |
| --- | --- |
| Adamant | Smelter, 1 → 1 |
| Allthemodium | Smelter, 1 → 1 |
| Aluminum | Smelter, 1 → 1 |
| Annealed Copper | Właściwy przepis maszyny lub stopu w JEI |
| Antimony | Smelter, 1 → 1 |
| Azure Electrum | Smelter, 1 → 1 |
| Azure Silver | Smelter, 1 → 1 |
| Battery Alloy | Smelter, 1 → 1 |
| Beryllium | Właściwy przepis maszyny lub stopu w JEI |
| Biosteel | Smelter, 1 → 1 |
| Blaze Gold | Smelter, 1 → 1 |
| Brass | Smelter, 1 → 1 |
| Bronze | Smelter, 1 → 1 |
| Cadmium | Smelter, 1 → 1 |
| Chromium | Właściwy przepis maszyny lub stopu w JEI |
| Constantan | Smelter, 1 → 1 |
| Copper | Smelter, 1 → 1 |
| Crimson Iron | Smelter, 1 → 1 |
| Crimson Steel | Smelter, 1 → 1 |
| Cupronickel | Smelter, 1 → 1 |
| Duratium | Smelter, 1 → 1 |
| Electrum | Smelter, 1 → 1 |
| Enderium | Smelter, 1 → 1 |
| Energite | Smelter, 1 → 1 |
| Gold | Smelter, 1 → 1 |
| HE MOX | Właściwy przepis maszyny lub stopu w JEI |
| HE Uranium | Właściwy przepis maszyny lub stopu w JEI |
| HOP Graphite | Właściwy przepis maszyny lub stopu w JEI |
| Iesnium | Smelter, 1 → 1 |
| Invar | Smelter, 1 → 1 |
| Iridium | Smelter, 1 → 1 |
| Iron | Smelter, 1 → 1 |
| Kanthal | Właściwy przepis maszyny lub stopu w JEI |
| LE MOX | Właściwy przepis maszyny lub stopu w JEI |
| LE Uranium | Właściwy przepis maszyny lub stopu w JEI |
| Lead | Smelter, 1 → 1 |
| Lumium | Smelter, 1 → 1 |
| Netherite | Smelter, 1 → 1 |
| Nickel | Smelter, 1 → 1 |
| Osmium | Smelter, 1 → 1 |
| Platinum | Smelter, 1 → 1 |
| Plutonium | Właściwy przepis maszyny lub stopu w JEI |
| Refined Obsidian | Właściwy przepis maszyny lub stopu w JEI |
| Signalum | Smelter, 1 → 1 |
| Silicon | Smelter, 1 → 1 |
| Silver | Smelter, 1 → 1 |
| Steel | Smelter, 1 → 1 |
| Superconductor | Właściwy przepis maszyny lub stopu w JEI |
| Tin | Smelter, 1 → 1 |
| Titanium | Właściwy przepis maszyny lub stopu w JEI |
| Tungsten | Właściwy przepis maszyny lub stopu w JEI |
| Tyrian Steel | Smelter, 1 → 1 |
| Unobtainium Allthemodium Alloy | Właściwy przepis maszyny lub stopu w JEI |
| Unobtainium | Smelter, 1 → 1 |
| Unobtainium Vibranium Alloy | Właściwy przepis maszyny lub stopu w JEI |
| Uranium-235 | Właściwy przepis maszyny lub stopu w JEI |
| Uranium-238 | Właściwy przepis maszyny lub stopu w JEI |
| Uranium | Smelter, 1 → 1 |
| Vibranium Allthemodium Alloy | Właściwy przepis maszyny lub stopu w JEI |
| Vibranium | Smelter, 1 → 1 |
| Zinc | Smelter, 1 → 1 |
| Draconium — dodatkowy przepis paczki | Smelter, 1 → 1 |
| Awakened Draconium — dodatkowy przepis paczki | Smelter, 1 → 1 |

Przy Refined Obsidian powrót do sztabki prowadzi przez Osmium Compressor
z Mekanism. Przy materiałach MI użyj odpowiedniej receptury MI. W tabeli
oznaczono Smelterem te materiały, dla których istnieje zgodny przepis
Furnace lub Blast Furnace Minecrafta przywracający tę samą grupę sztabek.

## Jak ustawić przepływ przedmiotów

1. Rozdziel wejście na **rudy i Raw dla Crushera**, **pyły metali dla Smeltera**
   oraz **pyły klejnotów dla Crystallizera**.
2. W linii diamentów podawaj całą rudę Crusherowi, a wyprodukowany pył
   Crystallizerowi. To zachowuje uzysk 6 / 9 na rudę.
3. W linii metali podawaj Raw lub Block of Raw. Pyły kieruj do Smeltera.
4. Black Quartz Ore skieruj do Crushera, a uzyskany Black Quartz Dust do Crystallizera.
5. Gotowe sztabki, kamienie szlachetne i gotowe proszki kieruj do magazynu.
6. Wspólny bufor wejściowy wymaga filtrów według materiałów i etapów
   wskazanych w tabelach, żeby każdy duch dostawał właściwe wejście.

<a id="pięć-tagów-filtrów-pipez"></a>

## Sześć tagów filtrów Pipez

Kopia skryptu do wglądu: [occultism-routing-tags.js](occultism-routing-tags.js).

**Wdrożenie 2027-01-02:** poprawione sześć tagów wgrano na **Roshar i QuestionMark**.
Na **QuestionMarku wykonano `/reload`** i odczytano wszystkie sześć tagów:
ich pełna zawartość odpowiada profilowi Fortune VIII / T3, bez błędów KubeJS.
**Roshar pozostaje zatrzymany i wczyta poprawkę przy następnym starcie.**
Skrypt jest objęty indeksem Packwiz; Prism pobierze go przy następnym uruchomieniu instancji.

**Nowsze poprawki oczekują na aktywację:** do `direct_storage` dopisano gotowy
kryształ **Black Quartz (`actuallyadditions:black_quartz`)** oraz
**Gravel (`minecraft:gravel`)**, **Clay (`minecraft:clay`)** oraz
**Gilded Blackstone (`minecraft:gilded_blackstone`)**,
**Glowstone (`minecraft:glowstone`)** i **Magma Block (`minecraft:magma_block`)**. Plik wgrano na
oba serwery i dodano do paczki dla Prisma. Zgodnie z poleceniem gracza
**nie wykonano teraz `/reload` QuestionMarka**. Po późniejszym przeładowaniu
tag będzie zawierał 587 typów przedmiotów; ostatni odczyt na działającym
serwerze obejmował 581. [Status aktywacji](occultism-routing-pending-activation.json).

Profil: diamentowy kilof **Fortune VIII, bez Silk Touch**, duchy **T3**.
Fortune VIII na lampie minera zwiększa dopływ surowców; obróbkę pojedynczej
rudy liczymy osobno, według kilofa w automacie Fortune.

[Gotowy skrypt KubeJS](../../neoforge/atm10a/kubejs/server_scripts/modpack/occultism_routing_tags.js) ·
[Pełny audyt 294 identyfikatorów rud](occultism-routing-audit.md) ·
[Tabela CSV](occultism-routing-audit.csv) · [Wynik testów](occultism-routing-validation.json)

### Sześć nazw do Pipez

W polu **Item/Tag** używaj pełnej nazwy wraz z `#`.

| Tag | Zadanie |
| --- | --- |
| `#kubejs:occultism/fortune_inputs` | Rudy do automatu z Fortune VIII. |
| `#kubejs:occultism/fortune_bypass` | Materiały omijające Fortune, do beczki przed Crusherami. Ostateczne rozdzielenie odbywa się w tej beczce. |
| `#kubejs:occultism/smelter_inputs` | Pyły, niektóre Raw i dwie całe rudy nadające się już do Smeltera. |
| `#kubejs:occultism/crystallizer_inputs` | Pyły i pokruszone klejnoty nadające się już do Crystallizera. |
| `#kubejs:occultism/storage_outputs` | Gotowe wyniki Crusherów oraz półprodukty do zachowania na inną obróbkę. |
| **`#kubejs:occultism/direct_storage`** | **Nowy, szósty filtr:** gotowe zasoby przed Crusherem, np. lapis, węgiel, Redstone, Inferium Essence, Prosperity Shard, obsydian, Otherstone, Otherrock, Gravel, Clay, Gilded Blackstone, Glowstone, Magma Block i gotowy kryształ Black Quartz. |

Tagi odpowiadają różnym etapom. `direct_storage` może pokrywać się z
`fortune_bypass` i `storage_outputs`: gotowy materiał przechodzi przez
pierwszy rozdzielacz, a następnie opuszcza linię przed Crusherem.
Wyjścia z jednej beczki pozostają jednoznaczne przy ustawieniach poniżej.

Otherstone i Otherrock przechodzą gałęzią `fortune_bypass` do beczki przed
Crusherami, a stamtąd `direct_storage` kieruje je do magazynu. Ten sam tag
pozostaje na Blacklist rury do Crusherów, żeby zachować całe bloki.

Gotowy kryształ Black Quartz również trafia tą drogą do magazynu po aktywacji
oczekującej poprawki. **Black Quartz Ore pozostaje w linii Crusher → pył →
Crystallizer**; zmiana nie obejmuje rudy ani pyłu.

Gravel, Clay, Gilded Blackstone, Glowstone i Magma Block z pierwszej beczki Mineshaftu nadal trafiają
do magazynu gałęzią pozostałych przedmiotów. Jawne wpisy w `direct_storage`
kierują je także do magazynu, gdy znajdą się w beczce przed Crusherami,
i blokują ich wejście do Crusherów po aktywacji oczekującej poprawki.
Clay oznacza tutaj cały blok gliny, a nie Clay Ball. Glowstone to cały blok,
a nie Glowstone Dust; Magma Block nie oznacza Magma Cream.
Po aktywacji poprawki wszystkie dziewięć gotowych bloków z puli minera T3
będzie miało jawny wpis w `direct_storage`.

### Podłączenie do Twoich beczek

Lampa minera pozostaje wykluczona osobnym filtrem na wyjściu pierwszej beczki.

#### Pierwsza beczka sortująca po Mineshafcie

| Wyjście | Tryb | Wpisy Item/Tag |
| --- | --- | --- |
| Automat Fortune | Whitelist | `fortune_inputs` |
| Beczka łącząca przed Crusherami | Whitelist | `fortune_bypass` |
| **Obejście do beczki sortującej za Crusherami** | Whitelist | `smelter_inputs` **oraz** `crystallizer_inputs` |
| Pozostałe przedmioty do magazynu | Blacklist | `fortune_inputs`, `fortune_bypass`, `smelter_inputs`, `crystallizer_inputs` |

W tabelach skrócono nazwy — każdy wpis ma prefiks `#kubejs:occultism/`.
Obejście obsłuży też całe rudy Dreadrock Rogdorium i Dreadrock Utherium:
diamentowy kilof jest dla nich za słaby, a mają obsługiwany przepis przetopu.

#### Beczka łącząca przed Crusherami

Do tej beczki trafiają wyniki automatu Fortune oraz gałąź `fortune_bypass`.

| Wyjście | Tryb | Wpisy Item/Tag |
| --- | --- | --- |
| Magazyn | Whitelist | `direct_storage` |
| **Obejście do beczki sortującej za Crusherami** | Whitelist | `smelter_inputs` **oraz** `crystallizer_inputs` |
| Crushery | Blacklist | **`direct_storage`, `smelter_inputs`, `crystallizer_inputs`** |

Sama czarna lista `direct_storage` na rurze do Crusherów nie wystarczy.
Z Fortune może wypaść Draconium Dust do Smeltera albo Dark Gem Crushed do
Crystallizera. Takie produkty kierujemy obejściem do istniejącego rozdzielacza.

#### Oddzielna beczka sortująca za Crusherami

Odbiera produkty Crusherów i oba opisane obejścia.

| Wyjście | Tryb | Wpis Item/Tag |
| --- | --- | --- |
| Smelter | Whitelist | `smelter_inputs` |
| Crystallizer | Whitelist | `crystallizer_inputs` |
| Magazyn | Whitelist | `storage_outputs` |

Gotowe wyniki Smeltera i Crystallizera odbieraj z ich osobnych beczek pod słojami,
podpiętych do Storage Lectern. Nie zawracaj ich do beczek wejściowych.

W jednym Pipe Upgrade obowiązuje jeden tryb Whitelist/Blacklist dla wszystkich
wpisów. Kilka tagów w Whitelist przepuszcza przedmiot pasujący do dowolnego z nich;
Blacklist wyklucza wszystkie wymienione grupy. Użyj Advanced Pipe Upgrade lub
wyższego oraz osobnych sieci rur albo jawnie przypisanych celów filtrów.

Przy Dark Ore dodaj w Routerze **Vacuum Module przed Breaker Module**, z Whitelist
na **Dark Gem Crushed**. Zbiera dodatkowy pył, którego nie pomieści pojedynczy
bufor Breakera razem z klejnotami.

### Co poprawiono

| Przykład | Droga przy Fortune VIII i T3 | Średni lub stały wynik z jednej rudy |
| --- | --- | ---: |
| Inferium Ore | Fortune → esencja do magazynu | średnio 13,8 esencji |
| Prosperity Ore | Fortune → odłamki do magazynu | średnio 11,5 odłamka |
| Lapis Ore z Minecraft | Fortune → lapis prosto do magazynu | średnio 29,9 lapisu |
| Coal Ore z Minecraft | Fortune → węgiel do magazynu | średnio 4,6 węgla |
| Black Quartz Ore | Crusher → Black Quartz Dust → Crystallizer | 6 Black Quartz |
| Dark Ore | Fortune → klejnoty do magazynu, Dark Gem Crushed obejściem do Crystallizera | średnio 13,5 Dark Gem łącznie |
| Draconium Ore | Fortune → Draconium Dust obejściem do Smeltera | średnio 7 sztabek |
| Obsidian / Crying Obsidian | magazyn, bez kruszenia | zachowanie bloku |

Tag `c:dusts/black_quartz` na działającym QuestionMarku zawiera
`neovitae:black_quartz_dust`. Poprzedni odczyt samych plików JAR tego nie wykrywał.
Dlatego **Black Quartz Ore trafia teraz do Crushera**, zamiast bezpośrednio do
Crystallizera: pełna linia daje 6 w T3 albo 9 w T4, zamiast 4 / 6.

Spis obejmuje 282 identyfikatory z działającego `c:ores` oraz 12 dodatkowych,
zarejestrowanych nazw kończących się na `_ore`. T3 wybiera 227 rud do Fortune,
59 do Crusherów i 2 bezpośrednio do Smeltera. Sześć wyjątków trafia jako bloki
do magazynu: Gravitite Ore, dwa Moon Stone Ore, dwa kompatybilne Silver Ore
Mekanism i Firestone Ore. Szczegóły są w [pełnym audycie](occultism-routing-audit.md).

### Przejście na T4

Po ulepszeniu całej linii Crusherów i Crystallizera zmień w skrypcie
`const processingTier = 3` na `const processingTier = 4`.
Przeliczono oba profile; 25 odmian rud zmienia wtedy drogę. **Lapis pozostaje
na Fortune VIII**, bo średnie 29,9 nadal przewyższa 27 z Crushera T4.
Zmiana poziomu Fortune lub rodzaju kilofa wymaga ponownego audytu.

### Testy i potwierdzenie wdrożenia

Skrypt uruchomiono w zainstalowanym silniku Rhino dla T3 i T4, również dwukrotnie
bez pozostawiania starych wpisów. Sprawdzono rozdzielenie na etapach wszystkich
294 rud, wyników Fortune oraz aktywnych przepisów Crushera. Każdy materiał
z grup Smeltera i Crystallizera ma odpowiadający mu przepis w użytych danych.

Źródłem są aktualne rejestry przedmiotów i tagów QuestionMarka, przepisy
zainstalowanej paczki, tabele łupów i konfiguracja Almost Unified.
To weryfikacja danych, skryptu i podłączenia; nie test w GUI działającej farmy.
Nie zmieniano inwentarzy, receptur, tabel łupów ani konfiguracji serwerów.

Wdrożenie potwierdzono sumą SHA-256 identycznego skryptu na obu serwerach.
Poprzednie pliki i manifest zapisano w historii `.atm10a-pair`.
Po `/reload` QuestionMark zakończył wczytywanie komunikatem
`Reloaded with no KubeJS errors!`. [Pełny wynik ostatniej kontroli na serwerze](occultism-routing-live-validation.json)
dotyczy wersji z Otherstone/Otherrock, przed oczekującym dopisaniem Black Quartz, Gravel, Clay, Gilded Blackstone, Glowstone i Magma Block.

| Tag | Typy przedmiotów po ostatnim przeładowaniu QuestionMarka |
| --- | ---: |
| `fortune_inputs` | 227 |
| `fortune_bypass` | 381 |
| `smelter_inputs` | 131 |
| `crystallizer_inputs` | 52 |
| `storage_outputs` | 89 |
| `direct_storage` | 581 |

Liczebności obejmują warianty materiałów, w tym dynamiczne pyły NeoVitae.
Nie sumuj ich jako sześciu rozłącznych zbiorów — tagi służą różnym etapom.
Sprawdzono rozłączność wyjść przy każdym rozdzielaczu. Nowe tagi synchronizuje
serwer, więc na QuestionMarku można ich używać bez restartu klienta.
Prism pobiera również plik skryptu przez Packwiz, aby utrzymać spójność paczki.

**Pamiętaj o dodaniu obejścia do beczki sortującej ZA Crusherami, z Whitelist
`smelter_inputs` + `crystallizer_inputs`, oraz tych samych dwóch tagów do
Blacklist rury wchodzącej do Crusherów.**

## Źródła i granice porównania

- Uzupełnienie sześciu filtrów korzysta z rejestru **50 456 przedmiotów**
  i aktualnych tagów QuestionMarka. Porównano 282 identyfikatory `c:ores`
  oraz 12 pozostałych zarejestrowanych nazw kończących się na `_ore`.
  Wszystkie wpisy i wyjątki zawiera [pełny audyt](occultism-routing-audit.md).
- Zweryfikowano dane 204 aktywnych definicji Crushera z zasobów paczki,
  dwóch dodatkowych receptur KubeJS dla sztabek Draconium oraz 46 definicji
  Crystallizera. Dobór składników przetopu uwzględnia konfigurację Almost Unified.
  Nie eksportowano działającego Recipe Managera. Lokalne testy skryptu
  uzupełniono odczytem wszystkich sześciu tagów po `/reload` QuestionMarka;
  nadal nie zastępuje to próby gotowej farmy w GUI gry.

- Wersję i przepisy odczytano z zainstalowanego
  `occultism-1.21.1-neoforge-1.224.4.jar`, katalogów
  `data/occultism/recipe/crushing/` i `data/occultism/recipe/crystallize/`.
  [Kod źródłowy Occultism](https://github.com/klikli-dev/occultism)
- Dostępność materiałów sprawdzono w tagach i recepturach modów obecnej
  paczki, wraz z plikami KubeJS. Uwzględniono również dodatkowe przepisy
  mielenia sztabek Draconium i Awakened Draconium.
- Fortune porównano z rzeczywistymi tabelami łupów odpowiednich bloków,
  z uwzględnieniem osobnych wariantów AllTheOres, Mekanism, Railcraft
  i EvilCraft.
- Mnożniki T3 i T4 odczytano bezpośrednio z konfiguracji Rosharu
  i QuestionMarka. Konwersje z flagą pomijania mnożnika zachowują stały
  uzysk wskazany w przepisie.
- Przepisy opcjonalne wymagające brakujących materiałów, np. Amber,
  Apatite, Topaz, Cobalt, Mithril i Quicksilver, wymagają ponownego
  sprawdzenia po zmianie składu paczki. Główne tabele opisują dostępne
  w obecnym zestawie grupy rud i ich końcowe materiały.
- Przy kolejnej aktualizacji Occultism, paczki lub ustawień mnożników
  przelicz zestawienie ponownie. Podane czasy i uzyski dotyczą
  opisanej wersji.
