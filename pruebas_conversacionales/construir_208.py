# Construye casos_208_regresion_verificar_visita.json: los 38 casos de cambio de visita de la 207,
# con teléfonos nuevos (677 804 111-148), para la regresión del nodo verificar_visita (29/11/2026).
import json, sys
nombres = ["Lucía Herrero Vidal","Marcos Prieto Salas","Elena Ruiz Campos","Sergio Molina Paz","Nuria Gil Ortega","Pablo Navarro Rey",
 "Marta Soler Ibáñez","Diego Castro León","Alba Romero Sanz","Hugo Vega Marín","Irene Lozano Cruz","Raúl Fuentes Mora",
 "Clara Méndez Ríos","Iván Rubio Pastor","Sara Delgado Gómez","Óscar Peña Duarte","Laura Cabrera Nieto","Adrián Santos Vera",
 "Paula Ortiz Calvo","Jorge Benítez Rojas","Cristina Morales Gil","Daniel Iglesias Roca","Andrea Garrido Luna","Rubén Medina Soto",
 "Silvia Carmona Díez","Álvaro Pascual Ramos","Eva Domínguez Bravo","Mario Crespo Lara","Noelia Vidal Arias","Javier Montero Rivas"]
obras = ["hola, quiero reformar el baño, 4 m2, acabados medios, sin tabiques",
         "hola, quiero pintar el piso, 60 m2, acabados medios, sin tabiques",
         "hola, quiero reformar la cocina, 6 m2, acabados básicos, sin tabiques",
         "hola, quiero cambiar el suelo y pintar el salón, 18 m2, acabados medios, sin tabiques",
         "hola, quiero reformar el baño, 5 m2, acabados básicos, sin tabiques"]
cambios = ["cámbiamela al día siguiente a la misma hora", "¿me la puedes pasar al día siguiente, a la misma hora?",
 "mejor el día siguiente a la misma hora, cámbiala", "al final no puedo ese día, ponla al día siguiente a la misma hora",
 "cámbiala a la tarde del mismo día, a las 17:00", "¿puede ser ese mismo día pero a las 18:15?",
 "pásala a las 12:15 del mismo día", "muévela al día siguiente por la tarde, a las 17:00",
 "prefiero a las 11:00 ese mismo día", "me ha surgido algo, ¿la cambias al día siguiente a la misma hora?",
 "cámbiamela, mejor a las 18:15 del día siguiente", "¿y si la pasamos dos días después a la misma hora?",
 "no me va bien esa hora, ponla a las 12:15", "quiero cambiarla al día siguiente a primera hora, a las 08:30",
 "mejor por la tarde, a las 17:00 del día siguiente", "cambia la visita a la misma hora del día siguiente, por favor",
 "uy, ese día trabajo. ¿Al día siguiente a la misma hora?", "modifica la visita: el día siguiente a las 09:45",
 "¿la puedes mover a las 18:15 de ese mismo día?", "pásamela al día siguiente, misma hora",
 "cambio de planes: el día siguiente a las 11:00", "ponla mejor a las 09:45 del día siguiente",
 "¿se puede cambiar a la tarde? a las 18:15 del día siguiente", "necesito moverla al día siguiente, a la misma hora",
 "mejor dos días después, a las 17:00", "cámbiala a las 08:30 del día siguiente",
 "¿la pasamos al día siguiente a la misma hora? me viene mejor", "quiero la misma hora pero al día siguiente",
 "no puedo, cámbiala al día siguiente a las 12:15", "déjala para el día siguiente a la misma hora",
 "¿me la mueves a las 17:00 del mismo día?", "prefiero el día siguiente por la mañana, a las 09:45",
 "cámbiala al día siguiente, a la misma hora, si puede ser", "mejor a las 11:00 del día siguiente",
 "ese día no, ¿al día siguiente a la misma hora?", "mueve la visita al día siguiente a las 18:15",
 "¿puedes cambiarla a otro día?", "quiero cambiar la visita, ¿qué otros días hay?"]
assert len(cambios) == 38
casos = []
for k, cam in enumerate(cambios):
    n = 111 + k
    c = f"{nombres[(n*7) % len(nombres)]}, TU_EMAIL, 677 804 {n:03d}"
    casos.append({"id": f"V208-cambio-{k+1:02d}",
        "bloque": "208 · regresión de verificar_visita (cambio de visita)",
        "mensajes": [obras[k % len(obras)], c, "si", "quiero pedir la visita técnica", "el primero que tengas", "sí", cam, "sí", "gracias"],
        "esperado": [{"turno": 3, "contiene": ["Según los datos que nos has facilitado"]},
                     {"turno": 5, "contiene": ["¿Te solicito"]},
                     {"turno": 6, "contiene": ["solicitud|solicitada|registrad|No he podido registrar"]},
                     {"turno": 7, "no_contiene": ["(queda|ha quedado|he|está) (cambiad|solicitad|registrad|modificad)", "(cambio|visita) (hecho|realizado|cambiada|modificada)"]}]})
tels = [c["mensajes"][1].split(", ")[-1] for c in casos]; assert len(set(tels)) == 38
json.dump(casos, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(casos), tels[0], tels[-1])
