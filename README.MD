
# Proyecto Django: Conversor de Binario

## Grupo 1

- Jonathan Galeb Regalado Rivera — `202010010006`  
- Oscar Hernández — `200711120001`  
- Yisela Diney Molina Sosa — `202010010089`  
- Bayron Rolando García Paz — `202110010161`  
- Josseth Alejandro Bautista Fuentes — `201810020200`  
- Kensy Valeska Garcia Paz — `202310110180`  
- Eduardo Alfredo Estrada Valenzuela — `202110010339`

---

## Requisitos previos

Antes de ejecutar la aplicacion, asegurarse de tener instalado lo siguiente:

- Python 3.10 o superior  
- Django 5.2.6

Si no tienes Django instalado, puedes hacerlo con el siguiente comando:

```bash
pip install django==5.2.6
```

---

## Ejecución del proyecto

1. Abre la carpeta del proyecto `conversiones_proyecto` en Visual Studio Code.
2. En la terminal, aplica las migraciones de Django:

   ```bash
   python manage.py migrate
   ```

3. Inicia el servidor de desarrollo:

   ```bash
   python manage.py runserver
   ```

4. Abre tu navegador y accede a:

   ```
   http://127.0.0.1:8000/
   ```

---

## Uso de la aplicacion

- Ingresa un numero binario (solo digitos 0 y 1).
- Presiona el boton Convertir.
- Veras las conversiones a:
  - Decimal
  - Octal
  - Hexadecimal

Si ingresas un valor no valido, aparecera un mensaje de error en rojo.

