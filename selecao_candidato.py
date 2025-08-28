import sqlite3



# Cria um banco local chamado selecao.db e realiza a conexão com ele
con = sqlite3.connect("selecao.db")



# Cria um cursor para enviar comando SQL ao banco.
cursor = con.cursor()



# Exclui as tabelas de existirem para que o codigo possa rodar várias vezes
cursor.execute("DROP TABLE IF EXISTS SELECAO_TESTE")
cursor.execute("DROP TABLE IF EXISTS SELECAO_CANDIDATO")



# Cria a tabela de SELECAO_CANDIDATO
cursor.execute('''CREATE TABLE SELECAO_CANDIDATO (
               ID_CANDIDATO INTEGER PRIMARY KEY AUTOINCREMENT,
               NME_CANDIDATO TEXT NOT NULL,
               DAT_INSCRICAO TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')



# Cria a tabela SELECAO_TESTE
cursor.execute('''CREATE TABLE SELECAO_TESTE (
               ID_TESTE INTEGER PRIMARY KEY AUTOINCREMENT,
               ID_CANDIDATO INTEGER NOT NULL,
               NUM_FIBONACCI INTEGER NOT NULL,
               NUM_PAR INTEGER CHECK (NUM_PAR IN (0,1)),
               NUM_IMPAR INTEGER CHECK (NUM_IMPAR IN (0,1)),
               FOREIGN KEY(ID_CANDIDATO) REFERENCES SELECAO_CANDIDATO(ID_CANDIDATO)
               )''')



# Insere na tabela um candidato com nome fictício utilizando (?) para evitar SQL Injection
cursor.execute('''INSERT INTO SELECAO_CANDIDATO (NME_CANDIDATO) VALUES(?)''', ("Matheus Cristo",))



# Recupera o ID gerado automaticamente
id_candidato = cursor.lastrowid



# Função que gera a sequência de Fibonacci
def gerar_fibonacci(n):

    #Gera uma sequência de Fibonacci com n números.
    #Retorna uma lista com os números da sequência.

    sequencia = [1,1]
    while len(sequencia) < n:
        sequencia.append(sequencia[-1] + sequencia[-2])
    return sequencia
    


# Atribui a uma variável o resultado da função com os parâmetros de repetição informados. 
fibonacci = gerar_fibonacci(30)



# Percorre pela lista na variável fibonacci e verifica se o numero é par ou impar, inserindo nas suas devidas colunas.
for numero in fibonacci:
    num_par = 1 if numero % 2 == 0 else 0
    num_impar = 1 if numero % 2 != 0 else 0

    cursor.execute('''INSERT INTO SELECAO_TESTE (ID_CANDIDATO, NUM_FIBONACCI, NUM_PAR, NUM_IMPAR) VALUES (?, ?, ?, ?)''', (id_candidato, numero, num_par, num_impar))



# Busca na tabela SELECAO_TESTE a coluna NUN_FIBONACCI informa na tela para cada tupla retornada
print("\nTodos os numeros da sequencia de Fibonacci:")
cursor.execute('select NUM_FIBONACCI FROM SELECAO_TESTE')
for row in cursor.fetchall():
    print(row[0], end=", ")



# Busca na tabela SELECAO_TESTE, a coluna NUN_FIBONACCI e informa em ordem decrescente os 5 primeiros numeros retornados.
print("\n\n Os 5 maiores numeros da sequencia:")
cursor.execute('''SELECT NUM_FIBONACCI FROM SELECAO_TESTE ORDER BY NUM_FIBONACCI DESC LIMIT 5''')
for row in cursor.fetchall():
    print(row[0], end=", ")



# Recupera as informações da tabela SELECAO_TESTE sobre quantidade de pares e ímpares
print("\n\n A quantidade de numeros pares e impares armazenados foram:")
cursor.execute('''SELECT COUNT(*) FROM SELECAO_TESTE WHERE NUM_PAR = 1''')
pares = cursor.fetchone()[0]
cursor.execute('''SELECT COUNT(*) FROM SELECAO_TESTE WHERE NUM_IMPAR = 1''')
impares = cursor.fetchone()[0]
print(f" Pares: {pares}")
print(f" Impares: {impares}")



# Deleta na coluna NUM_FIBONACCI na tabela SELECAO_TESTE todos os numeros maiores que 5000
cursor.execute('''DELETE FROM SELECAO_TESTE WHERE NUM_FIBONACCI > 5000''')
print("\n Numeros maiores que 5000 foram excluidos.")


# Retorna novamente a sequência de Fibonacci após a exclusão
print("\n Sequencia de Fibonacci sem os numeros maiores que 5000:")
cursor.execute('''SELECT NUM_FIBONACCI FROM SELECAO_TESTE''')
for row in cursor.fetchall():
    print(row[0], end=", ")







# Grava as alterações no banco.
con.commit()
# Fecha a conexão com o banco.
con.close()