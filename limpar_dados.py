import csv
from datetime import datetime

ARQUIVO_ENTRADA = "dados_brutos.csv"
ARQUIVO_LIMPO = "dados_limpos.csv"
ARQUIVO_PENDENCIAS = "pendencias.csv"
ARQUIVO_RELATORIO = "relatorio.txt"

def padronizar_nome(nome):
    return " ".join(nome.strip().split()).title()

def padronizar_data(data_str):
    data_str = data_str.strip()
    for formato in ("%d/%m/%Y", "%Y-%m-%d"):
        try:
            return datetime.strptime(data_str, formato).strftime("%Y-%m-%d")
        except ValueError:
            continue
    return None

def email_valido(email):
    email = email.strip()
    return bool(email and "@" in email and "." in email.split("@")[-1])

def processar():
    vistos = set()
    linhas_limpas = []
    pendencias = []
    total_lidas = 0
    duplicadas_removidas = 0

    with open(ARQUIVO_ENTRADA, mode="r", encoding="utf-8") as f:
        leitor = csv.DictReader(f)
        for linha in leitor:
            total_lidas += 1
            chave_id = linha["id"].strip()

            if chave_id in vistos:
                duplicadas_removidas += 1
                continue
            vistos.add(chave_id)

            nome = padronizar_nome(linha["nome"])
            email = linha["email"].strip().lower()
            data = padronizar_data(linha["data_cadastro"])
            valor = linha["valor"].strip()

            erros = []
            if not email_valido(email):
                erros.append("email_invalido_ou_vazio")
            if not data:
                erros.append("data_invalida")
            if not valor:
                erros.append("valor_vazio")

            if erros:
                linha_erro = {
                    "id": chave_id,
                    "nome": nome,
                    "email": email,
                    "data_cadastro": linha["data_cadastro"].strip(),
                    "valor": valor,
                    "motivo_pendencia": "; ".join(erros),
                }
                pendencias.append(linha_erro)
            else:
                linhas_limpas.append({
                    "id": chave_id,
                    "nome": nome,
                    "email": email,
                    "data_cadastro": data,
                    "valor": f"{float(valor):.2f}",
                })

    with open(ARQUIVO_LIMPO, mode="w", encoding="utf-8", newline="") as f:
        campos = ["id", "nome", "email", "data_cadastro", "valor"]
        escritor = csv.DictWriter(f, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(linhas_limpas)

    with open(ARQUIVO_PENDENCIAS, mode="w", encoding="utf-8", newline="") as f:
        campos = ["id", "nome", "email", "data_cadastro", "valor", "motivo_pendencia"]
        escritor = csv.DictWriter(f, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(pendencias)

    resumo = (
        "=== RELATORIO DE PROCESSAMENTO ===\n"
        f"Total de linhas lidas: {total_lidas}\n"
        f"Duplicadas removidas: {duplicadas_removidas}\n"
        f"Registros validos (dados_limpos.csv): {len(linhas_limpas)}\n"
        f"Registros com erro (pendencias.csv): {len(pendencias)}\n"
    )
    with open(ARQUIVO_RELATORIO, mode="w", encoding="utf-8") as f:
        f.write(resumo)

    print(resumo)

if __name__ == "__main__":
    processar()
