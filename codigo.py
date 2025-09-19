#Solicitar la pieza en centimetro
medidas_centimetros = int(input("Favor indicar la medida de la pieza en centimetros: ")) 

#Convertir la medida a pulagadas
medidas_en_pulgadas = medidas_centimetros / 2.54

#Mostrar la medida convertida
print("La medida en pulgadas de la pieza ingresada es ", medidas_en_pulgadas)