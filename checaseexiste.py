#Receba um número. Calcule e mostre os resultados da tabuada desse número.
import os

def mult(valor,contador):
    while  contador<=10 :
        res = valor*contador
        print(valor,"X",contador,"=",res)
        contador+=1
        grava(contador,res)
       

valor:int=0
dir:str=''
arq:str=''
arq:str=''

def cria():
     global dir
     dir='/tmp/exercicios/'
     if not os.path.exists(dir):
          os.makedirs(dir)
     os.chmod(dir,0o744)
     caminho_arq = os.path.join(dir, 'ex34.txt')
     if os.path.exists(caminho_arq):
          os.remove(caminho_arq)
     


def grava(contador,res):
     global arq
     global dir
     arq='ex34.txt'
     if not os.path.isdir(dir):
          print('caminho nao existe')
     caminho_arq = os.path.join(dir,arq)
     modo = 'w' if contador == 0 else 'a'
     with open(caminho_arq, modo) as f:
        linha = f"{res}\n"
        f.write(linha)
     file:str=''
     tipo:str=''
     enc:str=''

def main():
        
        global dir
        global valor 
        contador:int=1
        result:int=0
        cria()

        valor =int(input('insira um valor de um a dez'))
        if valor >=1 and valor <= 10:
            mult(valor,contador)
        else:
             print('valor nao esta entre 1 e dez')


if __name__ == "__main__":
    main()