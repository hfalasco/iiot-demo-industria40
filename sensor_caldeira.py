"""
Sensor simulado - Temperatura da Caldeira 1
Demo: IoT na Industria 4.0 - do sensor ao dashboard

Publica uma leitura por segundo via MQTT no broker local (Node-RED + Aedes).
Comandos durante a demo (digite e aperte Enter):
    f  -> simula FALHA (temperatura sobe ate passar do limite)
    n  -> volta ao NORMAL
    q  -> sai
"""
import json
import random
import threading
import time
from datetime import datetime

import paho.mqtt.client as mqtt

BROKER = "localhost"
PORTA = 1883
TOPICO = "usina/caldeira1/temperatura"

TEMP_NORMAL = 180.0   # valor de operacao normal (graus C)
TEMP_FALHA = 260.0    # valor alvo quando simulamos falha

estado = {"modo": "normal", "rodando": True}


def ler_comandos():
    """Le comandos do teclado sem travar o envio de dados."""
    while estado["rodando"]:
        cmd = input().strip().lower()
        if cmd == "f":
            estado["modo"] = "falha"
            print(">>> MODO FALHA: temperatura subindo...")
        elif cmd == "n":
            estado["modo"] = "normal"
            print(">>> MODO NORMAL: temperatura voltando ao normal...")
        elif cmd == "q":
            estado["rodando"] = False


def main():
    # 1) Conecta no broker MQTT (camada de comunicacao)
    cliente = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="sensor-caldeira1")
    cliente.connect(BROKER, PORTA)
    cliente.loop_start()
    print(f"Conectado em {BROKER}:{PORTA} | topico: {TOPICO}")
    print("Comandos: f = falha | n = normal | q = sair\n")

    threading.Thread(target=ler_comandos, daemon=True).start()

    temperatura = TEMP_NORMAL
    while estado["rodando"]:
        # 2) "Le" o sensor: caminha devagar ate o alvo, com um pouco de ruido
        alvo = TEMP_FALHA if estado["modo"] == "falha" else TEMP_NORMAL
        temperatura += (alvo - temperatura) * 0.15 + random.uniform(-1.5, 1.5)

        # 3) Monta a mensagem (parecido com uma tag: valor + unidade + horario)
        leitura = {
            "tag": "CALD1_TEMP",
            "valor": round(temperatura, 1),
            "unidade": "C",
            "timestamp": datetime.now().isoformat(timespec="seconds"),
        }

        # 4) Publica no broker
        cliente.publish(TOPICO, json.dumps(leitura))
        print(f"{leitura['timestamp']}  {leitura['tag']} = {leitura['valor']} C")
        time.sleep(1)

    cliente.loop_stop()
    cliente.disconnect()
    print("Sensor desligado.")


if __name__ == "__main__":
    main()
