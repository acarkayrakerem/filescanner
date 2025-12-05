norcom-filescanner
==================

Kurzer Überblick, wie das Tool gestartet, konfiguriert und überprüft wird.

Voraussetzungen
---------------
- Python 3.11 (oder kompatibel)
- Abhängigkeiten installieren: `pip install -r requirements.txt`
- Laufender RabbitMQ-Broker. Für lokale Tests kann `docker compose up -d` die Instanz aus `docker-compose.yml` starten (Ports 5672 und 15672 werden verwendet).

Programmstart
-------------
1. (Optional) Virtuelle Umgebung aktivieren.
2. gewünschtes Startverzeichnis und Queue-Namen festlegen, z. B. `python main.py test_data scan_queue`.
3. Bei Bedarf den RabbitMQ-Host überschreiben: `python main.py /pfad/zum/scan scan_queue --host 192.168.1.50`.

Konfiguration / Parameter
-------------------------
- `directory` (Positional): Root-Verzeichnis, das rekursiv durchsucht wird; jeder gefundene Dateipfad wird gesendet.
- `queue_name` (Positional): Ziel-Queue auf dem RabbitMQ-Broker; wird automatisch erzeugt, falls sie fehlt.
- `--host` (Optional, Default `localhost`): Hostname oder IP des RabbitMQ-Servers.

Nachrichten in RabbitMQ prüfen
------------------------------
1. RabbitMQ-Management UI öffnen: `http://localhost:15672` (Standardbenutzer `guest` / Passwort `guest`).
2. Unter **Queues** die angegebene Queue (`queue_name`) auswählen.
3. Im Abschnitt **Messages** auf **Get messages** klicken. Die gesendeten Dateipfade erscheinen im Payload-Feld.
4. Alternativ kann jedes AMQP-Client-Tool (z. B. `rabbitmqadmin` oder ein eigenes Skript mit `pika`) die Queue konsumieren.
