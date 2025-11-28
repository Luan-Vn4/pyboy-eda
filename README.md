# 🎮 pyboy-eda

Sistema orientado a eventos para análise de estatísticas para Pokemon Gold 
utilizando o emulador PyBoy.

## 📋 1. Sobre o Projeto

Este projeto utiliza o emulador PyBoy para monitorar e analisar estatísticas do 
jogo Pokemon Gold em tempo real. Através da leitura direta da memória do emulador, 
o sistema detecta eventos importantes do jogo e gera um relatório final com as 
estatísticas coletadas.

### 🎯 Propósito

O objetivo é fornecer uma ferramenta de análise que permite rastrear 
automaticamente diversas métricas durante a execução do jogo, como:
- 👣 Número de passos dados
- ⚔️ Quantidade de batalhas realizadas
- 🎣 Pokemon capturados e vistos
- 💰 Dinheiro ganho e gasto

### 🛠️ Tecnologias Utilizadas

- **🐍 Python 3.12+**: Linguagem de programação principal
- **🎮 PyBoy**: Emulador de Game Boy que permite acesso à memória do jogo
- **📡 Arquitetura Orientada a Eventos**: Padrão Event Bus para desacoplamento entre detectores e processadores

### ✨ Funcionalidades

O sistema monitora e registra:
- **👣 Passos**: Detecta mudanças na posição do jogador no mapa
- **⚔️ Batalhas**: Identifica quando uma batalha começa
- **🎣 Pokemon Capturados**: Monitora mudanças na Pokedex própria
- **👁️ Pokemon Vistos**: Monitora mudanças na Pokedex de avistados
- **💰 Dinheiro**: Rastreia ganhos e gastos de dinheiro durante o jogo

## 🚀 2. Como Rodar

### 📦 Requisitos

- 🐍 Python 3.12 ou superior
- 💾 ROM do Pokemon Gold (arquivo `.gbc`)
- 💾 (Opcional) Save state do jogo (arquivo `.state`)

### 📥 Instalação

1. Clone o repositório:
```bash
git clone <url-do-repositorio>
cd pyboy-eda
```

2. Instale as dependências usando `uv` (recomendado):
```bash
uv sync
```

Ou usando `pip`:
```bash
pip install -e .
```

### ⚙️ Configuração

1. Coloque a ROM do Pokemon Gold na pasta `roms/`:
   - O arquivo deve se chamar `pokemon-gold.gbc` ou ajuste o caminho em `main.py`

2. (Opcional) Coloque um save state na pasta `roms/`:
   - O arquivo deve se chamar `pokemon-gold.gbc.state` ou ajuste o caminho em `main.py`

3. Ajuste os caminhos em `main.py` se necessário:
```python
ROM_PATH = "./roms/pokemon-gold.gbc"
SAVE_STATE_PATH = "./roms/pokemon-gold.gbc.state"
```

### ▶️ Execução

Execute o programa:
```bash
python main.py
```

O emulador será iniciado e começará a monitorar os eventos do jogo. Ao fechar 
o emulador, um relatório final será exibido no terminal com todas as 
estatísticas coletadas.

## 📁 3. Organização

### 📂 Estrutura de Diretórios

```
pyboy-eda/
├── main.py                 # 🚪 Ponto de entrada do programa
├── pyproject.toml          # ⚙️ Configuração do projeto e dependências
└── 📁 src/
    ├── pokemon_sumarizer.py    # 📊 Agregador de estatísticas
    ├── 📁 events/
    │   ├── event_bus.py        # 📡 Barramento de eventos
    │   ├── 📁 detectors/          # 🔍 Detectores de eventos
    │   │   ├── battle_detector.py
    │   │   ├── catch_detector.py
    │   │   ├── discovery_detector.py
    │   │   ├── money_detector.py
    │   │   └── step_detector.py
    │   ├── 📁 handlers/           # ⚙️ Processadores de eventos
    │   │   ├── battle_event_handler.py
    │   │   ├── money_event_handler.py
    │   │   ├── pokemon_caught_event_handler.py
    │   │   ├── pokemon_seen_event_handler.py
    │   │   └── step_event_handler.py
    │   └── 📁 models/              # 📦 Modelos de eventos
    │       ├── battle_event.py
    │       ├── money_event.py
    │       ├── pokemon_caught_event.py
    │       ├── pokemon_seen_event.py
    │       └── step_event.py
    └── 📁 typing/
        └── numbers.py           # 🔢 Tipos auxiliares
```

### 🏗️ Arquitetura

O projeto utiliza o padrão **Event Bus** para desacoplar a detecção de eventos do processamento dos mesmos.

#### 🔧 Componentes Principais

1. **🔍 Detectors (Detectores)**
   - Monitoram endereços específicos da memória do emulador
   - Detectam mudanças de estado (passos, batalhas, capturas, etc.)
   - Publicam eventos no Event Bus quando detectam mudanças
   - Exemplos: `StepDetector`, `BattleDetector`, `MoneyDetector`

2. **📦 Events (Eventos)**
   - Modelos que representam eventos do jogo
   - Contêm dados relevantes sobre o evento
   - Exemplos: `StepEvent`, `BattleEvent`, `MoneyEvent`

3. **📡 Event Bus**
   - Barramento central que gerencia a comunicação entre detectores e handlers
   - Permite que múltiplos handlers se inscrevam no mesmo tipo de evento
   - Desacopla completamente detectores de handlers

4. **⚙️ Handlers (Processadores)**
   - Processam eventos publicados no Event Bus
   - Atualizam as estatísticas no `PokemonSumarizer`
   - Exemplos: `StepEventHandler`, `BattleEventHandler`, `MoneyEventHandler`

5. **📊 PokemonSumarizer**
   - Armazena todas as estatísticas coletadas
   - Fornece métodos para atualizar cada tipo de estatística
   - Gera o relatório final ao término da execução

#### 🔄 Fluxo de Dados

```
🎮 Emulador (Memória)
    ↓
🔍 Detector (monitora memória)
    ↓
📡 Event Bus (publica evento)
    ↓
⚙️ Handler (processa evento)
    ↓
📊 PokemonSumarizer (atualiza estatísticas)
    ↓
📋 Relatório Final
```

### 💡 Exemplo de Funcionamento

1. O `StepDetector` monitora os endereços de memória que contêm a posição do jogador
2. Quando detecta uma mudança de posição, cria um `StepEvent` e publica no Event Bus
3. O `StepEventHandler`, que está inscrito no Event Bus para `StepEvent`, recebe o evento
4. O handler chama `pokemon_sumarizer.increment_steps_count()`
5. Ao final da execução, o `PokemonSumarizer` exibe todas as estatísticas coletadas

