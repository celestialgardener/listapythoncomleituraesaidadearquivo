#receba um numero inteiro e calcule a sua serie de fibonacci
#ela é n + (n -1) 1,1,2,3,5,8...
import os
def cria():
     dir='/temp/fibo/'
     if not os.path.exists(dir): 
          os.makedirs(dir) 
     os.chmod(dir,0o744)

numero:int=0

def main():
    i:int=0
    depois:int=1
    antes:int=0
    proximo:int=1
    cria()
    numero=int(input('ate qual numero voce quer que a sequancia va?'))
    if numero == 2 :
        print('0')
        print('1')
    if numero == 1 :
        print('0')
    if numero >2:
        print('0')
        print('1')
        while i <= numero:
            atual = (antes+depois)
            print(atual)
            antes = depois
            depois = atual
            dir:str='/temp/fibo/'
            arq:str=''
            texto = str(atual)
            arq='fibbo.txt'
            if not os.path.isdir(dir):
                    print('esse caminho nao existe mas como o codigo ta todo certo ele deve existir')
            cm_arq = os.path.join(dir,arq)
            modo = 'a'  #TEM QUE SER APPEND SENAO ELE SO MOSTRA O ULTIMO NUMERO!!!!!!!!!!!!!!!!!!!!!!!!!!
            with open(cm_arq, modo) as f:
                linha = f" - {texto}\n"
                f.write(linha)
                file:str=''
                tipo:str=''
                enc:str=''
                i +=1
    

if __name__ == "__main__":
    main()


    #depois fazer um outro programa que le o arquivo gerado e mostra apenas os numeros impares com um procedimento de leitura e uma função que retorna o numero se for par e -1 se for impar. -1 nao deve ser impresso no