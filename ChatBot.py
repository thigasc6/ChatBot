import time
import random

#Mensagem de Bem vindo e Opções de resposta do cliente

print('Olá!, Tudo bem?, Bem vindo ao canal de CHAT de assistencia para sua INTERNET. Sobre o que você gostaria de falar hoje?')

# ======================================================================== VARIAVEIS QUE SERÃO UTILIZADAS NO IF ========================================================================

lista = ['1','2','3']
lista_planos = ['1','2','3']
opçoessim_nao = ['1','2']

# 0.0 ======================================================================== SELEÇÃO DE OPÇÃO ========================================================================

while True:

    while True:

        opçoes = input('1 - Deseja consultar o estado da sua internet?\n2 - Contratar outro plano?\n3 - Realizar agendamento de uma visita tecnica ?\n>> ').strip()
        if opçoes not in lista:
            print('Opção inválida!')

        else:
            break

#1.1 ======================================================================== Opção 1 TESTE DE INTERNET ========================================================================

    if opçoes == '1':
        print('Perfeito! Primeiro vamos verificar o estado da sua internet', end='', flush=True)

        for _ in range(4):
            time.sleep(0.5)
            print('.', end='', flush=True)

        status = ['Exelente', 'Boa', 'Mediana', 'Ruim']
        internet_status = random.choice(status)

        print(f'\nConcluído!, a sua internet esta {internet_status}')

#1.2 ======================================================================== Opção 1 SE ACASO cair MEDIANA e RUIM o teste de internet ========================================================================

        if internet_status in ['Mediana', 'Ruim']:
            print('Sua internet não está dentro dos conformes vamos reniciar o seu modem agora!\nUm momento', end='', flush=True)
            contador2 = 0

            while True:
                print('\rUm momento    ', end='')
                time.sleep(0.3)
                print('\rUm momento', end='', flush=True)
                for _ in range(4):
                    time.sleep(0.5)
                    print('.', end='', flush=True)
                    contador2 += 1

                if contador2 >= 8:
                    break

            time.sleep(0.5)

            while True:
                pergunta1 = input('Sua internet esta dentro dos conformes, te ajudo com mais alguma coisa?\n1-Sim ou 2-Não\n>> ').strip()

                if pergunta1 not in opçoessim_nao:
                    print('Não entendi pode digitar novamente?')  

                else:
                    break

            if pergunta1 == '2':
                print('Foi um prazer te antender, tenha um otimo dia!')

                break

        if internet_status in ['Exelente', 'Boa']:

            while True:
                pergunta1 = input('Sua internet esta dentro dos conformes, te ajudo com mais alguma coisa?\n1-Sim ou 2-Não\n>> ').strip()

                if pergunta1 not in opçoessim_nao:
                    print('Não entendi pode digitar novamente?')
                else:
                    break

            if pergunta1 == '2':
                print('Foi um prazer te antender, tenha um otimo dia!')
                break

#2.1 ======================================================================== OPÇÃO 2 CONTRATAR OUTRO PLANO ========================================================================

    if opçoes == '2':
        print('Exelente, so um momento que irei verificar o melhor plano para a sua região.\nVerificando', end='', flush=True)

        for _ in range(4):
            time.sleep(0.5)
            print('.', end='', flush=True)
        print()

        planos_disponiveis = ['1GB','700MB','500MB']
        preços_planos = ['160,00','110,00','85,00']
        
        while True:
            randplanos = random.choice(planos_disponiveis)
            randpreços = random.choice(preços_planos)

            while True:

                pergunta2 = input(f'Maravilha, plano disponivel na sua região é {randplanos} no valor de {randpreços}, deseja continuar com esse plano ?\n1- Sim ou 2-Não\n>> ').strip()
                
                if pergunta2 in opçoessim_nao:
                    break
                else:
                    print('Desculpa, não entendi, digite novamente')

            if pergunta2 == '1':
                print(f'Perfeito, o plano selecionado ira ser efetivado daqui alguns dias')
                break
            
        while True:
            saida1 = input('Posso te ajudar com mais alguma coisa ?\n1-Sim ou 2-Não\n>> ').strip()
            if saida1 not in opçoessim_nao:
                print('Desculpa, não entendi, digite novamente')
            else:
                break   

        if saida1 == '2':
            print('Foi um prazer te antender, tenha um otimo dia!')
            break
       

#3.1 ======================================================================== OPÇÃO 3 AGENDAMENTO TECNICO ========================================================================

    if opçoes == '3':
        print('Ah sim, entao você deseja um agendamento tecnico, irei verificar qual dia esta diponivel e o horario.\nUm momento', end='', flush=True)

        for _ in range(4):
            time.sleep(0.5)
            print('.', end='', flush=True)
        print()
            
        dias_disponiveis = ['Segunda-Feira','Terça-Feira','Quarta-feira', 'Quinta-Feira', 'Sexta-feira', 'Sábado']
        horarios_planos = ['9:00 AM','13:00 PM','18:00 PM']
    
        while True:
            dias_de_agendendamento_disponiveis = random.choice(dias_disponiveis)
            horarios_de_agendendamento_disponiveis = random.choice(horarios_planos)
        
            while True:

                pergunta3 = input(f'Para agendamento tecnico, tenho este dia disponivel: {dias_de_agendendamento_disponiveis} as {horarios_de_agendendamento_disponiveis}, deseja continuar este agendamento ?\n1- Sim ou 2-Não\n>> ').strip()
                
                if pergunta3 in opçoessim_nao:
                    break
                else:
                    print('Desculpa, não entendi, digite novamente')

            if pergunta3 == '1':
                print(f'Perfeito, o agendamento esta marcado, agora  é so esperar a sua visita!')
                break
            
        while True:
            saida2 = input('Posso te ajudar com mais alguma coisa ?\n1-Sim ou 2-Não\n>> ').strip()
            if saida2 not in opçoessim_nao:
                print('Desculpa, não entendi, digite novamente')
            else:
                break

        if saida2 == '2':
            print('Foi um prazer te antender, tenha um otimo dia!')
            break       