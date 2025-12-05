import os
import pika
import argparse

def publish_files(directory: str, queue_name: str, rabbitmq_host: str = "localhost") -> None:
    if not os.path.isdir(directory):
        raise ValueError(f"{directory!r} ist kein gültiges Verzeichnis")
    connection_params = pika.ConnectionParameters(host=rabbitmq_host)
    connection = pika.BlockingConnection(connection_params)
    channel = connection.channel()
    channel.queue_declare(queue=queue_name) #Control

    for root, _, files in os.walk(directory):
        for filename in files:
            full_path = os.path.join(root, filename)
            channel.basic_publish(
                exchange="",
                routing_key=queue_name,
                body=full_path.encode("utf-8"),
            )
    connection.close()        

def main() -> None:
        parser = argparse.ArgumentParser(description="Durchsucht ein Verzeichnis rekursiv und sendet Dateipfade an eine RabbitMQ-Queue.")
        parser.add_argument("directory", type=str, help="Startverzeichnis, das rekursiv durchsucht werden soll")
        parser.add_argument("queue_name", type=str, help="Name der RabbitMQ-Queue, an die Nachrichten gesendet werden")
        parser.add_argument("--host", type=str, default="localhost", help="RabbitMQ-Host (Standard: localhost)")

        args = parser.parse_args()

        publish_files(
        directory=args.directory,
        queue_name=args.queue_name,
        rabbitmq_host=args.host,
    )

if __name__ == "__main__":
    main()                     

    