# automacao-limpeza-csv

Pipeline automatizado em **Python** e **GitHub Actions** para limpeza, padronização, validação e geração de relatório de arquivos CSV.

## O que o projeto faz
- Remove registros duplicados com base no `id`.
- Padroniza nomes (remoção de espaços extras e capitalização) e datas para o formato `YYYY-MM-DD`.
- Valida e-mails e valores obrigatórios.
- Separa os dados em:
  - `dados_limpos.csv`: registros válidos e padronizados.
  - `pendencias.csv`: registros com falha e o motivo (`motivo_pendencia`).
  - `relatorio.txt`: resumo executivo do processamento.

## Automação na nuvem (CI/CD)
Configurada em `.github/workflows/automacao.yml`, executando automaticamente em alterações de `dados_brutos.csv` ou `limpar_dados.py` (e via disparo manual `workflow_dispatch`), fazendo commit das saídas na branch `main`.
