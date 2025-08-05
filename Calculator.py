while True:
 print("CACULATOR")
 print("0 : SOMA")
 print("1 : SUBTRAÇÃO")
 print("2 : MULTIPLICAÇÃO")
 print("3 : DIVISÃO")
 print("4 : EXPONENCIAÇÃO")
 print("=======================")

 op = int(input("Digite qual operação você deseja realizar? "))
 x1 = float(input("Digite um número: "))
 x2 = float(input("Digite outro número: "))
 
 if op == 0: 
         print(f"{x1} + {x2} = {x1 + x2}")
         print("=======================")
     
 elif op == 1: 
         print(f"{x1} - {x2} = {x1 - x2}")
         print("=======================")

 elif op == 2: 
         print(f"{x1} * {x2} = {x1 * x2}")
         print("=======================")

 elif op == 3: 
         if x2 == 0:
          print("Operação inválida!")
         else:
          print(f"{x1} / {x2} = {x1 / x2}")
          print("=======================")

 elif op == 4: 
         print(f"{x1} ** {x2} = {x1 ** x2}")
         print("=======================")
 k = int(input("Deseja continuar? 0 = Não // 1 = Sim "))         

 if k == 0:
  break

print("Calculadora encerrada.")

