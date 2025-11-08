# Desafio de Automação Digital: Gestão de Peças, Qualidade e Armazenamento

Protótipo completo que automatiza a inspeção, armazenamento e análise de peças produzidas em uma linha industrial. A solução entrega:

- Motor de inspeção automática seguindo critérios de peso, cor e comprimento
- Gestão de caixas com capacidade limitada (10 peças) e fechamento automático
- Relatórios consolidados com totais e motivos das reprovações
- Interface de menu interativo para execução local e uma versão simulada para GitHub Pages

---

## Índice

- [Arquitetura e Componentes Principais](#arquitetura-e-componentes-principais)
- [Requisitos de Qualidade Implementados](#requisitos-de-qualidade-implementados)
- [Instalação e Execução Local](#instalação-e-execução-local)
  - [Pré-requisitos](#pré-requisitos)
  - [Windows 10 ou superior](#windows-10-ou-superior)
  - [Linux (Ubuntu/Fedora, etc.)](#linux-ubuntufedora-etc)
  - [macOS (12 Monterey ou superior)](#macos-12-monterey-ou-superior)
  - [Scripts Disponíveis](#scripts-disponíveis)
- [Menu Interativo Local (CLI)](#menu-interativo-local-cli)
- [Interface Web (GitHub Pages)](#interface-web-github-pages)
- [Evidências](#evidências)
- [Testes e Cobertura 100%](#testes-e-cobertura-100)
  - [Relatório de Cobertura](#relatório-de-cobertura)
- [Exemplos de Entradas e Saídas](#exemplos-de-entradas-e-saídas)
- [Parte Teórica – Análise e Discussão](#parte-teórica--análise-e-discussão)
  - [Contextualização: Automação na Indústria](#contextualização-automação-na-indústria)
  - [Estruturação do Raciocínio Lógico](#estruturação-do-raciocínio-lógico)
  - [Benefícios Percebidos](#benefícios-percebidos)
  - [Desafios Enfrentados](#desafios-enfrentados)
  - [Reflexão Final: Evolução com Sensores, IA e Integração Industrial](#reflexão-final-evolução-com-sensores-ia-e-integração-industrial)
- [Publicação e Organização do Projeto](#publicação-e-organização-do-projeto)

---

## Arquitetura e Componentes Principais

- `industrial_automation.domain`: entidades imutáveis (`Piece`, `Box`, `InspectionResult`) e objetos de valor (`QualityCriteria`)
- `industrial_automation.services`: orquestradores de regras (`InspectionService`, `StorageService`, `ProductionController`)
- `industrial_automation.repositories`: persistência em memória (`InMemoryPieceRepository`)
- `industrial_automation.reports`: geração de relatórios consolidados
- `industrial_automation.cli`: menu interativo em modo texto (`MenuApp`)
- `docs/index.html`: experiência interativa para GitHub Pages usando mocks e `localStorage`

Todas as camadas seguem princípios SOLID, Clean Code e DRY, reduzindo acoplamento, duplicação e complexidade cognitiva.

---

## Requisitos de Qualidade Implementados


| Critério              | Regra aplicada                                    |
| ---------------------- | ------------------------------------------------- |
| Peso                   | Entre**95 g** e **105 g** (inclusive)             |
| Cor                    | Somente**azul** ou **verde**                      |
| Comprimento            | Entre**10 cm** e **20 cm** (inclusive)            |
| Capacidade da caixa    | 10 peças por caixa                               |
| Fechamento automático | Caixa marcada como "fechada" ao atingir 10 peças |
| Relatórios            | Totais aprovados, reprovados, motivos e caixas    |

---

## Instalação e Execução Local

### Pré-requisitos

- Python 3.12 instalado (certifique-se de que o comando esteja acessível pelo terminal)
- Git (opcional, para clonar o repositório)

A base de código utiliza o layout [`src`](https://packaging.python.org/en/latest/tutorials/packaging-projects/) e scripts de automação para cada sistema operacional. Eles criam um ambiente virtual, instalam as dependências (`requirements.txt`) e registram o pacote em modo editável, dispensando o uso manual de `PYTHONPATH`.

### Windows 10 ou superior

```powershell
# 1. Clonar ou entrar na pasta do projeto
cd C:\Users\User\projetos\graduacao\modulo2\graduacao-modulo2

# 2. Executar o script de configuração
PowerShell -ExecutionPolicy Bypass -File .\scripts\setup_windows.ps1

# 3. Ativar o ambiente virtual
.\.venv\Scripts\Activate.ps1

# 4. Rodar testes com cobertura (opcional)
coverage run --branch -m unittest discover -s tests
coverage report -m

# 5. Iniciar o menu interativo local
python -m industrial_automation.cli.app

# 6. Ao finalizar, sair do ambiente
deactivate
```

> **Dica:** se `py -3.12` não estiver disponível, instale o Python 3.12 da Microsoft Store ou ajuste o script para o executável instalado localmente.

### Linux (Ubuntu/Fedora, etc.)

```bash
# 1. Entrar na pasta do projeto
cd ~/projetos/graduacao/modulo2/graduacao-modulo2

# 2. Garantir permissão e executar o script
chmod +x scripts/setup_linux.sh
./scripts/setup_linux.sh

# 3. Ativar o ambiente virtual
source .venv/bin/activate

# 4. Rodar testes com cobertura (opcional)
coverage run --branch -m unittest discover -s tests
coverage report -m

# 5. Iniciar o menu interativo
python -m industrial_automation.cli.app

# 6. Finalizar sessão virtual quando desejar
deactivate
```

> **Observação:** os scripts assumem `python3.12`. Caso sua distribuição forneça apenas `python3`, crie um alias ou ajuste o script para o executável correto.

### macOS (12 Monterey ou superior)

```bash
# 1. Entrar na pasta do projeto
cd ~/projetos/graduacao/modulo2/graduacao-modulo2

# 2. Ajustar permissão e rodar o script
chmod +x scripts/setup_mac.sh
./scripts/setup_mac.sh

# 3. Ativar o ambiente virtual
source .venv/bin/activate

# 4. Executar testes com cobertura (opcional)
coverage run --branch -m unittest discover -s tests
coverage report -m

# 5. Iniciar o menu interativo
python -m industrial_automation.cli.app

# 6. Encerrar o ambiente virtual
deactivate
```

> **Observação:** instale o Python 3.12 via Homebrew (`brew install python@3.12`) e garanta que o executável `python3.12` esteja no PATH.

### Scripts Disponíveis

- `scripts/setup_windows.ps1`
- `scripts/setup_linux.sh`
- `scripts/setup_mac.sh`

Todos criam `.venv`, instalam dependências definidas em `requirements.txt`, registram o pacote em modo editável (`pip install -e .`) e instruem a execução de testes ou do menu interativo.

---

## Menu Interativo Local (CLI)


| Opção | Ação                             |
| ------- | ---------------------------------- |
| 1       | Cadastrar nova peça               |
| 2       | Listar peças aprovadas/reprovadas |
| 3       | Remover peça cadastrada           |
| 4       | Listar caixas fechadas             |
| 5       | Gerar relatório final             |
| 0       | Sair                               |

Validações implementadas:

- Impede IDs vazios ou duplicados
- Converte valores numéricos com tratamento de erro
- Retorna motivos detalhados para peças reprovadas

### Exemplo de Execução (trecho)

```
=== Menu Principal ===
1 - Cadastrar nova peça
2 - Listar peças aprovadas/reprovadas
3 - Remover peça cadastrada
4 - Listar caixas fechadas
5 - Gerar relatório final
0 - Sair
Selecione uma opção: 1
ID da peça: PC-001
Peso (g): 100
Comprimento (cm): 15
Cor: azul
Peça aprovada e armazenada com sucesso!
```

```
Selecione uma opção: 5
=== Relatório Final ===
Total de peças aprovadas: 7
Total de peças reprovadas: 2
Quantidade de caixas utilizadas: 1
Caixas fechadas: 0

Detalhes das reprovações:
- PC-008: Peso fora da faixa aceitável (95g a 105g)
- PC-009: Cor não permitida (somente azul ou verde)
```

---

## Interface Web (GitHub Pages)

O arquivo `docs/index.html` provê uma versão do menu com os mesmos fluxos, simulando o backend por meio de `localStorage`. Para publicar:


---

## Evidências

Abaixo evidências do fluxo proposto:

- Cadastrando uma peça com sucesso:
![Cadastrando uma Peça com Sucesso](docs/evidencias/cadastro_peca_sucesso.png)
![Cadastrado com Sucesso](docs/evidencias/cadastro_sucesso.png)

- Cadastrando uma peça com erro:
![Cadastrando uma Peça com Erro](docs/evidencias/cadastro_peca_erro.png)
![Cadastrado com Erro](docs/evidencias/cadastro_erro.png)

- Listagem de Peças Aprovadas e Reprovadas:
![Listagem de Peças Aprovadas e Reprovadas](docs/evidencias/lista_pecas_apro_reprov.png)

- Remover Peça Cadastrada:
![Remover Peça Cadastrada](docs/evidencias/revover_peca.png)
![Peça Removida](docs/evidencias/revover_peca_sucesso.png)

- Caixas Fechadas:
![Caixas Fechadas](docs/evidencias/caixas_fechadas.png)

- Relatório Consolidado:
![Relatório Consolidado](docs/evidencias/relatorio_consolidado.png)

---

## Testes e Cobertura 100%

- Framework: `unittest`
- Comando padrão: `coverage run --branch -m unittest discover -s tests`
- Relatório: `coverage report -m`
- Configuração `pyproject.toml` exige `fail_under = 100`, garantindo 100% em linhas, métodos e branches

Conjunto de testes:

- Validação de critérios de qualidade (`test_quality_criteria.py`)
- Serviço de inspeção (`test_inspection_service.py`)
- Serviço de armazenamento (`test_storage_service.py`)
- Repositório em memória (`test_piece_repository.py`)
- Geração de relatórios (`test_report_generator.py`)
- Controlador de produção end-to-end (`test_production_controller.py`)
- Menu interativo (fluxos positivos, erros, duplicidade e relatórios) (`test_cli.py`)
- Entidade de peça (`test_piece.py`)

### Relatório de Cobertura

Resultado obtido com `py -3.12 -m coverage report -m`:

```
Name                                                          Stmts   Miss Branch BrPart    Cover
------------------------------------------------------------------------------------------------
src\industrial_automation\__init__.py                             2      0      0      0  100.00%
src\industrial_automation\cli\app.py                            109      0     32      0  100.00%
src\industrial_automation\domain\inspection.py                   24      0      0      0  100.00%
src\industrial_automation\domain\piece.py                        10      0      0      0  100.00%
src\industrial_automation\domain\quality_criteria.py             20      0      0      0  100.00%
src\industrial_automation\domain\storage.py                      19      0      0      0  100.00%
src\industrial_automation\reports\report_generator.py            27      0      4      0  100.00%
src\industrial_automation\repositories\piece_repository.py       34      0      2      0  100.00%
src\industrial_automation\services\inspection_service.py         18      0      8      0  100.00%
src\industrial_automation\services\production_controller.py      48      0      2      0  100.00%
src\industrial_automation\services\storage_service.py            24      0      6      0  100.00%
------------------------------------------------------------------------------------------------
TOTAL                                                           335      0     54      0  100.00%
```

---

## Exemplos de Entradas e Saídas


| Entrada                                             | Resultado                            |
| --------------------------------------------------- | ------------------------------------ |
| Peça`PC-010`, 100 g, azul, 15 cm                   | Aprovada e armazenada                |
| Peça`PC-011`, 94 g, azul, 15 cm                    | Reprovada: peso fora da faixa        |
| Peça`PC-012`, 102 g, vermelho, 12 cm               | Reprovada: cor não permitida        |
| 10 peças aprovadas                                 | Caixa 1 fechada automaticamente      |
| `Gerar relatório` após 7 aprovadas e 3 reprovadas | Totais exibidos + motivos detalhados |

---

## Parte Teórica – Análise e Discussão

### Contextualização: Automação na Indústria

- A automação reduz erros humanos na inspeção manual de peças
- Aumenta a rastreabilidade, garante conformidade normativa e otimiza custos operacionais
- Permite reações rápidas a desvios de qualidade, evitando retrabalho em massa

### Estruturação do Raciocínio Lógico

- Separação de responsabilidades (DDD + SOLID) diminui a complexidade cognitiva (CDD)
- Critérios de inspeção encapsulados em objetos de valor reutilizáveis
- Controlador central orquestra inspeção, repositório, armazenamento e relatórios
- Serviços puros facilitam testes e futura troca de infraestrutura

```mermaid
flowchart TD
    A[Início] --> B[Input: dados da peça]
    B --> C{Peso entre 95g e 105g?}
    C -- Não --> R[Reprovar peça]
    C -- Sim --> D{Cor azul ou verde?}
    D -- Não --> R
    D -- Sim --> E{Comprimento entre 10cm e 20cm?}
    E -- Não --> R
    E -- Sim --> F[Registrar como aprovada]
    F --> G[Armazenar em caixa atual]
    G --> H{Caixa lotada?}
    H -- Sim --> I[Fechar caixa e criar nova]
    H -- Não --> J[Continuar na caixa]
    R --> K[Registrar motivos da reprovação]
    I --> L[Atualizar relatório]
    J --> L
    K --> L
    L --> M[Relatório consolidado]
```

### Benefícios Percebidos

- Padronização do julgamento de qualidade, eliminando vieses
- Visibilidade instantânea das caixas completas e recursos utilizados
- Base pronta para integrações futuras ou incorporação de sensores físicos

### Desafios Enfrentados

- Prover uma jornada fluída e interativa
- Criar setup para Experiência do Usuário visando validar o conceito e dar mais subsidios para produtação da solução proposta
- Tratar dados inválidos e duplicados sem aumentar a complexidade da interface

### Reflexão Final: Evolução com Sensores, IA e Integração Industrial

- **Sensores**: Leitura automática de peso, cor e dimensões pode alimentar o sistema em tempo real
- **IA**: Modelos de visão computacional podem classificar defeitos complexos além dos critérios atuais
- **Integração Industrial**: Conexão como APIs REST, Webhooks por exemplo permitiria sincronizar ordens de produção, rastrear lotes e alimentar dashboards corporativos

---

## Publicação e Organização do Projeto

- Código Python no diretório `src/industrial_automation`
- Testes unitários em `tests/`
- Scripts auxiliares em `scripts/`
- Interface web em `docs/`
