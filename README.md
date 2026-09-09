# Portafolio de Proyectos en Python

Repositorio con proyectos independientes desarrollados en Python. Cada carpeta corresponde a un reto orientado a practicar conceptos clave del lenguaje como estructuras de control, funciones, manejo de datos, persistencia en archivos y arquitecturas de software (MVC).

---

## Estructura del repositorio

```
├── Proyecto-1/
│   └── Investigacion-Cientifica-CRUD/
├── Proyecto-2/
│   └── ATM/
│       └── CAJERO/
├── Proyecto-3/
│   └── Gestion-Pedidos-Clientes/
├── Proyecto-4/
│   └── Student-Management/
└── Proyecto-5/
    └── Inventario-Python/
```

---

## Resumen de proyectos

| # | Proyecto | Descripción | Temas principales |
|---|----------|--------------|--------------------|
| 1 | [Investigación Científica CRUD](./Proyecto-1/Investigacion-Cientifica-CRUD) | Sistema de consola para gestionar experimentos científicos: alta, consulta, actualización, informes y eliminación. | Listas, funciones, validaciones, manejo de fechas, generación de archivos |
| 2 | [Cajero Automático (ATM)](./Proyecto-2/ATM) | Simulación de un cajero automático con autenticación por usuario/PIN, depósitos, retiros e historial de movimientos. | Programación modular, diccionarios anidados, control de intentos, UI en consola |
| 3 | [Gestión de Pedidos y Clientes](./Proyecto-3/Gestion-Pedidos-Clientes) | Sistema de pedidos con clientes, productos y órdenes, generación de reportes de ingresos diarios agrupados por cliente. | Arquitectura **MVC**, validaciones de negocio, cálculo de totales |
| 4 | [Student Management](./Proyecto-4/Student-Management) | CRUD de estudiantes con persistencia en archivo **JSON**. | Persistencia de datos, validaciones robustas, separación en capas (models/services) |
| 5 | [Inventario en Python](./Proyecto-5/Inventario-Python) | Sistema de gestión de inventarios desarrollado de forma incremental por ramas (features) semanales. | Git branching, evolución incremental de un proyecto |

---

## Requisitos generales

- **Python 3.8+** (algunos proyectos recomiendan 3.10+)
- No se requieren dependencias externas — todos los proyectos usan únicamente la librería estándar de Python.

Verifica tu versión instalada:

```bash
python3 --version
```

---

## Cómo ejecutar cada proyecto

1. Clona el repositorio:

   ```bash
   git clone <https://github.com/YamitGC/proyectos-python>
   cd proyectos-python
   ```

2. Entra a la carpeta del proyecto que quieras probar, por ejemplo:

   ```bash
   cd Proyecto-3/Gestion-Pedidos-Clientes
   ```

3. Ejecuta el script principal:

   ```bash
   python3 main.py
   ```

4. Sigue las instrucciones del menú interactivo en consola.

Cada proyecto cuenta con su propio `README.md` con detalles específicos de funcionalidades, estructura interna y ejemplos de uso.

---

## Conceptos practicados a lo largo del portafolio

- Estructuras de control (`if`, `while`, `for`)
- Funciones y modularización del código
- Manejo de listas, diccionarios y tuplas
- Validación de datos de entrada
- Persistencia de datos (archivos de texto y JSON)
- Arquitectura por capas / patrón **MVC**
- Manejo de errores con `try/except`
- Interfaces de consola interactivas (menús, colores ANSI, barras de progreso)
- Buenas prácticas de organización de proyectos en Python

---

## Autores

| Persona | Contacto | GitHub |
| :--- | :--- | :--- |
| **Yamit García** | yamitgc08@gmail.com | [github.com/YamitGC](https://github.com/YamitGC) |
| **Saeb García** | garcisaeb4@gmail.com | [github.com/SaebGC](https://github.com/SaebGC) |
| **Isaac Vásquez** | id.vasquez999@gmail.com | [github.com/ivasquez-cmd](https://github.com/ivasquez-cmd) |
