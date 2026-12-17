# Treiber-Engineering-Masterclass
Beginne mit dem portablen SDK: Gerätezustände, Bereichsprüfung, Ausrichtung, Fehlerbehandlung und C-ABI. Führe CMake/CTest, Cargo-Tests und das Offline-Studio aus. Linux-Miscdevice, Windows-KMDF und Android-AIDL sind getrennte Referenzpfade. Eine Puffersimulation ist kein echter Bustreiber.

## Kernel
[Labor](../../labs/kernel/README.md). Übung: Profil ausführen, Fehlerzustand und Rücksetzung prüfen, Grenzen zur realen Hardware dokumentieren.

## USB
[Labor](../../labs/usb/README.md). Übung: Profil ausführen, Fehlerzustand und Rücksetzung prüfen, Grenzen zur realen Hardware dokumentieren.

## PCIe
[Labor](../../labs/pcie/README.md). Übung: Profil ausführen, Fehlerzustand und Rücksetzung prüfen, Grenzen zur realen Hardware dokumentieren.

## GPU & Anzeige
[Labor](../../labs/gpu/README.md). Übung: Profil ausführen, Fehlerzustand und Rücksetzung prüfen, Grenzen zur realen Hardware dokumentieren.

## Speicher
[Labor](../../labs/storage/README.md). Übung: Profil ausführen, Fehlerzustand und Rücksetzung prüfen, Grenzen zur realen Hardware dokumentieren.

## Netzwerk
[Labor](../../labs/network/README.md). Übung: Profil ausführen, Fehlerzustand und Rücksetzung prüfen, Grenzen zur realen Hardware dokumentieren.

## Funk
[Labor](../../labs/wireless/README.md). Übung: Profil ausführen, Fehlerzustand und Rücksetzung prüfen, Grenzen zur realen Hardware dokumentieren.

## Audio
[Labor](../../labs/audio/README.md). Übung: Profil ausführen, Fehlerzustand und Rücksetzung prüfen, Grenzen zur realen Hardware dokumentieren.

## Eingabe & HID
[Labor](../../labs/hid/README.md). Übung: Profil ausführen, Fehlerzustand und Rücksetzung prüfen, Grenzen zur realen Hardware dokumentieren.

## Embedded
[Labor](../../labs/embedded/README.md). Übung: Profil ausführen, Fehlerzustand und Rücksetzung prüfen, Grenzen zur realen Hardware dokumentieren.

## Android
[Labor](../../labs/android/README.md). Übung: Profil ausführen, Fehlerzustand und Rücksetzung prüfen, Grenzen zur realen Hardware dokumentieren.

## Virtuell & Sicherheit
[Labor](../../labs/virtual/README.md). Übung: Profil ausführen, Fehlerzustand und Rücksetzung prüfen, Grenzen zur realen Hardware dokumentieren.

## Dokumentations-Engineering-Labor V2
1. Führe `python tools/docs_sdk.py progress` aus und vergleiche die generierte Tabelle mit dem Ledger.
2. Führe `python tools/docs_sdk.py validate` und `python -m unittest discover -s tests -p test_docs_sdk.py -v` aus.
3. Teste in einer temporären Kopie einen fehlenden Link, ein unsicheres SVG und einen falschen CI-SHA. Erwartung: Ablehnung, keine Änderung des Ledgers.
4. Importiere die lokale CI-Beispieldatei anhand der [SDK-Anleitung](../../docs/DOCS-SDK.md). Importierte Metadaten sind nicht authentifiziert und erteilen keine Freigabe. Kein Netzwerk oder automatische Veröffentlichung.

## V3 Evidence Engineering
Führe die V2/V3-Regression und Paketgenerierung gemäß [V3-Anleitung](../../docs/DOCS-V3.md) aus. Teste in einer temporären Kopie einen Zyklus und manipulierte Nachweise. Verwende nur Testschlüssel. Signierte Nachweise ersetzen keine reale Plattformprüfung oder menschliche Freigabe.
