
alunos = []
matricula_sequencial = {}
CURSOS_VALIDOS = {"GES", "GEA", "GEC", "GET", "GEE"}

def cadastrar_aluno():
    """
    Função para cadastrar um novo aluno.
    Pede nome, e-mail e curso, gera a matrícula automaticamente
    e adiciona o aluno à lista.
    """
    print("\n--- Cadastro de Aluno ---")
    nome = input("Digite o nome do aluno: ")
    email = input("Digite o e-mail do aluno: ")
    while True:
        curso = input("Digite o nome do curso (GES, GEA, GEC, GET, GEE): ").upper()
        if curso in CURSOS_VALIDOS:
            break
        print("Curso inválido! Digite um dos cursos válidos: GES, GEA, GEC, GET, GEE.")

    if curso not in matricula_sequencial:
        matricula_sequencial[curso] = 0
    matricula_sequencial[curso] += 1
    numero_sequencial = matricula_sequencial[curso]
    matricula = f"{curso}{numero_sequencial}"

    novo_aluno = {
        "nome": nome,
        "email": email,
        "curso": curso,
        "matricula": matricula
    }
    alunos.append(novo_aluno)
    print(f"\nAluno {nome} cadastrado com sucesso!")
    print(f"Matrícula gerada: {matricula}")

def listar_alunos():
    """
    Função para listar todos os alunos cadastrados.
    """
    print("\n--- Lista de Alunos ---")
    if not alunos:
        print("Nenhum aluno cadastrado.")
    else:
        for aluno in alunos:
            print(f"Nome: {aluno['nome']}, E-mail: {aluno['email']}, Curso: {aluno['curso']}, Matrícula: {aluno['matricula']}")

def atualizar_aluno():
    """
    Função para atualizar o e-mail e/ou curso de um aluno,
    buscando pela matrícula.
    """
    print("\n--- Atualizar Aluno ---")
    matricula = input("Digite a matrícula do aluno a ser atualizado: ")
    
    for aluno in alunos:
        if aluno["matricula"] == matricula:
            print(f"Aluno {aluno['nome']} encontrado. O que você gostaria de atualizar?")
            novo_email = input("Digite o novo e-mail (deixe em branco para não alterar): ")
            while True:
                novo_curso = input("Digite o novo curso (deixe em branco para não alterar): ").upper()
                if not novo_curso or novo_curso in CURSOS_VALIDOS:
                    break
                print("Curso inválido! Digite um dos cursos válidos: GES, GEA, GEC, GET, GEE.")

            if novo_email:
                aluno["email"] = novo_email
            if novo_curso:
                aluno["curso"] = novo_curso
            print("Aluno atualizado com sucesso!")
            return
            
    print("Aluno não encontrado.")

def remover_aluno():
    """
    Função para remover um aluno, buscando pela matrícula.
    """
    print("\n--- Remover Aluno ---")
    matricula = input("Digite a matrícula do aluno a ser removido: ")
    
    aluno_encontrado = None
    for aluno in alunos:
        if aluno["matricula"] == matricula:
            aluno_encontrado = aluno
            break
            
    if aluno_encontrado:
        alunos.remove(aluno_encontrado)
        print(f"Aluno com matrícula {matricula} removido com sucesso!")
    else:
        print("Aluno não encontrado.")

def main():
    """
    Função principal que exibe o menu e interage com o usuário.
    """
    while True:
        print("\n=== Menu de Opções ===")
        print("1. Cadastrar Aluno")
        print("2. Listar Alunos")
        print("3. Atualizar Aluno")
        print("4. Remover Aluno")
        print("5. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            cadastrar_aluno()
        elif opcao == '2':
            listar_alunos()
        elif opcao == '3':
            atualizar_aluno()
        elif opcao == '4':
            remover_aluno()
        elif opcao == '5':
            print("Saindo do programa...")
            break
        else:
            print("Opção inválida! Por favor, escolha uma opção entre 1 e 5.")

if __name__ == "__main__":
    main()