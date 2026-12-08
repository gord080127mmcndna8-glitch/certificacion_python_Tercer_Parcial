def crear_perfil(num_control, nombre, semestre, **datos_adicionales):
    return {
        "num_control": num_control,
        "nombre": nombre,
        "semestre": semestre,
        **datos_adicionales
    }



perfil_1 = crear_perfil("25415082210205", "diana abigail", 3)


perfil_2 = crear_perfil("2026002", "Luis Perez", 5, carrera="Sistemas", promedio=9.2)





print("--- Perfil 1 ---")
print("Control:", perfil_1["num_control"], "| Nombre:", perfil_1["nombre"], "| Semestre:", perfil_1["semestre"])



print("\n--- Perfil 2 ---")
print("Control:", perfil_2["num_control"], "| Nombre:", perfil_2["nombre"], "| Semestre:", perfil_2["semestre"], "| Carrera:", perfil_2.get("carrera"))
