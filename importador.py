import mysql.connector
import csv

def coletarDados(arquivo):    
    contatosArray = []

    with open(arquivo, 'r', encoding='utf-8') as contatos: 
        leitor_csv = csv.reader(contatos)
        for linha in leitor_csv: 
            if linha:  
                contatosArray.append(linha)

    return contatosArray           


def adicionarMySQL(database, dadosCSV):
    mycursor = database.cursor()
    sucesso, falha = 0,0

    for i in dadosCSV:
        try:
            sql = "INSERT IGNORE INTO contatos (NomeCompleto, Endereco, Numero, EMAIL) VALUES (%s, %s, %s, %s)"
            val = (i[0], i[1], i[2], i[3])
            mycursor.execute(sql, val)

            if mycursor.rowcount == 0:
                falha += 1
            else:
                sucesso += 1
        except Exception as e:
            print(f"Erro ao inserir linha {i}: {e}")
            falha += 1

    database.commit()
    print(f"Inseridos com sucesso: {sucesso}")
    print(f"Erros/Ignorados: {falha}")



def main(): 
    mydb = mysql.connector.connect(
        host = "seuHost",
        user = "seuUser",
        password = "suaSenha",
        database = "seuBancoDeDados"
    )

    adicionarMySQL(mydb, coletarDados('contatos.csv'))

if __name__ == "__main__":
    main()

    