# Importar a biblioteca 'os', que permite interagir com o sistema operacional
import os

# Loop para permitir tentar novamente
continuar = True

while continuar:
    # Perguntar o nome da pasta
    nome_pasta = input("Digite o nome da pasta que deseja criar: ").strip().lower()
    
    # Validar se o nome não está vazio
    if not nome_pasta:
        print("❌ O nome da pasta não pode estar vazio!")
        tentar_novamente = input("Deseja tentar novamente? (S/N): ").strip().lower()
        if tentar_novamente != 's':
            continuar = False
        continue
    
    # Verificar se a pasta já existe
    if os.path.exists(nome_pasta):
        print(f"⚠️  Essa pasta já existe!")
    else:
        # Criar a pasta
        os.makedirs(nome_pasta, exist_ok=True)
        print(f"✅ Pasta '{nome_pasta}' criada com sucesso!")
    
    # Perguntar se deseja tentar novamente
    tentar_novamente = input("\nDeseja criar outra pasta? (S/N): ").strip().lower()
    if tentar_novamente != 's':
        continuar = False

print("Programa de criação de pastas completado!")

# Criar um arquivo dentro da pasta
os.path.join(nome_pasta, "teste.txt")

with open(os.path.join(nome_pasta, "teste.txt"), 'w', encoding="utf-8") as arquivo:
    arquivo.write("Arquivo criado com sucesso! Salve professor!")
