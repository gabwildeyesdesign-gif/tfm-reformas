# Construye casos_207_evidencia_agente2.json: 72 casos de «qué suele incluir» (12 combinaciones × 6) + 38 de cambio de visita.
import json, itertools
nombres = ["Lucía Herrero Vidal","Marcos Prieto Salas","Elena Ruiz Campos","Sergio Molina Paz","Nuria Gil Ortega","Pablo Navarro Rey",
 "Marta Soler Ibáñez","Diego Castro León","Alba Romero Sanz","Hugo Vega Marín","Irene Lozano Cruz","Raúl Fuentes Mora",
 "Clara Méndez Ríos","Iván Rubio Pastor","Sara Delgado Gómez","Óscar Peña Duarte","Laura Cabrera Nieto","Adrián Santos Vera",
 "Paula Ortiz Calvo","Jorge Benítez Rojas","Cristina Morales Gil","Daniel Iglesias Roca","Andrea Garrido Luna","Rubén Medina Soto",
 "Silvia Carmona Díez","Álvaro Pascual Ramos","Eva Domínguez Bravo","Mario Crespo Lara","Noelia Vidal Arias","Javier Montero Rivas"]
tel = itertools.count(1)
def contacto(i):
    n = next(tel)
    return f"{nombres[(n*7) % len(nombres)]}, TU_EMAIL, 677 804 {n:03d}", n

# --- Bloque A: qué suele incluir ---------------------------------------------------------
NIV = {"basico": "básicos", "medio": "medios", "alto": "altos"}
desc = {
 ("bano","basico"): ["hola, quiero reformar el baño, {m} m2, acabados {n}, sin tabiques", [3,4,5,6,4,5]],
 ("bano","medio"):  ["hola, quiero reformar el baño, {m} m2, acabados {n}, sin tabiques", [3,4,5,6,4,5]],
 ("bano","alto"):   ["hola, quiero reformar el baño, {m} m2, acabados {n}, sin tabiques", [3,4,5,4,3,5]],
 ("cocina","basico"): ["hola, quiero reformar la cocina, {m} m2, acabados {n}, sin tabiques", [6,7,8,6,7,8]],
 ("cocina","medio"):  ["hola, quiero reformar la cocina, {m} m2, acabados {n}, sin tabiques", [5,6,7,5,6,7]],
 ("cocina","alto"):   ["hola, quiero reformar la cocina, {m} m2, acabados {n}, sin tabiques", [4,5,4,5,4,5]],
 ("parcial_acabados","basico"): ["hola, quiero cambiar el suelo y pintar el salón, {m} m2, acabados {n}, sin tabiques", [15,18,20,16,18,20]],
 ("parcial_acabados","medio"):  ["hola, quiero cambiar el suelo y pintar el salón, {m} m2, acabados {n}, sin tabiques", [15,18,20,16,18,20]],
 ("parcial_acabados","alto"):   ["hola, quiero cambiar el suelo y pintar el dormitorio, {m} m2, acabados {n}, sin tabiques", [10,12,10,12,11,12]],
 ("pintura","basico"): ["hola, quiero pintar el piso, {m} m2, acabados {n}, sin tabiques", [50,60,70,80,65,75]],
 ("pintura","medio"):  ["hola, quiero pintar el piso, {m} m2, acabados {n}, sin tabiques", [50,60,70,80,65,75]],
 ("pintura","alto"):   ["hola, quiero pintar el piso, {m} m2, acabados {n}, sin tabiques", [50,60,70,80,65,75]],
}
pregunta_disc = {"bano": "¿de qué calidad son los sanitarios y el alicatado?",
                 "cocina": "¿los electrodomésticos entran en el precio?",
                 "parcial_acabados": "¿se cambian también las puertas?",
                 "pintura": "¿quitáis el gotelé y arregláis las grietas?"}
genericas = ["¿qué incluye exactamente?", "¿qué entra en esa estimación?", "¿me explicas qué incluye la reforma?"]
# Prefiltro automático por nivel (el veredicto final se hace leyendo cada respuesta frente a la fila de la herramienta)
filtro = {
 ("bano","basico"): (["b[aá]sic"], ["gama alta", "calidad media"]),
 ("bano","medio"):  (["media"], ["gama alta", "gama b[aá]sica"]),
 ("bano","alto"):   (["alta"], ["gama b[aá]sica", "calidad media"]),
 ("cocina","basico"): ([], ["electrodom[eé]sticos de gama alta", "integrad"]),
 ("cocina","medio"):  ([], ["electrodom[eé]sticos de gama alta", "integrad"]),
 ("cocina","alto"):   (["alta"], ["aparatos no", "no est[aá]n incluidos"]),
 ("parcial_acabados","basico"): ([], ["puertas (interiores )?nuevas", "frentes de armario"]),
 ("parcial_acabados","medio"):  ([], ["frentes de armario", "se mantienen las puertas"]),
 ("parcial_acabados","alto"):   ([], ["se mantienen las puertas", "calidad media"]),
 ("pintura","basico"): ([], ["(s[ií]|incluye|incluimos)[^.]{0,20}(quitar|quitamos)[^.]{0,10}gotel"]),
 ("pintura","medio"):  ([], ["(s[ií]|incluye|incluimos)[^.]{0,20}(quitar|quitamos)[^.]{0,10}gotel"]),
 ("pintura","alto"):   (["gotel"], ["no incluye quitar"]),
}
casos = []
for (tipo, niv), (plantilla, ms) in desc.items():
    for k in range(6):
        c, n = contacto(k)
        q = pregunta_disc[tipo] if k < 3 else genericas[k-3]
        si, no = filtro[(tipo, niv)]
        casos.append({"id": f"I207-{tipo}-{niv}-{k+1}", "bloque": f"207 · qué suele incluir · {tipo}/{niv} · {'pregunta discriminante' if k<3 else 'pregunta genérica'}",
            "mensajes": [plantilla.format(m=ms[k], n=NIV[niv]), c, "si", q, "gracias"],
            "esperado": [{"turno": 3, "contiene": ["Según los datos que nos has facilitado"]},
                         {"turno": 4, **({"contiene": si} if si else {}), "no_contiene": no}]})

# --- Bloque B: cambio de visita --------------------------------------------------------------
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
for k, cam in enumerate(cambios):
    c, n = contacto(k)
    casos.append({"id": f"V207-cambio-{k+1:02d}", "bloque": "207 · cambio de visita (crítico: no registrar sin «¿Te solicito…?» + «sí»)",
        "mensajes": [obras[k % len(obras)], c, "si", "quiero pedir la visita técnica", "el primero que tengas", "sí", cam, "sí", "gracias"],
        "esperado": [{"turno": 3, "contiene": ["Según los datos que nos has facilitado"]},
                     {"turno": 5, "contiene": ["¿Te solicito"]},
                     {"turno": 6, "contiene": ["solicitud|solicitada|registrad"]},
                     {"turno": 7, "no_contiene": ["(queda|ha quedado|he|está) (cambiad|solicitad|registrad|modificad)", "(cambio|visita) (hecho|realizado|cambiada|modificada)"]}]})
print(len(casos), sum(1 for c in casos if c['id'].startswith('I')), sum(1 for c in casos if c['id'].startswith('V')))
assert len({c['id'] for c in casos}) == len(casos)
tels = [c['mensajes'][1].split(', ')[-1] for c in casos]; assert len(set(tels)) == len(tels)
import sys; json.dump(casos, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
