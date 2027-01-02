# Audyt wszystkich rud — Fortune VIII i duchy T3/T4

**Poprawkę sześciu filtrów wdrożono 2027-01-02 na oba serwery. QuestionMark wczytał ją po `/reload`; Roshar wczyta ją przy następnym starcie.**

Spis obejmuje **294 zarejestrowane identyfikatory**: 282 z działającego tagu `c:ores` oraz 12 nazw
kończących się na `_ore`, których nie obejmuje ten tag. Lista pochodzi z QuestionMarka,
nie tylko z plików JAR. Dwa wpisy kompatybilności Mekanism bez osobnych tabel dropu są wymienione jawnie.

Porównanie dotyczy **diamentowego kilofa z Fortune VIII, bez Silk Touch**. Fortune na lampie minera
zwiększa podaż rud i nie jest ponownie doliczane do uzysku z pojedynczego bloku.

| Droga T3 | Liczba identyfikatorów |
| --- | ---: |
| Crusher | 59 |
| Fortune VIII | 227 |
| Magazyn — zachowaj rudę | 6 |
| Smelter bez kruszenia | 2 |

## Jawne wyjątki zachowywane w magazynie

Nie są pominięte. Nie wysyłamy ich do automatu, który nie ma właściwego narzędzia lub warunków.

| Identyfikator | Powód |
| --- | --- |
| `aether:gravitite_ore` | Ruda wypada jako blok; potrzebuje własnego procesu Aether, nie samego rozbicia kilofem. |
| `excessive_utilities:deepslate_moon_stone_ore` | Ten sam warunek nocny; pozostaje do osobnego, sterowanego zegarem układu. |
| `excessive_utilities:moon_stone_ore` | Moon Stone wypada tylko nocą; kopanie w dzień zużywa rudę bez tego produktu. |
| `mekanism:deepslate_silver_ore` | Zarejestrowany identyfikator kompatybilności bez własnej tabeli dropu; zachowujemy blok. |
| `mekanism:silver_ore` | Zarejestrowany identyfikator kompatybilności bez własnej tabeli dropu; zachowujemy blok. |
| `railcraft:firestone_ore` | Zachowujemy blok do osobnej obróbki Railcraft. |

## Pełna lista

Wyniki są średnimi z dropu Fortune lub wynikiem deterministycznego przepisu. XP pominięto.
Aetherowe dodatkowe dropy Skyroot nie są doliczane do diamentowego kilofa.
Składniki przetopu uwzględniają skonfigurowane grupy materiałów Almost Unified.

| Ruda | Droga T3 | Oczekiwany produkt T3 z jednej rudy | Droga T4 | Oczekiwany produkt T4 z jednej rudy |
| --- | --- | --- | --- | --- |
| `actuallyadditions:black_quartz_ore` | Crusher | `black_quartz` × 6 | Crusher | `black_quartz` × 9 |
| `aether:ambrosium_ore` | Fortune VIII | `aether:ambrosium_shard` × 4.6 | Fortune VIII | `aether:ambrosium_shard` × 4.6 |
| `aether:gravitite_ore` | Magazyn — zachowaj rudę | zachowaj blok | Magazyn — zachowaj rudę | zachowaj blok |
| `aether:zanite_ore` | Fortune VIII | `aether:zanite_gemstone` × 4.6 | Fortune VIII | `aether:zanite_gemstone` × 4.6 |
| `allthemodium:allthemodium_ore` | Crusher | `allthemodium` × 4 | Crusher | `allthemodium` × 6 |
| `allthemodium:allthemodium_slate_ore` | Crusher | `allthemodium` × 4 | Crusher | `allthemodium` × 6 |
| `allthemodium:other_vibranium_ore` | Crusher | `vibranium` × 4 | Crusher | `vibranium` × 6 |
| `allthemodium:unobtainium_ore` | Crusher | `unobtainium` × 4 | Crusher | `unobtainium` × 6 |
| `allthemodium:vibranium_ore` | Crusher | `vibranium` × 4 | Crusher | `vibranium` × 6 |
| `alltheores:aluminum_ore` | Fortune VIII | `aluminum` × 18.4 | Fortune VIII | `aluminum` × 27.6 |
| `alltheores:cinnabar_ore` | Crusher | `cinnabar` × 6 | Crusher | `cinnabar` × 9 |
| `alltheores:deepslate_aluminum_ore` | Fortune VIII | `aluminum` × 18.4 | Fortune VIII | `aluminum` × 27.6 |
| `alltheores:deepslate_cinnabar_ore` | Crusher | `cinnabar` × 6 | Crusher | `cinnabar` × 9 |
| `alltheores:deepslate_fluorite_ore` | Crusher | `fluorite` × 12 | Crusher | `fluorite` × 18 |
| `alltheores:deepslate_iridium_ore` | Fortune VIII | `iridium` × 18.4 | Fortune VIII | `iridium` × 27.6 |
| `alltheores:deepslate_lead_ore` | Fortune VIII | `lead` × 18.4 | Fortune VIII | `lead` × 27.6 |
| `alltheores:deepslate_nickel_ore` | Fortune VIII | `nickel` × 18.4 | Fortune VIII | `nickel` × 27.6 |
| `alltheores:deepslate_osmium_ore` | Fortune VIII | `osmium` × 18.4 | Fortune VIII | `osmium` × 27.6 |
| `alltheores:deepslate_peridot_ore` | Crusher | `peridot` × 6 | Crusher | `peridot` × 9 |
| `alltheores:deepslate_platinum_ore` | Fortune VIII | `platinum` × 18.4 | Fortune VIII | `platinum` × 27.6 |
| `alltheores:deepslate_ruby_ore` | Crusher | `ruby` × 6 | Crusher | `ruby` × 9 |
| `alltheores:deepslate_salt_ore` | Fortune VIII | `salt` × 4.6 | Crusher | `salt` × 6 |
| `alltheores:deepslate_sapphire_ore` | Crusher | `sapphire` × 6 | Crusher | `sapphire` × 9 |
| `alltheores:deepslate_silver_ore` | Fortune VIII | `silver` × 18.4 | Fortune VIII | `silver` × 27.6 |
| `alltheores:deepslate_sulfur_ore` | Crusher | `sulfur` × 6 | Crusher | `sulfur` × 9 |
| `alltheores:deepslate_tin_ore` | Fortune VIII | `tin` × 18.4 | Fortune VIII | `tin` × 27.6 |
| `alltheores:deepslate_uranium_ore` | Fortune VIII | `uranium` × 18.4 | Fortune VIII | `uranium` × 27.6 |
| `alltheores:deepslate_zinc_ore` | Fortune VIII | `zinc` × 18.4 | Fortune VIII | `zinc` × 27.6 |
| `alltheores:end_aluminum_ore` | Fortune VIII | `aluminum` × 18.4 | Fortune VIII | `aluminum` × 27.6 |
| `alltheores:end_cinnabar_ore` | Crusher | `cinnabar` × 6 | Crusher | `cinnabar` × 9 |
| `alltheores:end_fluorite_ore` | Crusher | `fluorite` × 12 | Crusher | `fluorite` × 18 |
| `alltheores:end_iridium_ore` | Fortune VIII | `iridium` × 18.4 | Fortune VIII | `iridium` × 27.6 |
| `alltheores:end_lead_ore` | Fortune VIII | `lead` × 18.4 | Fortune VIII | `lead` × 27.6 |
| `alltheores:end_nickel_ore` | Fortune VIII | `nickel` × 18.4 | Fortune VIII | `nickel` × 27.6 |
| `alltheores:end_osmium_ore` | Fortune VIII | `osmium` × 18.4 | Fortune VIII | `osmium` × 27.6 |
| `alltheores:end_peridot_ore` | Crusher | `peridot` × 6 | Crusher | `peridot` × 9 |
| `alltheores:end_platinum_ore` | Fortune VIII | `platinum` × 18.4 | Fortune VIII | `platinum` × 27.6 |
| `alltheores:end_ruby_ore` | Crusher | `ruby` × 6 | Crusher | `ruby` × 9 |
| `alltheores:end_salt_ore` | Fortune VIII | `salt` × 4.6 | Crusher | `salt` × 6 |
| `alltheores:end_sapphire_ore` | Crusher | `sapphire` × 6 | Crusher | `sapphire` × 9 |
| `alltheores:end_silver_ore` | Fortune VIII | `silver` × 18.4 | Fortune VIII | `silver` × 27.6 |
| `alltheores:end_sulfur_ore` | Crusher | `sulfur` × 6 | Crusher | `sulfur` × 9 |
| `alltheores:end_tin_ore` | Fortune VIII | `tin` × 18.4 | Fortune VIII | `tin` × 27.6 |
| `alltheores:end_uranium_ore` | Fortune VIII | `uranium` × 18.4 | Fortune VIII | `uranium` × 27.6 |
| `alltheores:end_zinc_ore` | Fortune VIII | `zinc` × 18.4 | Fortune VIII | `zinc` × 27.6 |
| `alltheores:fluorite_ore` | Crusher | `fluorite` × 12 | Crusher | `fluorite` × 18 |
| `alltheores:iridium_ore` | Fortune VIII | `iridium` × 18.4 | Fortune VIII | `iridium` × 27.6 |
| `alltheores:lead_ore` | Fortune VIII | `lead` × 18.4 | Fortune VIII | `lead` × 27.6 |
| `alltheores:nether_aluminum_ore` | Fortune VIII | `aluminum` × 18.4 | Fortune VIII | `aluminum` × 27.6 |
| `alltheores:nether_cinnabar_ore` | Crusher | `cinnabar` × 6 | Crusher | `cinnabar` × 9 |
| `alltheores:nether_fluorite_ore` | Crusher | `fluorite` × 12 | Crusher | `fluorite` × 18 |
| `alltheores:nether_iridium_ore` | Fortune VIII | `iridium` × 18.4 | Fortune VIII | `iridium` × 27.6 |
| `alltheores:nether_lead_ore` | Fortune VIII | `lead` × 18.4 | Fortune VIII | `lead` × 27.6 |
| `alltheores:nether_nickel_ore` | Fortune VIII | `nickel` × 18.4 | Fortune VIII | `nickel` × 27.6 |
| `alltheores:nether_osmium_ore` | Fortune VIII | `osmium` × 18.4 | Fortune VIII | `osmium` × 27.6 |
| `alltheores:nether_peridot_ore` | Crusher | `peridot` × 6 | Crusher | `peridot` × 9 |
| `alltheores:nether_platinum_ore` | Fortune VIII | `platinum` × 18.4 | Fortune VIII | `platinum` × 27.6 |
| `alltheores:nether_ruby_ore` | Crusher | `ruby` × 6 | Crusher | `ruby` × 9 |
| `alltheores:nether_salt_ore` | Fortune VIII | `salt` × 4.6 | Crusher | `salt` × 6 |
| `alltheores:nether_sapphire_ore` | Crusher | `sapphire` × 6 | Crusher | `sapphire` × 9 |
| `alltheores:nether_silver_ore` | Fortune VIII | `silver` × 18.4 | Fortune VIII | `silver` × 27.6 |
| `alltheores:nether_sulfur_ore` | Crusher | `sulfur` × 6 | Crusher | `sulfur` × 9 |
| `alltheores:nether_tin_ore` | Fortune VIII | `tin` × 18.4 | Fortune VIII | `tin` × 27.6 |
| `alltheores:nether_uranium_ore` | Fortune VIII | `uranium` × 18.4 | Fortune VIII | `uranium` × 27.6 |
| `alltheores:nether_zinc_ore` | Fortune VIII | `zinc` × 18.4 | Fortune VIII | `zinc` × 27.6 |
| `alltheores:nickel_ore` | Fortune VIII | `nickel` × 18.4 | Fortune VIII | `nickel` × 27.6 |
| `alltheores:osmium_ore` | Fortune VIII | `osmium` × 18.4 | Fortune VIII | `osmium` × 27.6 |
| `alltheores:other_aluminum_ore` | Fortune VIII | `aluminum` × 18.4 | Fortune VIII | `aluminum` × 27.6 |
| `alltheores:other_cinnabar_ore` | Crusher | `cinnabar` × 6 | Crusher | `cinnabar` × 9 |
| `alltheores:other_fluorite_ore` | Crusher | `fluorite` × 12 | Crusher | `fluorite` × 18 |
| `alltheores:other_iridium_ore` | Fortune VIII | `iridium` × 18.4 | Fortune VIII | `iridium` × 27.6 |
| `alltheores:other_lead_ore` | Fortune VIII | `lead` × 18.4 | Fortune VIII | `lead` × 27.6 |
| `alltheores:other_nickel_ore` | Fortune VIII | `nickel` × 18.4 | Fortune VIII | `nickel` × 27.6 |
| `alltheores:other_osmium_ore` | Fortune VIII | `osmium` × 18.4 | Fortune VIII | `osmium` × 27.6 |
| `alltheores:other_peridot_ore` | Crusher | `peridot` × 6 | Crusher | `peridot` × 9 |
| `alltheores:other_platinum_ore` | Fortune VIII | `platinum` × 18.4 | Fortune VIII | `platinum` × 27.6 |
| `alltheores:other_ruby_ore` | Crusher | `ruby` × 6 | Crusher | `ruby` × 9 |
| `alltheores:other_salt_ore` | Fortune VIII | `salt` × 4.6 | Crusher | `salt` × 6 |
| `alltheores:other_sapphire_ore` | Crusher | `sapphire` × 6 | Crusher | `sapphire` × 9 |
| `alltheores:other_silver_ore` | Fortune VIII | `silver` × 18.4 | Fortune VIII | `silver` × 27.6 |
| `alltheores:other_sulfur_ore` | Crusher | `sulfur` × 6 | Crusher | `sulfur` × 9 |
| `alltheores:other_tin_ore` | Fortune VIII | `tin` × 18.4 | Fortune VIII | `tin` × 27.6 |
| `alltheores:other_uranium_ore` | Fortune VIII | `uranium` × 18.4 | Fortune VIII | `uranium` × 27.6 |
| `alltheores:other_zinc_ore` | Fortune VIII | `zinc` × 18.4 | Fortune VIII | `zinc` × 27.6 |
| `alltheores:peridot_ore` | Crusher | `peridot` × 6 | Crusher | `peridot` × 9 |
| `alltheores:platinum_ore` | Fortune VIII | `platinum` × 18.4 | Fortune VIII | `platinum` × 27.6 |
| `alltheores:ruby_ore` | Crusher | `ruby` × 6 | Crusher | `ruby` × 9 |
| `alltheores:salt_ore` | Fortune VIII | `salt` × 4.6 | Crusher | `salt` × 6 |
| `alltheores:sapphire_ore` | Crusher | `sapphire` × 6 | Crusher | `sapphire` × 9 |
| `alltheores:silver_ore` | Fortune VIII | `silver` × 18.4 | Fortune VIII | `silver` × 27.6 |
| `alltheores:sulfur_ore` | Crusher | `sulfur` × 6 | Crusher | `sulfur` × 9 |
| `alltheores:tin_ore` | Fortune VIII | `tin` × 18.4 | Fortune VIII | `tin` × 27.6 |
| `alltheores:uranium_ore` | Fortune VIII | `uranium` × 18.4 | Fortune VIII | `uranium` × 27.6 |
| `alltheores:zinc_ore` | Fortune VIII | `zinc` × 18.4 | Fortune VIII | `zinc` × 27.6 |
| `bigreactors:anglesite_ore` | Fortune VIII | `bigreactors:anglesite_crystal` × 4.6 | Fortune VIII | `bigreactors:anglesite_crystal` × 4.6 |
| `bigreactors:benitoite_ore` | Fortune VIII | `bigreactors:benitoite_crystal` × 4.6 | Fortune VIII | `bigreactors:benitoite_crystal` × 4.6 |
| `bigreactors:deepslate_yellorite_ore` | Fortune VIII | `uranium` × 18.4 | Fortune VIII | `uranium` × 27.6 |
| `bigreactors:yellorite_ore` | Fortune VIII | `uranium` × 18.4 | Fortune VIII | `uranium` × 27.6 |
| `create:deepslate_zinc_ore` | Fortune VIII | `zinc` × 18.4 | Fortune VIII | `zinc` × 27.6 |
| `create:zinc_ore` | Fortune VIII | `zinc` × 18.4 | Fortune VIII | `zinc` × 27.6 |
| `createpropulsion:deepslate_platinum_ore` | Fortune VIII | `platinum` × 18.4 | Fortune VIII | `platinum` × 27.6 |
| `createpropulsion:platinum_ore` | Fortune VIII | `platinum` × 18.4 | Fortune VIII | `platinum` × 27.6 |
| `deeperdarker:gloomslate_coal_ore` | Fortune VIII | `minecraft:coal` × 4.6 | Crusher | `minecraft:coal` × 6 |
| `deeperdarker:gloomslate_copper_ore` | Fortune VIII | `copper` × 64.4 | Fortune VIII | `copper` × 96.6 |
| `deeperdarker:gloomslate_diamond_ore` | Crusher | `diamond` × 6 | Crusher | `diamond` × 9 |
| `deeperdarker:gloomslate_emerald_ore` | Crusher | `emerald` × 6 | Crusher | `emerald` × 9 |
| `deeperdarker:gloomslate_gold_ore` | Fortune VIII | `gold` × 18.4 | Fortune VIII | `gold` × 27.6 |
| `deeperdarker:gloomslate_iron_ore` | Fortune VIII | `iron` × 18.4 | Fortune VIII | `iron` × 27.6 |
| `deeperdarker:gloomslate_lapis_ore` | Fortune VIII | `lapis` × 29.9 | Fortune VIII | `lapis` × 29.9 |
| `deeperdarker:gloomslate_redstone_ore` | Fortune VIII | `redstone` × 8.5 | Crusher | `redstone` × 12 |
| `deeperdarker:sculk_stone_coal_ore` | Fortune VIII | `minecraft:coal` × 4.6 | Crusher | `minecraft:coal` × 6 |
| `deeperdarker:sculk_stone_copper_ore` | Fortune VIII | `copper` × 64.4 | Fortune VIII | `copper` × 96.6 |
| `deeperdarker:sculk_stone_diamond_ore` | Crusher | `diamond` × 6 | Crusher | `diamond` × 9 |
| `deeperdarker:sculk_stone_emerald_ore` | Crusher | `emerald` × 6 | Crusher | `emerald` × 9 |
| `deeperdarker:sculk_stone_gold_ore` | Fortune VIII | `gold` × 18.4 | Fortune VIII | `gold` × 27.6 |
| `deeperdarker:sculk_stone_iron_ore` | Fortune VIII | `iron` × 18.4 | Fortune VIII | `iron` × 27.6 |
| `deeperdarker:sculk_stone_lapis_ore` | Fortune VIII | `lapis` × 29.9 | Fortune VIII | `lapis` × 29.9 |
| `deeperdarker:sculk_stone_redstone_ore` | Fortune VIII | `redstone` × 8.5 | Crusher | `redstone` × 12 |
| `draconicevolution:deepslate_draconium_ore` | Fortune VIII | `draconium` × 7 | Fortune VIII | `draconium` × 7 |
| `draconicevolution:end_draconium_ore` | Fortune VIII | `draconium` × 7 | Fortune VIII | `draconium` × 7 |
| `draconicevolution:nether_draconium_ore` | Fortune VIII | `draconium` × 7 | Fortune VIII | `draconium` × 7 |
| `draconicevolution:overworld_draconium_ore` | Fortune VIII | `draconium` × 7 | Fortune VIII | `draconium` × 7 |
| `evilcraft:dark_ore` | Fortune VIII | `dark` × 13.5 | Fortune VIII | `dark` × 13.5 |
| `evilcraft:dark_ore_deepslate` | Fortune VIII | `dark` × 13.5 | Fortune VIII | `dark` × 13.5 |
| `excessive_utilities:deepslate_moon_stone_ore` | Magazyn — zachowaj rudę | zachowaj blok | Magazyn — zachowaj rudę | zachowaj blok |
| `excessive_utilities:moon_stone_ore` | Magazyn — zachowaj rudę | zachowaj blok | Magazyn — zachowaj rudę | zachowaj blok |
| `forbidden_arcanus:arcane_crystal_ore` | Crusher | `arcane_crystal` × 6 | Crusher | `arcane_crystal` × 9 |
| `forbidden_arcanus:deepslate_arcane_crystal_ore` | Crusher | `arcane_crystal` × 6 | Crusher | `arcane_crystal` × 9 |
| `forbidden_arcanus:runic_darkstone` | Fortune VIII | `forbidden_arcanus:rune` × 4.6 | Fortune VIII | `forbidden_arcanus:rune` × 4.6 |
| `forbidden_arcanus:runic_deepslate` | Fortune VIII | `forbidden_arcanus:rune` × 4.6 | Fortune VIII | `forbidden_arcanus:rune` × 4.6 |
| `forbidden_arcanus:runic_stone` | Fortune VIII | `forbidden_arcanus:rune` × 4.6 | Fortune VIII | `forbidden_arcanus:rune` × 4.6 |
| `forbidden_arcanus:stella_arcanum` | Fortune VIII | `forbidden_arcanus:stellarite_piece` × 1 | Fortune VIII | `forbidden_arcanus:stellarite_piece` × 1 |
| `iceandfire:deepslate_silver_ore` | Fortune VIII | `silver` × 18.4 | Fortune VIII | `silver` × 27.6 |
| `iceandfire:sapphire_ore` | Crusher | `sapphire` × 6 | Crusher | `sapphire` × 9 |
| `iceandfire:silver_ore` | Fortune VIII | `silver` × 18.4 | Fortune VIII | `silver` × 27.6 |
| `immersiveengineering:deepslate_ore_aluminum` | Fortune VIII | `aluminum` × 18.4 | Fortune VIII | `aluminum` × 27.6 |
| `immersiveengineering:deepslate_ore_lead` | Fortune VIII | `lead` × 18.4 | Fortune VIII | `lead` × 27.6 |
| `immersiveengineering:deepslate_ore_nickel` | Fortune VIII | `nickel` × 18.4 | Fortune VIII | `nickel` × 27.6 |
| `immersiveengineering:deepslate_ore_silver` | Fortune VIII | `silver` × 18.4 | Fortune VIII | `silver` × 27.6 |
| `immersiveengineering:deepslate_ore_uranium` | Fortune VIII | `uranium` × 18.4 | Fortune VIII | `uranium` × 27.6 |
| `immersiveengineering:ore_aluminum` | Fortune VIII | `aluminum` × 18.4 | Fortune VIII | `aluminum` × 27.6 |
| `immersiveengineering:ore_lead` | Fortune VIII | `lead` × 18.4 | Fortune VIII | `lead` × 27.6 |
| `immersiveengineering:ore_nickel` | Fortune VIII | `nickel` × 18.4 | Fortune VIII | `nickel` × 27.6 |
| `immersiveengineering:ore_silver` | Fortune VIII | `silver` × 18.4 | Fortune VIII | `silver` × 27.6 |
| `immersiveengineering:ore_uranium` | Fortune VIII | `uranium` × 18.4 | Fortune VIII | `uranium` × 27.6 |
| `justdirethings:raw_blazegold_ore` | Fortune VIII | `blazegold` × 3.5 | Fortune VIII | `blazegold` × 3.5 |
| `justdirethings:raw_celestigem_ore` | Fortune VIII | `justdirethings:celestigem` × 3.5 | Fortune VIII | `justdirethings:celestigem` × 3.5 |
| `justdirethings:raw_coal_t1_ore` | Fortune VIII | `justdirethings:coal_t1` × 3.5 | Fortune VIII | `justdirethings:coal_t1` × 3.5 |
| `justdirethings:raw_coal_t2_ore` | Fortune VIII | `justdirethings:coal_t2` × 3.5 | Fortune VIII | `justdirethings:coal_t2` × 3.5 |
| `justdirethings:raw_coal_t3_ore` | Fortune VIII | `justdirethings:coal_t3` × 3.5 | Fortune VIII | `justdirethings:coal_t3` × 3.5 |
| `justdirethings:raw_coal_t4_ore` | Fortune VIII | `justdirethings:coal_t4` × 3.5 | Fortune VIII | `justdirethings:coal_t4` × 3.5 |
| `justdirethings:raw_eclipsealloy_ore` | Fortune VIII | `eclipsealloy` × 3.5 | Fortune VIII | `eclipsealloy` × 3.5 |
| `justdirethings:raw_ferricore_ore` | Fortune VIII | `ferricore` × 3.5 | Fortune VIII | `ferricore` × 3.5 |
| `mekanism:deepslate_fluorite_ore` | Fortune VIII | `fluorite` × 13.8 | Crusher | `fluorite` × 18 |
| `mekanism:deepslate_lead_ore` | Fortune VIII | `lead` × 18.4 | Fortune VIII | `lead` × 27.6 |
| `mekanism:deepslate_osmium_ore` | Fortune VIII | `osmium` × 18.4 | Fortune VIII | `osmium` × 27.6 |
| `mekanism:deepslate_silver_ore` | Magazyn — zachowaj rudę | zachowaj blok | Magazyn — zachowaj rudę | zachowaj blok |
| `mekanism:deepslate_tin_ore` | Fortune VIII | `tin` × 18.4 | Fortune VIII | `tin` × 27.6 |
| `mekanism:deepslate_uranium_ore` | Fortune VIII | `uranium` × 18.4 | Fortune VIII | `uranium` × 27.6 |
| `mekanism:fluorite_ore` | Fortune VIII | `fluorite` × 13.8 | Crusher | `fluorite` × 18 |
| `mekanism:lead_ore` | Fortune VIII | `lead` × 18.4 | Fortune VIII | `lead` × 27.6 |
| `mekanism:osmium_ore` | Fortune VIII | `osmium` × 18.4 | Fortune VIII | `osmium` × 27.6 |
| `mekanism:silver_ore` | Magazyn — zachowaj rudę | zachowaj blok | Magazyn — zachowaj rudę | zachowaj blok |
| `mekanism:tin_ore` | Fortune VIII | `tin` × 18.4 | Fortune VIII | `tin` × 27.6 |
| `mekanism:uranium_ore` | Fortune VIII | `uranium` × 18.4 | Fortune VIII | `uranium` × 27.6 |
| `mekmm:deepslate_silver_ore` | Fortune VIII | `silver` × 18.4 | Fortune VIII | `silver` × 27.6 |
| `mekmm:silver_ore` | Fortune VIII | `silver` × 18.4 | Fortune VIII | `silver` × 27.6 |
| `minecraft:ancient_debris` | Crusher | `minecraft:netherite_scrap` × 4 | Crusher | `minecraft:netherite_scrap` × 6 |
| `minecraft:coal_ore` | Fortune VIII | `minecraft:coal` × 4.6 | Crusher | `minecraft:coal` × 6 |
| `minecraft:copper_ore` | Fortune VIII | `copper` × 64.4 | Fortune VIII | `copper` × 96.6 |
| `minecraft:deepslate_coal_ore` | Fortune VIII | `minecraft:coal` × 4.6 | Crusher | `minecraft:coal` × 6 |
| `minecraft:deepslate_copper_ore` | Fortune VIII | `copper` × 64.4 | Fortune VIII | `copper` × 96.6 |
| `minecraft:deepslate_diamond_ore` | Crusher | `diamond` × 6 | Crusher | `diamond` × 9 |
| `minecraft:deepslate_emerald_ore` | Crusher | `emerald` × 6 | Crusher | `emerald` × 9 |
| `minecraft:deepslate_gold_ore` | Fortune VIII | `gold` × 18.4 | Fortune VIII | `gold` × 27.6 |
| `minecraft:deepslate_iron_ore` | Fortune VIII | `iron` × 18.4 | Fortune VIII | `iron` × 27.6 |
| `minecraft:deepslate_lapis_ore` | Fortune VIII | `lapis` × 29.9 | Fortune VIII | `lapis` × 29.9 |
| `minecraft:deepslate_redstone_ore` | Fortune VIII | `redstone` × 8.5 | Crusher | `redstone` × 12 |
| `minecraft:diamond_ore` | Crusher | `diamond` × 6 | Crusher | `diamond` × 9 |
| `minecraft:emerald_ore` | Crusher | `emerald` × 6 | Crusher | `emerald` × 9 |
| `minecraft:gold_ore` | Fortune VIII | `gold` × 18.4 | Fortune VIII | `gold` × 27.6 |
| `minecraft:iron_ore` | Fortune VIII | `iron` × 18.4 | Fortune VIII | `iron` × 27.6 |
| `minecraft:lapis_ore` | Fortune VIII | `lapis` × 29.9 | Fortune VIII | `lapis` × 29.9 |
| `minecraft:nether_gold_ore` | Crusher | `gold` × 4 | Crusher | `gold` × 6 |
| `minecraft:nether_quartz_ore` | Crusher | `quartz` × 6 | Crusher | `quartz` × 9 |
| `minecraft:redstone_ore` | Fortune VIII | `redstone` × 8.5 | Crusher | `redstone` × 12 |
| `modern_industrialization:antimony_ore` | Fortune VIII | `antimony` × 18.4 | Fortune VIII | `antimony` × 27.6 |
| `modern_industrialization:bauxite_ore` | Fortune VIII | `bauxite` × 4.6 | Crusher | `bauxite` × 6 |
| `modern_industrialization:deepslate_antimony_ore` | Fortune VIII | `antimony` × 18.4 | Fortune VIII | `antimony` × 27.6 |
| `modern_industrialization:deepslate_bauxite_ore` | Fortune VIII | `bauxite` × 4.6 | Crusher | `bauxite` × 6 |
| `modern_industrialization:deepslate_lead_ore` | Fortune VIII | `lead` × 18.4 | Fortune VIII | `lead` × 27.6 |
| `modern_industrialization:deepslate_lignite_coal_ore` | Fortune VIII | `lignite_coal` × 4.6 | Crusher | `lignite_coal` × 6 |
| `modern_industrialization:deepslate_monazite_ore` | Fortune VIII | `monazite` × 4.6 | Crusher | `monazite` × 6 |
| `modern_industrialization:deepslate_nickel_ore` | Fortune VIII | `nickel` × 18.4 | Fortune VIII | `nickel` × 27.6 |
| `modern_industrialization:deepslate_salt_ore` | Fortune VIII | `salt` × 4.6 | Crusher | `salt` × 6 |
| `modern_industrialization:deepslate_tin_ore` | Fortune VIII | `tin` × 18.4 | Fortune VIII | `tin` × 27.6 |
| `modern_industrialization:deepslate_tungsten_ore` | Fortune VIII | `tungsten` × 18.4 | Fortune VIII | `tungsten` × 27.6 |
| `modern_industrialization:deepslate_uranium_ore` | Fortune VIII | `uranium` × 18.4 | Fortune VIII | `uranium` × 27.6 |
| `modern_industrialization:iridium_ore` | Fortune VIII | `iridium` × 18.4 | Fortune VIII | `iridium` × 27.6 |
| `modern_industrialization:lead_ore` | Fortune VIII | `lead` × 18.4 | Fortune VIII | `lead` × 27.6 |
| `modern_industrialization:lignite_coal_ore` | Fortune VIII | `lignite_coal` × 4.6 | Crusher | `lignite_coal` × 6 |
| `modern_industrialization:monazite_ore` | Fortune VIII | `monazite` × 4.6 | Crusher | `monazite` × 6 |
| `modern_industrialization:nickel_ore` | Fortune VIII | `nickel` × 18.4 | Fortune VIII | `nickel` × 27.6 |
| `modern_industrialization:platinum_ore` | Fortune VIII | `platinum` × 18.4 | Fortune VIII | `platinum` × 27.6 |
| `modern_industrialization:quartz_ore` | Crusher | `quartz` × 6 | Crusher | `quartz` × 9 |
| `modern_industrialization:salt_ore` | Fortune VIII | `salt` × 4.6 | Crusher | `salt` × 6 |
| `modern_industrialization:tin_ore` | Fortune VIII | `tin` × 18.4 | Fortune VIII | `tin` × 27.6 |
| `modern_industrialization:titanium_ore` | Fortune VIII | `titanium` × 18.4 | Fortune VIII | `titanium` × 27.6 |
| `modern_industrialization:tungsten_ore` | Fortune VIII | `tungsten` × 18.4 | Fortune VIII | `tungsten` × 27.6 |
| `modern_industrialization:uranium_ore` | Fortune VIII | `uranium` × 18.4 | Fortune VIII | `uranium` × 27.6 |
| `mysticalagradditions:end_inferium_ore` | Fortune VIII | `mysticalagriculture:inferium_essence` × 18.4 | Fortune VIII | `mysticalagriculture:inferium_essence` × 18.4 |
| `mysticalagradditions:end_prosperity_ore` | Fortune VIII | `mysticalagriculture:prosperity_shard` × 16.1 | Fortune VIII | `mysticalagriculture:prosperity_shard` × 16.1 |
| `mysticalagradditions:nether_inferium_ore` | Fortune VIII | `mysticalagriculture:inferium_essence` × 18.4 | Fortune VIII | `mysticalagriculture:inferium_essence` × 18.4 |
| `mysticalagradditions:nether_prosperity_ore` | Fortune VIII | `mysticalagriculture:prosperity_shard` × 16.1 | Fortune VIII | `mysticalagriculture:prosperity_shard` × 16.1 |
| `mysticalagriculture:deepslate_inferium_ore` | Fortune VIII | `mysticalagriculture:inferium_essence` × 13.8 | Fortune VIII | `mysticalagriculture:inferium_essence` × 13.8 |
| `mysticalagriculture:deepslate_prosperity_ore` | Fortune VIII | `mysticalagriculture:prosperity_shard` × 11.5 | Fortune VIII | `mysticalagriculture:prosperity_shard` × 11.5 |
| `mysticalagriculture:inferium_ore` | Fortune VIII | `mysticalagriculture:inferium_essence` × 13.8 | Fortune VIII | `mysticalagriculture:inferium_essence` × 13.8 |
| `mysticalagriculture:prosperity_ore` | Fortune VIII | `mysticalagriculture:prosperity_shard` × 11.5 | Fortune VIII | `mysticalagriculture:prosperity_shard` × 11.5 |
| `mysticalagriculture:soulium_ore` | Fortune VIII | `mysticalagriculture:soulium_dust` × 9.2 | Fortune VIII | `mysticalagriculture:soulium_dust` × 9.2 |
| `neovitae:dungeon_ore` | Fortune VIII | `hellforged` × 4.6 | Fortune VIII | `hellforged` × 4.6 |
| `occultism:iesnium_ore` | Crusher | `iesnium` × 4 | Crusher | `iesnium` × 6 |
| `occultism:silver_ore` | Fortune VIII | `silver` × 18.4 | Fortune VIII | `silver` × 27.6 |
| `occultism:silver_ore_deepslate` | Fortune VIII | `silver` × 18.4 | Fortune VIII | `silver` × 27.6 |
| `oritech:deepslate_nickel_ore` | Fortune VIII | `nickel` × 18.4 | Fortune VIII | `nickel` × 27.6 |
| `oritech:deepslate_platinum_ore` | Fortune VIII | `platinum` × 18.4 | Fortune VIII | `platinum` × 27.6 |
| `oritech:deepslate_uranium_ore` | Fortune VIII | `uranium` × 18.4 | Fortune VIII | `uranium` × 27.6 |
| `oritech:endstone_platinum_ore` | Fortune VIII | `platinum` × 18.4 | Fortune VIII | `platinum` × 27.6 |
| `oritech:nickel_ore` | Fortune VIII | `nickel` × 18.4 | Fortune VIII | `nickel` × 27.6 |
| `powah:deepslate_uraninite_ore` | Fortune VIII | `uraninite` × 9.2 | Fortune VIII | `uraninite` × 9.2 |
| `powah:deepslate_uraninite_ore_dense` | Fortune VIII | `uraninite` × 18.4 | Fortune VIII | `uraninite` × 18.4 |
| `powah:deepslate_uraninite_ore_poor` | Fortune VIII | `uraninite` × 4.6 | Fortune VIII | `uraninite` × 4.6 |
| `powah:uraninite_ore` | Fortune VIII | `uraninite` × 9.2 | Fortune VIII | `uraninite` × 9.2 |
| `powah:uraninite_ore_dense` | Fortune VIII | `uraninite` × 18.4 | Fortune VIII | `uraninite` × 18.4 |
| `powah:uraninite_ore_poor` | Fortune VIII | `uraninite` × 4.6 | Fortune VIII | `uraninite` × 4.6 |
| `railcraft:deepslate_lead_ore` | Fortune VIII | `lead` × 18.4 | Fortune VIII | `lead` × 27.6 |
| `railcraft:deepslate_nickel_ore` | Fortune VIII | `nickel` × 18.4 | Fortune VIII | `nickel` × 27.6 |
| `railcraft:deepslate_silver_ore` | Fortune VIII | `silver` × 18.4 | Fortune VIII | `silver` × 27.6 |
| `railcraft:deepslate_sulfur_ore` | Fortune VIII | `sulfur` × 16.1 | Fortune VIII | `sulfur` × 16.1 |
| `railcraft:deepslate_tin_ore` | Fortune VIII | `tin` × 18.4 | Fortune VIII | `tin` × 27.6 |
| `railcraft:deepslate_zinc_ore` | Fortune VIII | `zinc` × 18.4 | Fortune VIII | `zinc` × 27.6 |
| `railcraft:firestone_ore` | Magazyn — zachowaj rudę | zachowaj blok | Magazyn — zachowaj rudę | zachowaj blok |
| `railcraft:lead_ore` | Fortune VIII | `lead` × 18.4 | Fortune VIII | `lead` × 27.6 |
| `railcraft:nickel_ore` | Fortune VIII | `nickel` × 18.4 | Fortune VIII | `nickel` × 27.6 |
| `railcraft:saltpeter_ore` | Fortune VIII | `saltpeter` × 18.4 | Fortune VIII | `saltpeter` × 18.4 |
| `railcraft:silver_ore` | Fortune VIII | `silver` × 18.4 | Fortune VIII | `silver` × 27.6 |
| `railcraft:sulfur_ore` | Fortune VIII | `sulfur` × 16.1 | Fortune VIII | `sulfur` × 16.1 |
| `railcraft:tin_ore` | Fortune VIII | `tin` × 18.4 | Fortune VIII | `tin` × 27.6 |
| `railcraft:zinc_ore` | Fortune VIII | `zinc` × 18.4 | Fortune VIII | `zinc` × 27.6 |
| `regions_unexplored:raw_redstone_block` | Crusher | `redstone` × 8 | Crusher | `redstone` × 12 |
| `rftoolsbase:dimensionalshard_end` | Fortune VIII | `rftoolsbase:dimensionalshard` × 8.5 | Fortune VIII | `rftoolsbase:dimensionalshard` × 8.5 |
| `rftoolsbase:dimensionalshard_nether` | Fortune VIII | `rftoolsbase:dimensionalshard` × 8.5 | Fortune VIII | `rftoolsbase:dimensionalshard` × 8.5 |
| `rftoolsbase:dimensionalshard_overworld` | Fortune VIII | `rftoolsbase:dimensionalshard` × 8.5 | Fortune VIII | `rftoolsbase:dimensionalshard` × 8.5 |
| `silentgear:azure_silver_ore` | Crusher | `azure_silver` × 4 | Crusher | `azure_silver` × 6 |
| `silentgear:blackstone_crimson_iron_ore` | Fortune VIII | `crimson_iron` × 18.4 | Fortune VIII | `crimson_iron` × 27.6 |
| `silentgear:bort_ore` | Fortune VIII | `bort` × 4.6 | Fortune VIII | `bort` × 4.6 |
| `silentgear:crimson_iron_ore` | Fortune VIII | `crimson_iron` × 18.4 | Fortune VIII | `crimson_iron` × 27.6 |
| `silentgear:deepslate_bort_ore` | Fortune VIII | `bort` × 4.6 | Fortune VIII | `bort` × 4.6 |
| `theurgy:deepslate_sal_ammoniac_ore` | Fortune VIII | `sal_ammoniac` × 4.6 | Fortune VIII | `sal_ammoniac` × 4.6 |
| `theurgy:sal_ammoniac_ore` | Fortune VIII | `sal_ammoniac` × 4.6 | Fortune VIII | `sal_ammoniac` × 4.6 |
| `undergarden:depthrock_cloggrum_ore` | Fortune VIII | `cloggrum` × 4.6 | Fortune VIII | `cloggrum` × 4.6 |
| `undergarden:depthrock_coal_ore` | Fortune VIII | `minecraft:coal` × 4.6 | Crusher | `minecraft:coal` × 6 |
| `undergarden:depthrock_diamond_ore` | Crusher | `diamond` × 6 | Crusher | `diamond` × 9 |
| `undergarden:depthrock_gold_ore` | Crusher | `gold` × 4 | Crusher | `gold` × 6 |
| `undergarden:depthrock_iron_ore` | Crusher | `iron` × 4 | Crusher | `iron` × 6 |
| `undergarden:depthrock_regalium_ore` | Fortune VIII | `regalium` × 4.6 | Fortune VIII | `regalium` × 4.6 |
| `undergarden:depthrock_utherium_ore` | Fortune VIII | `undergarden:utheric_cluster` × 4.6 | Fortune VIII | `undergarden:utheric_cluster` × 4.6 |
| `undergarden:dreadrock_rogdorium_ore` | Smelter bez kruszenia | `rogdorium` × 1 | Smelter bez kruszenia | `rogdorium` × 1 |
| `undergarden:dreadrock_utherium_ore` | Smelter bez kruszenia | `undergarden:utheric_cluster` × 1 | Smelter bez kruszenia | `undergarden:utheric_cluster` × 1 |
| `undergarden:shiverstone_cloggrum_ore` | Fortune VIII | `cloggrum` × 4.6 | Fortune VIII | `cloggrum` × 4.6 |
| `undergarden:shiverstone_coal_ore` | Fortune VIII | `minecraft:coal` × 4.6 | Crusher | `minecraft:coal` × 6 |
| `undergarden:shiverstone_diamond_ore` | Crusher | `diamond` × 6 | Crusher | `diamond` × 9 |
| `undergarden:shiverstone_froststeel_ore` | Fortune VIII | `froststeel` × 4.6 | Fortune VIII | `froststeel` × 4.6 |
| `undergarden:shiverstone_iron_ore` | Crusher | `iron` × 4 | Crusher | `iron` × 6 |
| `undergarden:shiverstone_regalium_ore` | Fortune VIII | `regalium` × 4.6 | Fortune VIII | `regalium` × 4.6 |
| `undergarden:shiverstone_utherium_ore` | Fortune VIII | `undergarden:utheric_cluster` × 4.6 | Fortune VIII | `undergarden:utheric_cluster` × 4.6 |
| `undergarden:tremblecrust_utherium_ore` | Fortune VIII | `undergarden:utheric_cluster` × 4.6 | Fortune VIII | `undergarden:utheric_cluster` × 4.6 |
| `xycraft_world:aluminum_ore_deepslate` | Fortune VIII | `aluminum` × 18.4 | Fortune VIII | `aluminum` × 27.6 |
| `xycraft_world:aluminum_ore_kivi` | Fortune VIII | `aluminum` × 18.4 | Fortune VIII | `aluminum` × 27.6 |
| `xycraft_world:aluminum_ore_stone` | Fortune VIII | `aluminum` × 18.4 | Fortune VIII | `aluminum` × 27.6 |
| `xycraft_world:xychorium_ore_deepslate_blue` | Fortune VIII | `xychorium` × 9.2 | Fortune VIII | `xychorium` × 9.2 |
| `xycraft_world:xychorium_ore_deepslate_dark` | Fortune VIII | `xychorium` × 9.2 | Fortune VIII | `xychorium` × 9.2 |
| `xycraft_world:xychorium_ore_deepslate_green` | Fortune VIII | `xychorium` × 9.2 | Fortune VIII | `xychorium` × 9.2 |
| `xycraft_world:xychorium_ore_deepslate_light` | Fortune VIII | `xychorium` × 9.2 | Fortune VIII | `xychorium` × 9.2 |
| `xycraft_world:xychorium_ore_deepslate_red` | Fortune VIII | `xychorium` × 9.2 | Fortune VIII | `xychorium` × 9.2 |
| `xycraft_world:xychorium_ore_kivi_blue` | Fortune VIII | `xychorium` × 9.2 | Fortune VIII | `xychorium` × 9.2 |
| `xycraft_world:xychorium_ore_kivi_dark` | Fortune VIII | `xychorium` × 9.2 | Fortune VIII | `xychorium` × 9.2 |
| `xycraft_world:xychorium_ore_kivi_green` | Fortune VIII | `xychorium` × 9.2 | Fortune VIII | `xychorium` × 9.2 |
| `xycraft_world:xychorium_ore_kivi_light` | Fortune VIII | `xychorium` × 9.2 | Fortune VIII | `xychorium` × 9.2 |
| `xycraft_world:xychorium_ore_kivi_red` | Fortune VIII | `xychorium` × 9.2 | Fortune VIII | `xychorium` × 9.2 |
| `xycraft_world:xychorium_ore_stone_blue` | Fortune VIII | `xychorium` × 9.2 | Fortune VIII | `xychorium` × 9.2 |
| `xycraft_world:xychorium_ore_stone_dark` | Fortune VIII | `xychorium` × 9.2 | Fortune VIII | `xychorium` × 9.2 |
| `xycraft_world:xychorium_ore_stone_green` | Fortune VIII | `xychorium` × 9.2 | Fortune VIII | `xychorium` × 9.2 |
| `xycraft_world:xychorium_ore_stone_light` | Fortune VIII | `xychorium` × 9.2 | Fortune VIII | `xychorium` × 9.2 |
| `xycraft_world:xychorium_ore_stone_red` | Fortune VIII | `xychorium` × 9.2 | Fortune VIII | `xychorium` × 9.2 |
