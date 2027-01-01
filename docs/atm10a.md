# Wspólna aktualizacja Rosharu i QuestionMark

**Jedna paczka i jedna komenda dla obu serwerów.** Zmianę modów lub własnych
skryptów KubeJS dla Rosharu wdrażamy również na QuestionMark i odwrotnie.
Obie instancje używają `neoforge/atm10a`. W Prism wystarczy jeden profil gry.

| Instancja | Adres LAN | Sposób uruchamiania |
| --- | --- | --- |
| Roshar | `roshar.lan:25570` | Crafty, autostart |
| QuestionMark | `questionmark.lan:25568` | Crafty, start ręczny |

Po opublikowaniu przetestowanej zmiany na `main` i zatrzymaniu obu serwerów
w Crafty wykonaj poniższą komendę z katalogu repozytorium na Macu.

```bash
./scripts/update-atm10a.sh --apply
```

[Skrypt](../scripts/update-atm10a.sh) działa wyłącznie na parze Roshar
i QuestionMark. Sam `git push` udostępnia aktualizację klientom przy
następnym starcie Prisma. Wdrożenie na QNAP uruchamia powyższa komenda.

## Od zmiany w paczce do uruchomienia gry

1. Dodaj, zaktualizuj lub usuń mod w `neoforge/atm10a`. Własne skrypty serwera
   trzymaj w `kubejs/server_scripts/modpack/`. Uruchom `packwiz refresh` w katalogu
   paczki. Sprawdź `git diff` oraz działanie paczki testowej. Zachowuj przypięte
   wersje pozostałych modów.
2. Uruchom `./scripts/update-atm10a.sh --check` z katalogu repozytorium.
   Kontrola może działać podczas gry. Porównuje lokalny indeks z oboma serwerami,
   sprawdza źródła zmienianych plików i pokazuje dodania (`+`), podmiany (`~`)
   i usunięcia (`-`). Bez argumentów skrypt wykonuje tę samą kontrolę.
   Jeśli do kontroli potrzebny jest nowy JAR z CurseForge, użyj
   [katalogu z testowej instancji](#skąd-skrypt-bierze-pliki).
3. Przed zmianami zrób kopie światów w Crafty, szczególnie przy usuwaniu modów.
   Zatrzymaj oba serwery. Zatwierdź i wyślij na GitHub zmiany paczki na gałąź
   `main`. Jeśli zmiana wymaga nowych plików z CurseForge, odśwież instancję
   w Prism albo wskaż przygotowany katalog JAR-ów.
4. Uruchom raz `./scripts/update-atm10a.sh --apply`. Poczekaj na potwierdzenie
   dla obu serwerów. Po instalacji uruchom w Crafty serwer, na którym chcesz
   grać. Sprawdź log, wejście do gry i działanie zmienionych modów.
   Drugą instancję możesz sprawdzić później, bez równoczesnego uruchamiania obu.

## Co trafia na serwery

Skrypt sprawdza sumy kontrolne z `pack.toml`, `index.toml` i metadanych modów.
Wysyła tylko zmiany w serwerowych plikach `mods/*.jar` i własnych skryptach
`kubejs/server_scripts/modpack/*.js` objętych indeksem. W momencie wdrożenia
mechanizmu 26 grudnia 2026 r. oba serwery miały 431 takich modów i 4 skrypty.
Skrypt pomija `side = "client"` i siedem wyjątków z importu CurseForge
oznaczonych jako `both` — Sodium, Sodium Extra, Iris, Dark Mode Everywhere,
Drippy Loading Screen, Not Enough Animations i Simple Backups.

**Każdy serwer zachowuje własny świat, poziom trudności, port, operatorów,
białą listę i konfigurację.** Oficjalne skrypty spoza indeksu, pliki
`server.properties`, katalogi `config/`, `defaultconfigs/` i dane graczy pozostają
na miejscu. Skrypt nie uruchamia ani nie zatrzymuje instancji.

## Zwoje budowniczych w Akashic Tome

Na Rosharze i QuestionMarku możesz nosić w jednym **Akashic Tome** zwoje
**Resource Scroll** z kilku chatek budowniczych. Każdy zwój zachowuje
powiązanie ze swoją chatką.

1. W stole do craftingu połącz **Akashic Tome** z jednym przypisanym zwojem.
   Użyj otrzymanego tomu w kolejnym craftingu, aby dodać następny zwój.
2. Kliknij tomem prawym przyciskiem w powietrze i wybierz potrzebny zwój.
3. Kliknij lewym przyciskiem w powietrze, aby wrócić do postaci tomu i móc
   wybrać inny zwój.

Packwiz pobiera [konfigurację Akashic Tome](../neoforge/atm10a/config/akashictome-common.toml)
przy starcie gry z Prisma. Na obu serwerach dopisano `minecolonies:resourcescroll`
do listy `"Whitelisted Items"` w `config/akashictome-common.toml`, ponieważ
serwer sprawdza tę listę przy craftingu.

Jeśli przywrócisz kopię sprzed tej zmiany, dopisz ten sam wpis w pliku
przywróconego serwera przed jego uruchomieniem. Zachowaj pozostałe wpisy
oraz `"Allow all items to be added" = false`. Konfigurację serwera
aktualizujemy osobno od wdrożenia modów i skryptów KubeJS.

## Ochrona minerów Occultism przed zniszczeniem

Na Rosharze i QuestionMarku w `config/occultism-server.toml` ustawiono:

```toml
[items]
minerOutputBeforeBreak = true
```

Dimensional Mineshaft przenosi minera do wyjścia przy **1 punkcie pozostałej
trwałości**. Można go wtedy naprawić i ponownie włożyć do kopalni. Do tej ochrony
nie jest potrzebny enchant Unusing; ustawienie dotyczy wszystkich tierów minerów.
Nie zapewnia automatycznej naprawy. Trzeba pozostawić miejsce w odbiorze kopalni.

[Konfiguracja we wspólnej paczce](../neoforge/atm10a/config/occultism-server.toml)
jest objęta indeksem Packwiz i pobierana przez Prism przy następnym starcie
instancji. W stosunku do poprzedniego pliku obu serwerów zmieniono tylko
`minerOutputBeforeBreak` z `false` na `true`; pozostałe ustawienia zachowano.

Pliki obu serwerów zmieniono przy zatrzymanych instancjach, po wykonaniu kopii
konfiguracji. **Ustawienie obowiązuje po ponownym uruchomieniu serwera.**
Kopalnie odczytują tę wartość podczas tworzenia swoich obiektów, więc samo
`/reload` nie jest wystarczającą metodą aktualizacji już wczytanych maszyn.
Serwer synchronizuje swoją konfigurację z połączonym klientem.

Wspólny instalator modów i skryptów zachowuje katalog `config/`, więc kolejne
aktualizacje go nie nadpisują. Po przywróceniu starszej kopii serwera lub ręcznej
wymianie konfiguracji ustaw ponownie tę jedną wartość w istniejącej sekcji
`[items]`, przy wyłączonym serwerze. Zachowaj jego pozostałe ustawienia.

## Skąd skrypt bierze pliki

Na Macu potrzebne są Git, SSH z aliasem `qnap`, historia Git obejmująca commit
`cd2ab0c` oraz Python 3.11+ lub Python 3.9+ z modułem `tomli`. Skrypt korzysta
z Pythona w kontenerze Crafty i działa jako użytkownik `crafty`.

Własne pliki z indeksu pochodzą z repozytorium. Dla modów opisanych w
`.pw.toml` skrypt szuka zgodnego JAR-a w
`~/Library/Application Support/PrismLauncher/instances/ATM10AERO-0.7.1/minecraft/mods`.
Jeśli metadane zawierają bezpośredni adres HTTPS, skrypt może pobrać brakujący
plik. Przy samych identyfikatorach CurseForge potrzebny jest lokalny JAR.
W obu trybach można wskazać inny katalog, np. z testowej instancji Prisma.

```bash
./scripts/update-atm10a.sh --check --mods-dir "/ścieżka/do/mods"
./scripts/update-atm10a.sh --apply --mods-dir "/ścieżka/do/mods"
```

## Kontrola i cofanie zmian

Tryb `--apply` wymaga zgodności lokalnego commitu z `main` na GitHubie
oraz czystych katalogów `scripts/` i `neoforge/atm10a/`. Przed podmianą
skrypt sprawdza oba UUID, porty, wersję NeoForge, procesy, blokady światów
i dotychczasowe pliki. Dodatkowy JAR, lokalna podmiana lub konflikt ze
skryptem spoza indeksu przerywa operację. Sprawdź wtedy różnice i uwzględnij
zamierzone zmiany we wspólnej paczce przed kolejną próbą.

Podczas przygotowania obu zestawów skrypt zachowuje poprzednie wersje zmienianych
plików w `/crafty/servers/.atm10a-pair/` w kontenerze. Przy błędzie podmiany
lub końcowej weryfikacji próbuje przywrócić obie instancje. Jeśli po przerwaniu
operacji pozostał plik `pending`, pozostaw oba serwery wyłączone. Sprawdź
wskazany tam katalog, plik `previous.json` i kopie w `old/` przed wznowieniem.
Pierwsze porównanie korzysta z [potwierdzonego zestawu początkowego](https://github.com/Nakorek/minecraft-modpacks/tree/cd2ab0ca0a01b95738ed11e18ead5bb14b772ff5/neoforge/atm10a).
Po pierwszej zmianie punktem odniesienia jest `current.json` zapisany po udanym wdrożeniu.

Jeśli problem ujawni się dopiero po uruchomieniu gry, zatrzymaj oba serwery,
cofnij zmianę paczki przez `git revert`, wyślij ją na `main` i ponownie
uruchom wspólną aktualizację z właściwymi JAR-ami. Cofnięcie modów nie cofa
zmian w światach. W razie potrzeby przywróć odpowiednie kopie z Crafty.

## Testy skryptu

Testy lokalne uruchom z katalogu repozytorium. Używają tymczasowych plików
i sprawdzają m.in. przywrócenie obu zestawów po błędzie na drugim serwerze.

```bash
python3 -B -m unittest discover -s tests -v
```

## Zmiana wydania ATM10A

Skrypt obsługuje mody i własne skrypty w ATM10A 0.7.1 na Minecraft 1.21.1
i NeoForge 21.1.250. Przy zmianie wydania, Minecrafta lub loadera przerywa pracę.
Nową wersję najpierw sprawdź na osobnej instancji. Zaimportuj oficjalny ZIP
klienta przez packwiz do pustego katalogu, porównaj metadane, zachowaj
nasze dodatki i sprawdź oficjalny pakiet serwerowy dla obu instancji.
Przed migracją zaktualizuj obsługiwane wersje i wykluczenia w skrypcie.
Oficjalne konfiguracje i zadania wymagają importu nowego ZIP-a do Prisma.
