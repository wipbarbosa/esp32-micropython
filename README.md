# ESP32 IoT - DHT11 + LED + Buzzer via MQTT

Projeto de estação IoT usando ESP32, com leitura de temperatura/umidade (DHT11),
controle de LED e buzzer remotamente via MQTT, usando o app **IoT MQTT Panel** (Android/iOS).

## Componentes
- ESP32
- Sensor DHT11 (pino GPIO 15)
- LED (pino GPIO 2)
- Buzzer passivo (pino GPIO 23, controlado via PWM)

## Como funciona

O ESP32 se conecta ao WiFi e a um broker MQTT público (`broker.mqttdashboard.com`), e:

- **Publica** os dados do DHT11 no tópico `expc/dht` (temperatura e umidade em JSON)
- **Recebe** comandos no tópico `expc/led` (`"on"` / `"off"`) para ligar/desligar o LED
- **Recebe** comandos no tópico `expc/buzzer` (número inteiro) para tocar o buzzer:
  - `0` desliga o buzzer
  - Qualquer outro valor define a frequência (em Hz) que o buzzer toca

## Configuração

Antes de rodar, edite o arquivo `main.py` e substitua:

```python
sta_if.connect('SEU_WIFI_AQUI', 'SUA_SENHA_AQUI')
```

pelas credenciais reais da sua rede WiFi.

> ⚠️ **Nunca** faça commit de senhas reais no repositório. Use variáveis de ambiente
> ou um arquivo de configuração separado (adicionado ao `.gitignore`) para projetos
> que vão além de uso pessoal/educacional.

## App de controle (IoT MQTT Panel)

Configure os seguintes painéis no app:

| Painel  | Tópico          | Tipo    | Valores           |
|---------|------------------|---------|-------------------|
| LED     | `expc/led`       | Switch  | `on` / `off`      |
| Buzzer  | `expc/buzzer`    | Slider  | `0` a `2000` (Hz) |
| Clima   | `expc/dht`       | Texto   | JSON (somente leitura) |

## Broker MQTT

Usa o broker público `broker.mqttdashboard.com` (HiveMQ). Para produção, recomenda-se
usar um broker próprio com autenticação.