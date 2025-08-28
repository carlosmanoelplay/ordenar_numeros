import os

def ordenarNumeros(arquivoEntrada, arquivoSaida):
   try:
    with  open(arquivoEntrada) as f:
      conteudo = f.read()
      # converter os numeros
      numeros = [int(x) for x in conteudo.split()]


      numeros.sort()

        # salvar
      with open(arquivoSaida, 'w') as f_saida:
         f_saida.write(' '.join(map(str, numeros)) + '\n')

         print("arquivos salvos com sucesso")

   except Exception as e:
          print("erro ", e)


ordenarNumeros('numeros_500.txt', 'numeros_500_ordenados.txt')
ordenarNumeros('numeros_5000.txt', 'numeros_5000_ordenados.txt')