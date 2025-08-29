#importar as bibliotecas necessárias
import pandas as pd
import smtplib
import email.message

#impostar a tabela
tabela = pd.read_excel('Vendas.xlsx')

#visualizar a base de dados
pd.set_option('display.max_columns', None)  # Exibir todas as colunas

#faturamento por loja
Faturamento = tabela[['ID Loja','Valor Final']].groupby('ID Loja').sum()
print(Faturamento)
print('=='*50)

#Quantidade de produtos vendidos por loja
Vendas = tabela[['ID Loja','Quantidade']].groupby('ID Loja').sum()
print(Vendas)
print('=='*50)

#Ticket médio por loja
Ticket_Medio= (Faturamento['Valor Final']/Vendas['Quantidade']).to_frame()
Ticket_Medio.columns = ['Ticket Medio']
print(Ticket_Medio)
print('=='*50)

#Enviando um email pelo Gmail

def enviar_email():  
    corpo_email = f"""
    <p>Parágrafo1</p>
    <p>Parágrafo2</p>
    <p>{Ticket_Medio.to_html(formatters={'Ticket Medio': 'R${:,.2f}'.format})}</p>
    <p>{Vendas.to_html()}</p>
    <p>{Faturamento.to_html(formatters={'Valor Final': 'R${:,.2f}'.format})}</p>
    """

    msg = email.message.Message()
    msg['Subject'] = "Teste de envio de email"
    msg['From'] = 'luishvieira13@gmail.com'
    msg['To'] = 'luishvieira13@gmail.com'
    msg.add_header('Content-Type', 'text/html')
    msg.set_payload(corpo_email )
    password = 'txtr mhex hgan abuv' 

    s = smtplib.SMTP('smtp.gmail.com: 587')
    s.starttls()
    # Login Credentials for sending the mail
    s.login(msg['From'], password)
    s.sendmail(msg['From'], [msg['To']], msg.as_string().encode('utf-8'))
    print('Email enviado')

enviar_email()
