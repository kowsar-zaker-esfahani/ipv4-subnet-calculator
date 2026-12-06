# IPv4 Subnet Calculator

Ein einfaches Kommandozeilentool in Python zur Analyse von IPv4-Netzwerken. Das Programm nutzt ausschließlich die Python-Standardbibliothek (ipaddress) und benötigt keine externen Pakete.

## Funktionen

- Unterstützt sowohl die CIDR-Notation (z. B. 192.168.1.10/24) als auch IP-Adresse mit Subnetzmaske (z. B. 10.0.0.0/255.255.0.0).
- Ermittelt automatisch die zugehörige Netzwerkadresse, auch wenn eine einzelne Host-IP eingegeben wird (strict=False).
- Berechnet die wichtigsten Netzwerkinformationen:
  - Netzwerkadresse und Broadcast-Adresse
  - Subnetzmaske und CIDR-Präfix
  - Bereich der nutzbaren Host-Adressen sowie Anzahl der gesamten und nutzbaren Adressen
  - Prüfung, ob es sich um ein privates oder öffentliches Netzwerk handelt
- Fängt ungültige Eingaben ab und gibt eine verständliche Fehlermeldung aus.

## Voraussetzungen

- Python 3.8 oder höher (keine zusätzlichen Bibliotheken erforderlich)

## Verwendung

1. Repository klonen:
```bash
git clone https://github.com/kowsar-zaker-esfahani/ipv4-subnet-calculator.git
cd ipv4-subnet-calculator
```
2. Programm starten:
```bash
python subnet_calculator.py
```
3. Eine IPv4-Adresse mit Präfix oder Subnetzmaske eingeben. Mit q lässt sich das Programm beenden.

## Beispielausgabe
```text
IPv4 Subnet Calculator (type 'q' to quit)
Example inputs: 192.168.1.10/24 or 10.0.0.0/255.255.0.0

Enter IPv4 address with mask: 192.168.1.10/24

--- Subnet Analysis Result ---
Network Address     : 192.168.1.0
Broadcast Address   : 192.168.1.255
Subnet Mask         : 255.255.255.0
CIDR Prefix         : /24
Usable Host Range   : 192.168.1.1 - 192.168.1.254
Total Addresses     : 256
Usable Hosts        : 254
Private Network     : Yes
------------------------------

Enter IPv4 address with mask: q
Exiting calculator.
```
