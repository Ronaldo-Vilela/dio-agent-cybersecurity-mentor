"""
Validação local do laboratório de SQL Injection (antes vs. depois).

Executa testes controlados em banco SQLite em memória para comprovar:
1. Que a versão vulnerável sofre bypass de autenticação com entrada manipulada.
2. Que a versão corrigida autentica usuários legítimos e bloqueia a injeção.
"""

from app_seguro import (
    autenticar_usuario_seguro,
    criar_banco_laboratorio as criar_banco_seguro,
)
from app_vulneravel import (
    autenticar_usuario_vulneravel,
    criar_banco_laboratorio as criar_banco_vulneravel,
)


def executar_validacao() -> None:
    payload_lab = "admin' --"

    # 1. Validação na versão vulnerável
    conn_vuln = criar_banco_vulneravel()
    login_legitimo_vuln = autenticar_usuario_vulneravel(
        conn_vuln, "estudante", "dio123456"
    )
    bypass_vuln = autenticar_usuario_vulneravel(
        conn_vuln, payload_lab, "senha-qualquer"
    )

    assert login_legitimo_vuln is not None, "Login legítimo deveria funcionar."
    assert (
        bypass_vuln is not None and bypass_vuln[1] == "admin"
    ), "A versão vulnerável deveria demonstrar o bypass em laboratório."

    # 2. Validação na versão segura
    conn_seguro = criar_banco_seguro()
    login_legitimo_seguro = autenticar_usuario_seguro(
        conn_seguro, "estudante", "dio123456"
    )
    tentativa_injecao_seguro = autenticar_usuario_seguro(
        conn_seguro, payload_lab, "senha-qualquer"
    )
    senha_errada_seguro = autenticar_usuario_seguro(
        conn_seguro, "admin", "senha-errada"
    )

    assert login_legitimo_seguro is not None, "Login legítimo deveria funcionar."
    assert (
        tentativa_injecao_seguro is None
    ), "Consulta parametrizada deve bloquear tentativa de SQL Injection."
    assert senha_errada_seguro is None, "Senha incorreta deve ser rejeitada."

    print("[OK] Versão vulnerável: bypass reproduzido em ambiente local controlado.")
    print("[OK] Versão segura: login legítimo aprovado e SQL Injection mitigado.")


if __name__ == "__main__":
    executar_validacao()
