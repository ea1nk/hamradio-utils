# convert_cty_plist

Utilidad simple para convertir `cty.plist` a un diccionario JSON (`cty_dict.json`).

## Requisito

- Python 3

## Descargar `cty.plist`

1. Abre https://www.country-files.com/contest/
2. En el menú lateral **Contest**, entra al anuncio de la versión más reciente.
3. En la sección **Download**, descarga el archivo XML.
4. Si el navegador lo abre en pantalla, guarda el enlace con clic derecho.
5. Coloca el archivo como `cty.plist` en la raíz del proyecto.

## Uso

Desde la raíz del proyecto:

```bash
python3 convert_cty_plist.py
```

Salida esperada:

```text
Conversion complete: cty_dict.json created.
```

## Qué hace

1. Lee `cty.plist`.
2. Convierte su contenido a estructura de diccionario.
3. Escribe `cty_dict.json` con UTF-8 e indentación de 2 espacios.

## Notas

- El script no usa argumentos por línea de comandos.
- Entrada y salida están fijas: `cty.plist` -> `cty_dict.json`.
