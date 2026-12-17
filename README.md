# Robosoutez2026-code_archive
Kód pro Robosoutěž na ČVUT 2026 - Využívá stavebnici Brian a NXT

### O robotovi
Robot využívá gyroskop k prostorové orientaci a předem dané konstrukční parametry (obvod kola a podobně), aby byl schopný přesně určovat vzdálenost, kterou urazil

Začíná přímo u prvního dílu na delší straně tak, aby mohl zatočit doprava a pokračovat ve sbírání dílů

Postupně sebere všechny díly

### O softwaru
Využívá 3 hlavní funkce:
- funkci pro zastavení motorů - stop_all_motors()
- funkci pro otočení o daný úhel - turn_by_angle(deg)
- funkci pro pojezd o danou vzdálenost - drive_distance(distance_mm, base_speed=250)

Poslední dvě funkce přijímají i záporné hodnoty (např.: pro otočení opačným směrem nebo při couvání)

Funkce drive() obsahuje instrukce pro robota které se postupně spustí. Zde můžete upravovat jeho pohyb pomocí předešlých 3 funkcí
