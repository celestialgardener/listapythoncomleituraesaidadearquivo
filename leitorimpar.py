import os
    #depois fazer um outro programa que le o arquivo gerado e mostra apenas os numeros impares com um procedimento de leitura e uma função 
    # que retorna o numero se for impar e -1 se for par. -1 nao deve ser impresso no console
def impar(n):
    if n % 2 != 0:
        return n
    if n % 2 == 0:
        return -1


def main():
    dir = '/temp/fibo/'
    arq = 'fibbo.txt'
    saida = 'fibbo_impares.txt'

    cm_arq = os.path.join(dir, arq)
    cm_saida = os.path.join(dir, saida)

    if not os.path.exists(cm_arq):
        print("Arquivo de entrada não existe.")
        return

    with open(cm_arq, 'r') as f_in, open(cm_saida, 'w') as f:
        for line in f_in:
            line = line.strip().replace('-', '').strip()
            if line.isdigit():
                num = int(line)

                if impar(num) != -1:
                    f.write(f"{num}\n") #pelo visto esse (f"{num}\n") funfa melhor com o f.wrte
                else:
                    f.write('')

    print("feito")

if __name__ == "__main__":
    main()