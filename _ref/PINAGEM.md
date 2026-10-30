# Mochi — Pinagem

Referência de bancada. Imprima e deixe ao lado da protoboard.

> **Status atual:** versão prévia — só a base, com servos e sensores de linha.
> Linhas marcadas `[+]` ainda não estão ligadas.

---

## 1. Base — ESP32 clássico (DevKit v1)

Firmware: `mochi-base-previa.yaml` → depois `mochi-base.yaml`

### 1.1 Em uso agora

| GPIO | Função | Tipo | Liga em |
|:----:|--------|------|---------|
| **18** | Servo esquerdo | LEDC 50 Hz | fio de sinal do servo (laranja/amarelo) |
| **19** | Servo direito | LEDC 50 Hz | fio de sinal do servo |
| **23** | Buzzer / LED de status | saída | opcional — pode ficar sem nada |
| **34** | Sensor de borda esquerdo | ADC1_6, **só entrada** | TCRT5000 `D0` |
| **35** | Sensor de borda direito | ADC1_7, **só entrada** | TCRT5000 `D0` |
| — | Alimentação da lógica | 5 V | `VIN` do DevKit, rail da lógica |
| — | Terra | GND | ponto estrela |

### 1.2 Reservados para a expansão

| GPIO | Função | Tipo | Liga em | Quando |
|:----:|--------|------|---------|--------|
| `[+]` **21** | I2C SDA | I2C | MPU6050 `SDA`, VL53L0X `SDA` | com o IMU |
| `[+]` **22** | I2C SCL | I2C | MPU6050 `SCL`, VL53L0X `SCL` | com o IMU |
| `[+]` **25** | Ultrassônico Trig | saída | HC-SR04 `Trig` | com o sensor de distância |
| `[+]` **26** | Ultrassônico Echo | entrada | HC-SR04 `Echo` **via divisor 10k/20k** | idem |
| `[+]` **36** (VP) | Tensão da bateria | ADC1_0 | divisor 100k/47k | com bateria 2S |
| `[+]` **39** (VN) | Sensor traseiro | ADC1_3 | livre | — |

### 1.3 Proibido e a evitar

| GPIO | Status | Motivo |
|:----:|--------|--------|
| **6–11** | 🚫 **PROIBIDO** | flash SPI interna |
| **0, 2, 15** | ⚠️ evitar | strapping de boot |
| **12** | ⚠️ evitar | strapping — em HIGH **impede o boot** |
| **34–39** | ℹ️ atenção | somente entrada, **sem pull-up interno** |
| ADC2 (0,2,4,12–15,25–27) | ℹ️ atenção | **inutilizável com Wi-Fi ligado** — analógico só em ADC1 (32–39) |

---

## 2. Cabeça — ESP32-S3 N16R8

Firmware: `xiaozhi-esp32`, board `bread-compact-wifi-lcd`, arquivo `firmware/config.h`

> Estes GPIOs são **seus**: a board é de protoboard e os pinos vêm do
> `config.h`, não do hardware. Se mudar aqui, mude lá — e vice-versa.

### 2.1 Áudio — modo Simplex

| GPIO | Macro no `config.h` | Módulo | Pino |
|:----:|---------------------|--------|------|
| **5** | `AUDIO_I2S_MIC_GPIO_SCK` | INMP441 | `SCK` |
| **4** | `AUDIO_I2S_MIC_GPIO_WS` | INMP441 | `WS` |
| **6** | `AUDIO_I2S_MIC_GPIO_DIN` | INMP441 | `SD` |
| — | — | INMP441 | `VDD` → **3V3** · `L/R` → **GND** · `GND` → GND |
| **15** | `AUDIO_I2S_SPK_GPIO_BCLK` | MAX98357A | `BCLK` |
| **16** | `AUDIO_I2S_SPK_GPIO_LRCK` | MAX98357A | `LRC` |
| **7** | `AUDIO_I2S_SPK_GPIO_DOUT` | MAX98357A | `DIN` |
| — | — | MAX98357A | `VIN` → **5 V** · `GND` → GND · `SD` → **deixar livre** |

Também no `config.h`: `#define AUDIO_I2S_METHOD_SIMPLEX`

### 2.2 Display SPI

| GPIO | Macro | ST7789 240×240 | GC9A01 redondo 240×240 |
|:----:|-------|----------------|------------------------|
| **11** | `DISPLAY_MOSI_PIN` | `SDA` | `SDA` / `MOSI` / `DIN` |
| **12** | `DISPLAY_CLK_PIN` | `SCL` | `SCL` / `SCK` / `CLK` |
| **10** | `DISPLAY_CS_PIN` | `CS` | `CS` |
| **13** | `DISPLAY_DC_PIN` | `DC` | `DC` |
| **14** | `DISPLAY_RST_PIN` | `RES` | `RST` |
| **9** | `DISPLAY_BACKLIGHT_PIN` | `BLK` | `BL` |
| — | — | `VCC` → **3V3** · `GND` → GND | idem |

Os nomes de pino variam entre fabricantes. `SDA` pode vir como `MOSI` ou `DIN`;
`SCL` como `SCK` ou `CLK`.

### 2.3 Botões e LED

| GPIO | Macro | Função |
|:----:|-------|--------|
| **0** | `BOOT_BUTTON_GPIO` | boot / configuração de Wi-Fi (onboard) |
| **47** | `TOUCH_BUTTON_GPIO` | **push-to-talk** — botão para GND |
| **40** | `VOLUME_UP_BUTTON_GPIO` | botão para GND |
| **39** | `VOLUME_DOWN_BUTTON_GPIO` | botão para GND |
| **48** | `BUILTIN_LED_GPIO` | WS2812 do DevKitC-1 |
| **21** | `LAMP_GPIO` | livre, sem carga |
| 17 / 18 | *(reserva)* | UART para a base — não usado |

> ⚠️ **Nunca** defina `LAMP_GPIO` ou `BUILTIN_LED_GPIO` como `GPIO_NUM_NC`
> nesta board: há bug conhecido (issue #1851) que trava o firmware no boot.
> Aponte para um GPIO real mesmo sem nada ligado.

### 2.4 Proibido no N16R8

| GPIO | Status | Motivo |
|:----:|--------|--------|
| **26–32** | 🚫 **PROIBIDO** | flash SPI |
| **33–37** | 🚫 **PROIBIDO** | PSRAM octal — é o que diferencia o N16R8 do N8R2 |
| **0, 3, 45, 46** | ⚠️ evitar | strapping |
| **19, 20** | ⚠️ evitar | USB nativo / JTAG |

---

## 3. Divisores de tensão

O ESP32 **não tolera 5 V** nas entradas. Dois pontos precisam de divisor.

### Echo do HC-SR04 — obrigatório `[+]`

```
HC-SR04 Echo ──[ 10 kΩ ]──┬── GPIO 26
                          │
                      [ 20 kΩ ]        5 V → 3,33 V
                          │
                         GND
```

### Leitura de bateria 2S — só se usar bateria `[+]`

```
V+ bateria ──[ 100 kΩ ]──┬── GPIO 36
                         │
                     [ 47 kΩ ]         8,4 V → 2,68 V · fator ≈ 3,13
                         │
                        GND
```

Meça com multímetro e ajuste o filtro `multiply:` no YAML. Resistores de 5%
somados erram o suficiente para a guarda de bateria disparar na hora errada.

---

## 4. Alimentação

```
   fonte 5 V ──┬──► RAIL SERVOS    (+1000 µF +100 nF junto aos servos)
               │         └── servo esq. · servo dir.
               │
               └──► RAIL LÓGICA    (+100 nF)
                         └── ESP32 VIN · sensores

        todos os GND ──► PONTO ESTRELA (junção única)
```

| # | Regra | Se ignorar |
|:-:|-------|------------|
| 1 | GND comum entre servos e ESP32 | servo errático ou mudo |
| 2 | Junção do GND em **um** ponto, nunca em série | resets aleatórios |
| 3 | 1000 µF no rail dos servos, junto a eles | queda derruba o Wi-Fi |
| 4 | Rails de servo e lógica separados | ruído de PWM nos sensores |
| 5 | Servos **nunca** pelo pino 5 V do DevKit | trilha aquece, pode queimar |
| 6 | Emergência corta **só** o rail dos servos | robô some do HA na hora do problema |
| 7 | Jumpers de I2S < 10 cm, trançados com GND | microfone com chiado |
| 8 | INMP441 em **3,3 V** | módulo queimado |

---

## 5. Conferência antes de energizar

- [ ] Continuidade de todos os GNDs (multímetro em beep)
- [ ] Sem curto entre 5 V e GND, nem entre 3V3 e GND
- [ ] GNDs convergindo para um ponto, não em série
- [ ] Polaridade dos eletrolíticos conferida
- [ ] Nada em GPIO **6–11** no ESP32 clássico
- [ ] Nada em GPIO **26–37** no ESP32-S3
- [ ] GPIO **12** do ESP32 clássico sem nada que o puxe para HIGH
- [ ] Divisor do Echo instalado **antes** de ligar o HC-SR04
- [ ] INMP441 em 3,3 V, com `L/R` em GND
- [ ] MAX98357A com `SD` livre
- [ ] Servos **desconectados** no primeiro boot
- [ ] Rodas no ar
- [ ] Botão de emergência ao alcance da mão

---

## 6. Resumo em uma linha

| Placa | Servos | Linha | I2C | Distância | Bateria | Áudio | Display |
|-------|--------|-------|-----|-----------|---------|-------|---------|
| **ESP32 base** | 18, 19 | 34, 35 | 21, 22 `[+]` | 25, 26 `[+]` | 36 `[+]` | — | — |
| **ESP32-S3 cabeça** | — | — | — | — | — | mic 5,4,6 · spk 15,16,7 | 11,12,10,13,14,9 |
