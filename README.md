# Python y bases de datos | Luis Enrique Meran Mora

Proyectos de programación, diseño relacional y automatización con datos ficticios.

[Python](python/) · [SQL](sql/) · [Portafolio IRONSHARK](https://github.com/LuisMeran/ironshark-soc)

## 01 · Inventario de parches

¿Qué equipos tienen actualizaciones críticas pendientes? Este ejemplo importa un inventario ficticio en SQLite y genera una lista de revisión. Funciona localmente y no modifica los equipos.

| Equipo | Pendientes | Críticos |
| --- | ---: | ---: |
| LAB-01 | 2 | 1 |
| LAB-02 | 1 | 0 |
| LAB-03 | 0 | 0 |

**LAB-01** es la primera prioridad. LAB-03 permanece en el informe para distinguir un equipo actualizado de uno sin inventario.

### Ejecutar desde la raíz del repositorio

Con Python 3.10 o posterior y su biblioteca estándar, ejecuta lo siguiente.

```bash
python3 python/inventario.py
python3 -m unittest discover -s python -v
```

### Cómo funciona

1. [El esquema](sql/modelo.sql) relaciona equipos y parches mediante una tabla de estados. Cada combinación de equipo y parche es única.
2. [El importador](python/inventario.py) lee el [CSV](python/datos.csv) dentro de una transacción. Repetir la carga conserva el número de registros. Si cambia el estado, prevalece la última fila. Omitir una fila no la elimina.
3. [La consulta](sql/informe.sql) agrupa por equipo y ordena por parches críticos pendientes y luego por pendientes totales.

La base se crea en memoria. Para experimentar, cambia el estado de P01 en LAB-01 a aplicado y vuelve a ejecutar el programa. El equipo tendrá un pendiente y cero críticos.

[Pruebas automatizadas](python/test_inventario.py) · [LinkedIn](https://www.linkedin.com/in/luis-enrique-meran/)
