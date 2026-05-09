cal1 = float(input("Ingresa la calificación del primer parcial: "))
cal2 = float(input("Ingresa la calificación del segundo parcial: "))
promedio = (cal1 + cal2 ) / 2
if cal1 < 8 or cal2 < 8:
    print("Reprobaste. Te vas a ORDINARIO.")
    
    opcion = int(input("¿Aprobaste el ordinario? (si=Si, no=No): "))
    
    if opcion == 2:
        print("Te vas a EXTRA.")
        
        opcion = int(input("¿Aprobaste el extra? (si=Si, no=No): "))
        
        if opcion == 2:
            print("Te vas a TITULO.")
            
            opcion = int(input("¿Aprobaste el titulo? (si=Si, no=No): "))
            
            if opcion == 2:
                print("Has sido dado de BAJA.")
            else:
                print("Aprobaste en TITULO.")
        else:
            print("Aprobaste en EXTRA.")
    else:
        print("Aprobaste en ORDINARIO.")
else:
    print("Aprobaste todas las materias con buen promedio.")