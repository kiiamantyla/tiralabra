# Testausraportti

## Testien ajaminen
Jos haluat ajaa sovellukselle yksikkötestejä, sen voi tehdä komennolla

```bash
poetry run invoke test
```

Testikattavuusraportin voi muodostaa komennolla

```bash
poetry run invoke coverage
```

## Yksikkötestit
Yksikkötesteissä on käytetty unittest-kirjastoa. Testit kattavat pelilogiikan (game.py) sekä tekoälyn heuristiikan ja logiikan (ai.py).

**Testikattavuusraportti**
![Testikattavuus](images/coverage5.png)

Testikattavuus on mitattu coverage-työkalulla.
Testit ajettu 5.12.2026

### game.py
Laattojen yhdistämistä testataan varsinkin virheherkissä tilanteissa:
- tyhjä rivi
- laattojen välissä tyhjä laatta
- laatta yhdistyy vain kerran
- täysi rivi yhdistyy oikein
- koko laudan yhdistymiset

### ai.py
- **Heuristiikka ja tyhjät ruudut:** tyhjien ruutujen laskenta ja käärmeheuristiikka suosii nurkkaa sekä käärmeheuristiikan laattojen oikeat painot
- **Dynaaminen hakusyvyys:** perussyvyys 3 ja syvyys kasvaa kun lauta täyttyy
- **Paras siirto:** palauttaa sallitun suunnan tai `None`
- **Expectimax:**
    - haku syvyydellä 0
    - max- ja chance-solmu testataan toimivalla ja täydellä laudalla
    - voittotesti valitulla voittoarvolla 64 ja testiheuristiikalla
        - tekoäly tekee oikeat siirrot tilanteessa kun varma voitto on 2 siirron päässä ja silloin palautuu voittoarvo 100000

## Käyttöliittymätestaus
Käyttöliittymän testaus on toteutettu manuaalisesti valmiita testitapauksia hyödyntäen. Manuaalitestauksessa keskitytään erityisesti käyttöliittymän toimivuuteen ja käytettävyyteen.

**Testitapaukset**
1. Pelin aloitus ja perussiirrot
- Aloitus: Avaa sivu tyhjällä/uudella sessiolla. Sivulle pitäisi avautua 4x4-pelilauta, jossa on kaksi aloituslaattaa ja pisteet ovat 0.
- Kelvollinen siirto: Paina siirtosuuntaa. Laattojen pitäisi siirtyä painettuun suuntaan ja yhdistyä, jos on mahdollista. Lisäksi uusi laatta pitäisi ilmestyä tyhjään ruutuun ja pisteiden kasvaa, jos laattoja yhdistyi. Paina myös nuolinäppäimiä ja/tai WASD-näppäimiä. Laudan pitäisi liikkua edelleen samalla tavalla.
- Lukkiutunut suunta: Kokeile suuntaa, johon mikään laatoista ei voi liikkua eikä yhdistyä. Laudan ei pitäisi muuttua, eikä uutta laattaa ilmestyä tai pisteiden kasvaa. Näytön yläreunaan pitäisi ilmestyä viesti 'Siirto ei muuttanut lautaa - kokeile toista suuntaa'.
- AI-siirto: Paina 'AI:PÄÄLLE'-nappia eri kohdissa peliä (kun laudalla on eri määrä tyhjiä ruutuja). Tekoälyn pitäisi tehdä järkeviä siirtoja ja vasteajan pitäisi tuntua sopivalta. Myös loppupelissä, kun lauta on täydempi niin järkevä siirto pitäisi syntyä edelleen suhteellisen sulavasti. Peli ei saa jäädä etenkään myöhemmässä vaiheessa (kun hakusyvyys on isompi) jumiin tai aiheuttaa virheitä. Paina myös 'AI:POIS'-nappia. Tekoälyn siirtojen pitäisi pysähtyä.

2. Game over ja uudelleen käynnistys
- Game over: Vie peli tilanteeseen, jossa pelilauta on täynnä eikä siirroilla voi enää muuttaa lautaa. Pisteiden alapuolelle pitäisi ilmestyä Game over -banneri ja siirtonappien pitäisi olla poissa käytöstä. 'Aloita alusta'-nappi on ainoa aktiivinen nappi. Jos 'AI:PÄÄLLE'-nappi on aktiivinen ja peli päättyy niin myös se muuttuu poissa käytössä -tilaan.
- Uudelleen käynnistys: Paina 'Aloita alusta'-nappia. Game over -bannerin pitäisi kadota, pisteiden ja pelilaudan nollautua(/palata aloitustilaan). Kaikkien siirtonappien pitäisi olla käytettävissä.
- Sivun päivitys: Päivitä sivu kesken pelin. Pelin pitäisi säilyä ennallaan eli pelilautaan, pisteisiin tai muuhunkaan ei tule muutoksia.
