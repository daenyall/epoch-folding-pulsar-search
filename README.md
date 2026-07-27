# Pulsar Signal Detector (Epoch Folding)

Program w języku Python służący do detekcji okresowych sygnałów radiowych ukrytych w silnym szumie tła. Projekt wykorzystuje algorytm **Epoch Folding** oraz podstawowe operacje macierzowe biblioteki **NumPy**

## Jak to działa?

1. **Generowanie danych:** Tworzony jest syntetyczny sygnał ciągły z nałożonym zaszumieniem (szum gaussowski).
2. **Epoch Folding:** Dla każdego testowanego okresu sygnał jest cięty na równe odcinki i układany w macierz 2D, a następnie uśredniany po kolumnach (`axis=0`). Działa to jak filtr i szum wygasza się do zera, a zsynchronizowany sygnał ulega wzmocnieniu
3. **Detekcja:** Wyznaczane jest odchylenie standardowe dla każdego złożonego profilu. Wyższa wartość oznacza wykrycie okresowości.

## Wymagania

* Python 3.x
* NumPy
* Matplotlib

Instalacja zależności:

```bash
pip install numpy matplotlib
```
Uruchomienie
```bash
python main.py
```

Po uruchomieniu programu wygenerowany zostanie wykres z widocznym pikiem w miejscu rzeczywistego okresu sygnału. Poniżej znaduje się przykładowy wynik. 

![Periodogram](periodogram.png)