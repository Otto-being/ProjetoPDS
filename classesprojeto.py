class Usuario:
    def __init__(self, id_usuario: int, nome: str, email: str, senha: str):
        """Construtor da classe Usuario."""
        self.id = id_usuario
        self.nome = nome
        self.email = email
        self.senha = senha  # Em um sistema real, seria criptografada

    def __str__(self) -> str:
        """Exibe as informações do usuário (ocultando a senha por segurança)."""
        return f"Usuário [{self.id}]: {self.nome} | E-mail: {self.email}"

    # Método 1: Validar login
    def verificar_senha(self, senha_tentativa: str) -> bool:
        """Verifica se a senha informada confere com a cadastrada."""
        if self.senha == senha_tentativa:
            print(f"[Login] Usuário '{self.nome}' autenticado com sucesso!")
            return True
        print(f"[Alerta] Senha incorreta para o usuário '{self.nome}'.")
        return False

    # Método 2: Alterar e-mail
    def actualizar_email(self, novo_email: str):
        """Atualiza o e-mail do usuário se ele for válido (contiver @)."""
        if "@" in novo_email:
            self.email = novo_email
            print(f"[Sucesso] E-mail de {self.nome} atualizado para: {novo_email}")
        else:
            print(f"[Erro] O e-mail '{novo_email}' é inválido.")


class Categoria:
    def __init__(self, id_categoria: int, nome: str, descricao: str, limite_mensal: float):
        """Construtor da classe Categoria."""
        self.id = id_categoria
        self.nome = nome
        self.descricao = descricao
        self.limite_mensal = limite_mensal

    def __str__(self) -> str:
        """Exibe as informações da categoria."""
        return f"Categoria [{self.id}]: {self.nome} | Limite Mensal: R$ {self.limite_mensal:.2f}"

    # Método 1: Alterar limite orçamentário
    def atualizar_limite(self, novo_limite: float):
        """Atualiza o teto de gastos da categoria."""
        if novo_limite >= 0:
            self.limite_mensal = novo_limite
            print(f"[Orçamento] Novo limite da categoria '{self.nome}': R$ {self.limite_mensal:.2f}")
        else:
            print("[Erro] O limite mensal não pode ser negativo.")

    # Método 2: Alerta de teto estourado
    def verificar_meta(self, valor_gasto: float) -> bool:
        """Verifica se os gastos atuais ultrapassaram o limite da categoria."""
        if valor_gasto > self.limite_mensal:
            print(f"[ALERTA] Alerta de Gastos! Você gastou R$ {valor_gasto:.2f} na categoria '{self.nome}' (Limite: R$ {self.limite_mensal:.2f}).")
            return True
        print(f"[OK] Gastos de R$ {valor_gasto:.2f} estão dentro do limite para '{self.nome}'.")
        return False


class Movimentacao:
    def __init__(self, id_mov: int, valor: float, data: str, descricao: str, tipo: str, usuario_id: int, categoria_id: int):
        """Construtor da classe Movimentacao."""
        self.id = id_mov
        self.valor = valor          # Alterado para float para aceitar centavos
        self.data = data            # Tratado como str (ex: "2026-06-09")
        self.descricao = descricao
        self.tipo = tipo.upper()    # Armazena sempre em maiúsculo: 'RECEITA' ou 'DESPESA'
        self.usuario_id = usuario_id
        self.categoria_id = categoria_id

    def __str__(self) -> str:
        """Exibe as informações detalhadas da movimentação."""
        sinal = "+" if self.tipo == "RECEITA" else "-"
        return f"Movimentação [{self.id}] - Data: {self.data} | {self.descricao} | Valor: {sinal}R$ {self.valor:.2f} ({self.tipo})"

    # Método 1: Correção de lançamento
    def alterar_valor(self, novo_valor: float):
        """Permite corrigir o valor caso tenha ocorrido um erro de digitação."""
        if novo_valor > 0:
            print(f"[Ajuste] Alterando valor da mov. {self.id} de R$ {self.valor:.2f} para R$ {novo_valor:.2f}")
            self.valor = novo_valor
        else:
            print("[Erro] O valor da movimentação deve ser maior que zero.")

    # Método 2: Formatação simplificada para tabelas/extratos
    def exibir_extrato_linha(self) -> str:
        """Retorna uma linha compacta para simular um extrato bancário."""
        sinal = "(+)" if self.tipo == "RECEITA" else "(-)"
        return f"{self.data} | {self.descricao:<20} | {sinal} R$ {self.valor:>8.2f}"


# =====================================================================
# 5. BLOCO DE TESTES DOS OBJETOS
# =====================================================================
if __name__ == "__main__":
    print("--- SISTEMA FINANCEIRO: INSTANCIANDO OBJETOS ---\n")

    # Instanciando 2 Objetos de Usuário
    user1 = Usuario(1, "Alice Silva", "alice@email.com", "senha123")
    user2 = Usuario(2, "Bruno Costa", "bruno@email.com", "bruno2026")

    # Instanciando 2 Objetos de Categoria
    cat1 = Categoria(10, "Alimentação", "Gastos com supermercado e delivery", 600.00)
    cat2 = Categoria(20, "Lazer", "Cinema, shows e viagens", 300.00)

    # Instanciando 2 Objetos de Movimentação
    # Nota: os ids de usuário e categoria vinculam as tabelas logicamente
    mov1 = Movimentacao(100, 55.90, "2026-06-01", "Almoço de domingo", "DESPESA", user1.id, cat1.id)
    mov2 = Movimentacao(101, 2500.00, "2026-06-05", "Salário Mensal", "RECEITA", user1.id, cat2.id)

    # Exibindo os objetos criados usando print() (Dispara o método __str__)
    print("--- Dados Cadastrados (Método __str__) ---")
    print(user1)
    print(user2)
    print(cat1)
    print(cat2)
    print(mov1)
    print(mov2)
    print("-" * 60)

    # Executando e Testando os Métodos Criados
    print("\n--- Testando Métodos: Classe 'Usuario' ---")
    user1.verificar_senha("senha_errada")  # Deve falhar
    user1.verificar_senha("senha123")      # Deve passar
    user2.actualizar_email("bruno.novo@provedor.com")

    print("\n--- Testando Métodos: Classe 'Categoria' ---")
    cat1.atualizar_limite(750.00)
    cat2.verificar_meta(350.00)            # Deve estourar o limite de 300.00

    print("\n--- Testando Métodos: Classe 'Movimentacao' ---")
    mov1.alterar_valor(62.50)              # Corrigindo o valor do almoço
    print("\nVisualização no Extrato Dinâmico:")
    print(mov1.exibir_extrato_linha())
    print(mov2.exibir_extrato_linha())
    print("-" * 60)
