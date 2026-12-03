def ler_registros():
    registros = []
    arq = open("locacoes.txt", "r", encoding="utf-8")
    for linha in arq:
        linha = linha.strip()
        if ";" in linha:
            partes = linha.split(";")
            if len(partes) == 2:
                try:
                    dias = int(partes[0])
                    categoria = partes[1]
                    registros.append((dias, categoria))
                except ValueError:
                    continue
    arq.close()
    return registros


def cadastrar_locacao():
    while True:
        try:
            dias = int(input("Quantidade de dias (1 a 30): "))
            if 1 <= dias <= 30:
                break
            print("Erro: Os dias devem estar entre 1 e 30.")
        except ValueError:
            print("Erro: Digite um número inteiro válido.")

    categorias = {
        1: "Econômico",
        2: "Intermediário",
        3: "SUV",
        4: "Luxo"
    }

    while True:
        print("\nCategoria do veículo:")
        print("1. Econômico")
        print("2. Intermediário")
        print("3. SUV")
        print("4. Luxo")
        try:
            opcao = int(input("Escolha: "))
            if opcao in categorias:
                categoria_escolhida = categorias[opcao]
                break
            print("Erro: Escolha uma opção entre 1 e 4.")
        except ValueError:
            print("Erro: Digite o número da categoria.")

    arq = open("locacoes.txt", "a", encoding="utf-8")
    arq.write(f"{dias};{categoria_escolhida}\n")
    arq.close()
    print("Locação registrada com sucesso!")


def listar_locacoes():
    try:
        registros = ler_registros()
    except FileNotFoundError:
        print("\nNenhuma locação cadastrada.")
        return

    if len(registros) == 0:
        print("\nNenhuma locação cadastrada.")
        return

    print("\n===== LOCAÇÕES CADASTRADAS =====")
    contador = 1
    for dias, categoria in registros:
        print(f"Locação {contador} - Dias: {dias} - Categoria: {categoria}")
        contador += 1


def consultar_estatisticas():
    try:
        registros = ler_registros()
    except FileNotFoundError:
        print("\nNenhuma locação cadastrada.")
        return

    if len(registros) == 0:
        print("\nNenhuma locação cadastrada.")
        return

    total = len(registros)
    contagem = {"Econômico": 0, "Intermediário": 0, "SUV": 0, "Luxo": 0}
    
    maior_dias, maior_cat = registros[0]
    menor_dias, menor_cat = registros[0]

    for dias, categoria in registros:
        if categoria in contagem:
            contagem[categoria] += 1
        
        if dias > maior_dias:
            maior_dias, maior_cat = dias, categoria
            
        if dias < menor_dias:
            menor_dias, menor_cat = dias, categoria

    print("\n===== ESTATÍSTICAS =====")
    print(f"Total de locações: {total}")
    print(f"Econômico: {contagem['Econômico']}")
    print(f"Intermediário: {contagem['Intermediário']}")
    print(f"SUV: {contagem['SUV']}")
    print(f"Luxo: {contagem['Luxo']}")
    
    print("Locação mais longa:")
    print(f"Dias: {maior_dias} {'dia' if maior_dias == 1 else 'dias'}")
    print(f"Categoria: {maior_cat}")
    
    print("Locação mais curta:")
    print(f"Dias: {menor_dias} {'dia' if menor_dias == 1 else 'dias'}")
    print(f"Categoria: {menor_cat}")


def menu():
    while True:
        print("\n===== SISTEMA DE LOCAÇÕES DA LOCADORA =====")
        print("1. Cadastrar locação")
        print("2. Listar locações")
        print("3. Consultar estatísticas")
        print("4. Sair")
        try:
            opcao = int(input("Escolha uma opção: "))
            if opcao == 1:
                cadastrar_locacao()
            elif opcao == 2:
                listar_locacoes()
            elif opcao == 3:
                consultar_estatisticas()
            elif opcao == 4:
                print("Encerrando o sistema...")
                break
            else:
                print("Erro: Opção inválida. Digite de 1 a 4.")
        except ValueError:
            print("Erro: Digite apenas números.")


menu()
