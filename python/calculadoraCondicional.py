print("============================")
print("     Mi calculadora")
print("============================")

while True:
   print("")
   print("Que operación deseas realizar")
   print("1.sumar")
   print("2.resta")
   print("3.multiplicacion")
   print("4.division")
   print("5.potencia")
   print("6.radicacion")
   print("--------------------")
   opcion = input("elige una opcion: ")

   if  opcion == "1" :
      num1 = input ("Ingresa el primer numero:")
      num1 = int("num1")
      num2 = input ("Ingresa el segundo numero;")
      num2 = int("num2")
      print("El resultado de la suma es :", num1 + num2 )

   elif opcion == "2":
      num1 = input ("Ingresa el primer numero")
      num1 = int("num1")
      num2 = input ("Ingresa el segundo numero")
      num2 = int("num2")
      print ("El resultado de la resta es :" , num1-num2 )

   elif opcion == "3":
      num1 = input ("Ingresa el primer numero:")
      num1 = int("num1")
      num2 = input ("Ingresa el segundo numero :")
      num2 = int ("num2")
      print ("El resultado de la multiplicacion:", num1*num2 )

   elif opcion == "4":
         num1 = input ("Ingresa el primer numero:")
         num1 = int("num1")
         num2 = input ("Ingresa el segundo numero :")
         num2 = int ("num2")
         print ("El resultado de la division :", num1/num2 )

   elif opcion == "5":
         num1 = input ("Ingresa el primer numero:")
         num1 = int("num1")
         num2 = input ("Ingresa el segundo numero :")
         num2 = int ("num2")
         print ("El resultado de la potencia :" , num1**num2 )

   elif opcion == "6":
         num1 = input ("Ingresa el primer numero:")
         num1 = int("num1")
         num2 = input ("Ingresa el segundo numero :")
         num2 = int ("num2")
         print ("El resultado de la radicacion:" , num1**(1/num2) )

   else:
       print("opcion incorrecta . Intenta nuevamente.")

print("==========================")
print("   ¡HASTA PRONTO!")
print("==========================")
