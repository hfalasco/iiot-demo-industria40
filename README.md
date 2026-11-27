# 🏭 IIoT Demo: do sensor ao dashboard

> Uma miniatura de arquitetura **IoT industrial (Indústria 4.0)** que roda no seu computador: um sensor simulado manda dados em tempo real, uma regra detecta a falha e um dashboard mostra tudo ao vivo.

![Dashboard da demo](docs/dashboard.png)

---

## 📌 Sumário

- [Como funciona](#-como-funciona)
- [O que você vai precisar](#-o-que-você-vai-precisar)
- [Passo 1: Baixar o projeto](#passo-1-baixar-o-projeto)
- [Passo 2: Instalar o Python e a biblioteca MQTT](#passo-2-instalar-o-python-e-a-biblioteca-mqtt)
- [Passo 3: Instalar o Node.js e o Node-RED](#passo-3-instalar-o-nodejs-e-o-node-red)
- [Passo 4: Instalar os pacotes dentro do Node-RED](#passo-4-instalar-os-pacotes-dentro-do-node-red)
- [Passo 5: Importar o fluxo](#passo-5-importar-o-fluxo)
- [Passo 6: Rodar a demo](#passo-6-rodar-a-demo)
- [Passo 7: Simular uma falha](#passo-7-simular-uma-falha-)
- [Deu problema?](#-deu-problema)
- [Personalizar](#-personalizar)
- [Autores](#-autores)

---

## 🧠 Como funciona

```
┌──────────────────┐     ┌──────────────┐     ┌──────────────────┐     ┌──────────────┐
│ sensor_caldeira  │ ──► │ Broker MQTT  │ ──► │    Node-RED      │ ──► │  Dashboard   │
│     (Python)     │     │  (porta 1883)│     │ regra de alerta  │     │  tempo real  │
└──────────────────┘     └──────────────┘     └──────────────────┘     └──────────────┘
      CAMPO                COMUNICAÇÃO          COLETA E REGRAS           CONSUMO
```

| Na demo | Na indústria real |
|---|---|
| Script Python | Sensor / CLP no campo |
| Broker MQTT | Camada de comunicação (OPC UA, Modbus, MQTT) |
| Node-RED | Coleta e regras de alarme |
| Dashboard | Tela de supervisão (ex.: AVEVA PI Vision) |

O sensor simula a **temperatura de uma caldeira** (~180 °C). Quando passa de **230 °C**, o sistema dispara um **alerta**.

---

## 🧰 O que você vai precisar

| Ferramenta | Para quê | Link |
|---|---|---|
| Python 3.10+ | Rodar o sensor simulado | [python.org](https://www.python.org/downloads/) |
| Node.js (versão LTS) | Rodar o Node-RED | [nodejs.org](https://nodejs.org/) |
| Navegador | Ver o dashboard | Qualquer um |

⏱️ **Tempo total de instalação:** ~15 minutos (só na primeira vez).

> 💻 Os comandos abaixo são para **Windows (Prompt de Comando)**. No Linux/macOS são os mesmos, trocando `python` por `python3`.

---

## Passo 1: Baixar o projeto

**Opção A, com Git:**
```bash
git clone https://github.com/hfalasco/iiot-demo-industria40.git
cd iiot-demo-industria40
```

**Opção B, sem Git:** clique no botão verde **`<> Code` → `Download ZIP`** aqui no GitHub e extraia a pasta.

✅ **Deu certo se:** você tem uma pasta com `sensor_caldeira.py`, `fluxo_node_red.json` e este `README.md`.

---

## Passo 2: Instalar o Python e a biblioteca MQTT

1. Instale o **Python** pelo [python.org](https://www.python.org/downloads/).
   > ⚠️ Na primeira tela do instalador, marque **"Add Python to PATH"**.
2. Abra o **Prompt de Comando** dentro da pasta do projeto e rode:
   ```bash
   pip install -r requirements.txt
   ```

✅ **Deu certo se:** aparecer `Successfully installed paho-mqtt...` (ou `Requirement already satisfied`).

---

## Passo 3: Instalar o Node.js e o Node-RED

1. Instale o **Node.js (LTS)** pelo [nodejs.org](https://nodejs.org/) e aceite as opções padrão.
2. **Feche e abra de novo** o Prompt de Comando.
3. Instale o Node-RED:
   ```bash
   npm install -g --unsafe-perm node-red
   ```
4. Inicie o Node-RED:
   ```bash
   node-red
   ```

✅ **Deu certo se:** aparecer a linha
```
Server now running at http://127.0.0.1:1880/
```

> ⚠️ **Não feche essa janela.** Se fechar, o Node-RED desliga.

---

## Passo 4: Instalar os pacotes dentro do Node-RED

1. Abra no navegador: **http://127.0.0.1:1880**
2. Clique no menu **☰** (canto superior direito) → **Gerenciar paleta** (*Manage palette*).
3. Vá na aba **Instalar** (*Install*), pesquise e instale um de cada vez:

   | Pacote | Função |
   |---|---|
   | `node-red-contrib-aedes` | Broker MQTT |
   | `@flowfuse/node-red-dashboard` | Dashboard |

✅ **Deu certo se:** os dois aparecerem na aba **Nós** (*Nodes*) da paleta.

---

## Passo 5: Importar o fluxo

1. Clique em **☰ → Importar** (*Import*).
2. Clique em **"selecione um arquivo para importar"** e escolha o `fluxo_node_red.json`.
3. Clique em **Importar**.
4. Clique no botão vermelho **Implementar** (*Deploy*), no topo.

✅ **Deu certo se:** aparecer uma aba **"Demo IIoT - Caldeira"** com os nós conectados.

> 💾 Isso só precisa ser feito **uma vez**. O Node-RED salva o fluxo.

---

## Passo 6: Rodar a demo

Você vai precisar de **2 janelas de terminal abertas ao mesmo tempo**:

**🖥️ Terminal 1: Node-RED** (se ainda não estiver rodando)
```bash
node-red
```

**🖥️ Terminal 2: Sensor** (dentro da pasta do projeto)
```bash
python sensor_caldeira.py
```

Deve aparecer uma leitura por segundo:
```
Conectado em localhost:1883 | topico: usina/caldeira1/temperatura
Comandos: f = falha | n = normal | q = sair

2026-11-27T15:40:01  CALD1_TEMP = 180.3 C
2026-11-27T15:40:02  CALD1_TEMP = 179.8 C
```

**🌐 Navegador: Dashboard**
```
http://127.0.0.1:1880/dashboard/caldeira
```

✅ **Deu certo se:** o ponteiro do gauge estiver no **verde** (~180 °C) e o gráfico estiver se desenhando.

---

## Passo 7: Simular uma falha 🔥

Clique dentro do **Terminal 2 (sensor)**, digite a letra e aperte **Enter**:

| Comando | O que acontece |
|---|---|
| `f` | 🔥 **Falha**: a temperatura sobe até ~260 °C |
| `n` | ✅ **Normal**: a temperatura volta para ~180 °C |
| `q` | ⏹️ Desliga o sensor |

> As leituras continuam rolando enquanto você digita. Tudo bem se a letra aparecer "misturada": é só apertar Enter.

### O que observar no dashboard

| Cor | Faixa | Status |
|---|---|---|
| 🟢 Verde | abaixo de 200 °C | Normal |
| 🟡 Amarelo | 200 a 230 °C | Atenção |
| 🔴 Vermelho | acima de 230 °C | **ALERTA**, com notificação na tela |

💡 **Dica de apresentação:** deixe o terminal e o dashboard **lado a lado** na tela. O público vê você digitar `f` e o ponteiro ir para o vermelho em seguida.

---

## 🆘 Deu problema?

| Sintoma | Como resolver |
|---|---|
| `'node-red' não é reconhecido como comando` | Use `npx node-red`, ou feche e abra o terminal de novo |
| `'python' não é reconhecido como comando` | Use `py sensor_caldeira.py`, ou reinstale o Python marcando **Add to PATH** |
| `'pip' não é reconhecido como comando` | Use `python -m pip install -r requirements.txt` |
| `ConnectionRefusedError` ao rodar o sensor | O Node-RED não está rodando ou você não clicou em **Implementar** (Passo 5) |
| Dashboard abre, mas fica parado | Confira se o Terminal 2 está mostrando leituras |
| Página do dashboard não encontrada | O pacote `@flowfuse/node-red-dashboard` não foi instalado (Passo 4) |
| Erro de porta `1883` em uso | Outro broker MQTT (ex.: Mosquitto) já está rodando. Feche-o e reinicie o Node-RED |

---

## 🔧 Personalizar

**Mudar o limite do alerta:** no Node-RED, dê dois cliques no nó **"Regra de alerta"**, altere a linha abaixo e clique em **Implementar**:
```javascript
const LIMITE = 230;
```

**Mudar a temperatura normal ou de falha:** no `sensor_caldeira.py`:
```python
TEMP_NORMAL = 180.0
TEMP_FALHA = 260.0
```

---

## ⚠️ Limitações

Este projeto é **didático**:

- O gráfico guarda só os **últimos 2 minutos**, em memória. Ao fechar o Node-RED, o histórico se perde. Na indústria, isso é papel de um **historiador de processo** (ex.: AVEVA PI Data Archive).
- O broker MQTT aceita conexões **sem senha e sem criptografia**. Use apenas localmente.

---

## 👥 Autores

Trabalho **IoT na Indústria 4.0**, Engenharia de Software, **UNAERP**, 2026.

- Henrique Falasco de Souza
- João Filipe Betin
- Miguel Mendes Sant'ana
- Rafael Gonçalves Guerino
