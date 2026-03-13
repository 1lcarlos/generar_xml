# Comparacion y Validacion: XML cun25524 vs cun25436

Analisis comparativo entre los archivos XML generados por las dos versiones del script de generacion de base catastral.

| Archivo XML | Script generador | Esquema BD | Municipio |
|---|---|---|---|
| `base_catastral_cun25524_2026.xml` | `xml_generacion_nuevo_modelo.py` | `cun25524_2` (BD local `pandi`, puerto 5433) | 524 - Pandi |
| `Base_Catastral_cun25436_2026.xml` | `xml_generacion.py` | `cun25436` (BD remota `manta_produccion`, puerto 5434) | 436 - La Pena |

---

## 1. Escala de datos

| Metrica | cun25524 (nuevo modelo) | cun25436 (version anterior) |
|---|---|---|
| Lineas en XML | 124,387 | 361,582 |
| Total predios | 3,618 | 11,487 |
| Total interesados | 5,512 | 14,453 |
| Persona natural | 5,036 | 11,201 |
| Persona juridica | 476 | 3,252 |

---

## 2. Estructura XML

La estructura de salida es **identica** en ambos archivos. No hay campos nuevos ni eliminados:

```
predios
  predio
    departamento
    municipio
    codigo_predial_nacional
    codigo_nacional_anterior
    codigo_homologado
    matricula_inmobiliaria
    direccion
    area_terreno
    area_construida
    destino_economico
    condicion_predio
    tipo_predio
    tipo_derecho
    avaluo_catastral
      vigencia
      avaluo
    interesados
      persona_natural | persona_juridica
        tipo_persona
        tipo_documento
        numero_identificacion
        primer_nombre / segundo_nombre / primer_apellido / segundo_apellido  (persona natural)
        razon_social  (persona juridica con NIT o Secuencial)
```

---

## 3. Diferencias en valores de catalogos

Los valores de los campos tipo (`dispname`) difieren entre ambas bases de datos. El esquema nuevo (`cun25524_2`) usa abreviaturas y texto sin tildes, mientras que el esquema anterior (`cun25436`) usa nombres completos con acentos.

### 3.1 condicion_predio

| cun25524 (nuevo) | cun25436 (anterior) | Cantidad cun25524 | Cantidad cun25436 |
|---|---|---|---|
| `NPH` | `No propiedad horizontal` | 3,141 | 7,621 |
| `Informal` | `Informal` | 325 | 3,775 |
| `Condominio.Unidad Predial` | `(Condominio) Unidad predial` | 96 | 42 |
| `Via` | `Via` | 28 | 1 |
| `Bien Uso Publico` | `Bien de uso publico` | 28 | 5 |
| - | `(Propiedad horizontal) Unidad Predial` | - | 40 |
| - | `(Propiedad horizontal) Matriz` | - | 2 |
| - | `(Condominio) Matriz` | - | 1 |

### 3.2 tipo_documento

| cun25524 (nuevo) | cun25436 (anterior) | Cantidad cun25524 | Cantidad cun25436 |
|---|---|---|---|
| `Cedula Ciudadania` | `Cedula de ciudadania` | 4,686 | 9,873 |
| `NIT` | `NIT` | 475 | 3,229 |
| `Secuencial` | `Secuencial` | 332 | 1,318 |
| `Cedula Extranjeria` | `Cedula de extranjeria` | 10 | 26 |
| `Tarjeta Identidad` | `Tarjeta de identidad` | 7 | 2 |
| `Pasaporte` | - | 2 | - |
| - | `Registro civil` | - | 5 |

### 3.3 destino_economico

| cun25524 (nuevo) | cun25436 (anterior) | Cantidad cun25524 | Cantidad cun25436 |
|---|---|---|---|
| `Agropecuario` | `Agropecuario` | 2,148 | 10,029 |
| `Agricola` | `Agricola` | 606 | 491 |
| `Habitacional` | `Habitacional` | 540 | 670 |
| `Lote Urbanizado No Construido` | `Lote urbanizado no construido` | 189 | 140 |
| `Uso Publico` | `Uso publico` | 48 | 5 |
| `Comercial` | `Comercial` | 36 | 15 |
| `Institucional` | `Institucional` | 8 | 12 |
| `Agroforestal` | `Agroforestal` | 8 | 56 |
| `Religioso` | `Religioso` | 7 | 3 |
| `Educativo` | `Educativo` | 7 | 15 |
| `Lote No Urbanizable` | `Lote no urbanizable` | 6 | 2 |
| `Recreacional` | `Recreacional` | 4 | 3 |
| `Lote Urbanizable No Urbanizado` | `Lote urbanizable no urbanizado` | 4 | 24 |
| `Lote Rural` | - | 3 | - |
| `Conservacion Proteccion Ambiental` | - | 2 | - |
| `Forestal Productor` | `Forestal` | 1 | 6 |
| `Cultural` | `Cultural` | 1 | 3 |
| - | `Acuicola` | - | 6 |
| - | `Agroindustrial` | - | 3 |
| - | `Infraestructura asociada a produccion agropecuaria` | - | 2 |
| - | `Salubridad` | - | 1 |
| - | `Pecuario` | - | 1 |

---

## 4. Diferencias entre los scripts

### 4.1 Conexion a base de datos

| Aspecto | `xml_generacion_nuevo_modelo.py` | `xml_generacion.py` |
|---|---|---|
| Base de datos | `pandi` | `manta_produccion` |
| Host | `localhost` | `150.230.183.209` |
| Puerto | `5433` | `5434` |
| Usuario | `postgres` | `usu_super_admin` |

### 4.2 Nombres de tablas y columnas (esquema LADM-COL)

| Concepto | cun25524_2 (nuevo modelo) | cun25436 (anterior) |
|---|---|---|
| Columna PK | `t_id` | `id` |
| Numero predial | `numero_predial_nacional` | `numero_predial` |
| Numero documento | `numero_documento` | `documento_identidad` |
| Area terreno | `area_catastral_terreno` | `area` |
| Tabla derecho | `gc_derechocatastral` | `gc_derecho` |
| Columna derecho-predio | `unidad` | `baunit` |
| Tabla avaluo | `gc_estructuraavaluo` | `extavaluo` |
| Tabla tipo documento | `col_documentotipo` | `gc_interesadodocumentotipo` |
| Matricula inmobiliaria | `::varchar` (requiere cast) | sin cast |

### 4.3 Tipo de JOINs

- **Nuevo modelo** (`xml_generacion_nuevo_modelo.py`): Usa **todos LEFT JOIN**, lo cual es mas seguro ya que no pierde predios que carezcan de datos en tablas relacionadas (interesados, condicion, derecho, etc.).
- **Version anterior** (`xml_generacion.py`): Mezcla `JOIN` (INNER) y `LEFT JOIN`. Los INNER JOIN en tablas como `gc_condicionprediotipo`, `gc_derecho`, `gc_derechotipo`, `extavaluo` y `gc_interesado` podrian excluir predios que no tengan registros en esas tablas.

### 4.4 Tablas adicionales en el nuevo modelo

El script nuevo incluye JOINs a tablas de novedades que no existen en la version anterior:

- `gc_datosadicionaleslevantamientocatastral`
- `gc_estructuranovedadnumeropredial`
- `gc_estructuranovedadnumeropredial_tipo_novedad`

Estos datos estan consultados pero **no se incluyen en el XML** (la columna `tipo_novedad` esta comentada en el SELECT).

---

## 5. Analisis de impacto en software contable

Dado que el software contable procesaba sin problemas el XML generado por la version anterior (`Base_Catastral_cun25436_2026.xml`), se analizan a continuacion los puntos donde el XML del nuevo modelo (`base_catastral_cun25524_2026.xml`) podria causar fallas.

### 5.1 RIESGO ALTO: Valores de catalogos diferentes

Este es el punto mas critico. Si el software contable valida o filtra por valores exactos de texto, **fallara** con los nuevos valores:

| Campo | Valor que el software conoce (cun25436) | Valor nuevo (cun25524) | Impacto |
|---|---|---|---|
| `condicion_predio` | `No propiedad horizontal` | `NPH` | **Falla si hace match por texto** |
| `condicion_predio` | `(Condominio) Unidad predial` | `Condominio.Unidad Predial` | **Falla si hace match por texto** |
| `condicion_predio` | `Bien de uso publico` | `Bien Uso Publico` | **Falla si hace match por texto** |
| `tipo_documento` | `Cedula de ciudadania` | `Cedula Ciudadania` | **Falla si hace match por texto** |
| `tipo_documento` | `Cedula de extranjeria` | `Cedula Extranjeria` | **Falla si hace match por texto** |
| `tipo_documento` | `Tarjeta de identidad` | `Tarjeta Identidad` | **Falla si hace match por texto** |
| `destino_economico` | `Lote urbanizado no construido` | `Lote Urbanizado No Construido` | Podria fallar (diferencia de mayusculas) |
| `destino_economico` | `Uso publico` | `Uso Publico` | Podria fallar (diferencia de mayusculas) |

**Escenarios de falla concretos:**
- Si el software tiene un `switch/case` o tabla de mapeo con los valores del cun25436, los valores nuevos caerian en un caso no reconocido o "default", provocando error o datos descartados silenciosamente.
- Si el software filtra predios por `condicion_predio = "No propiedad horizontal"`, no encontraria ningun predio en el nuevo XML (todos dicen `NPH`).
- Si el software clasifica interesados por `tipo_documento`, la logica de "Cedula de ciudadania" no reconoceria "Cedula Ciudadania".

### 5.2 RIESGO ALTO: codigo_nacional_anterior siempre vacio

| Campo | cun25436 | cun25524 |
|---|---|---|
| `codigo_nacional_anterior` | Tiene valor en **todos** los 11,487 predios | **Vacio** en los 3,618 predios (100%) |

Si el software contable usa este campo como identificador secundario, clave de cruce con otros sistemas, o lo requiere como campo obligatorio, **fallara o generara inconsistencias** con el nuevo XML.

### 5.3 RIESGO MEDIO: numero_identificacion vacio en interesados

En el nuevo XML hay **9 interesados** con `numero_identificacion` vacio (`<numero_identificacion />`), mientras que en el anterior hay **0**. Esto se debe al uso de LEFT JOIN que trae interesados sin documento. Si el software contable valida que este campo no sea vacio, rechazara esos registros.

### 5.4 RIESGO BAJO: Diferencias de formato numerico

Los valores de `avaluo` y `area_terreno` mantienen el mismo formato (`24508000.0`, `25000.00`) en ambos archivos. No se esperan fallas por este motivo.

### 5.5 RIESGO BAJO: Persona juridica mal clasificada (bug preexistente)

En **ambos** archivos existen casos de `<persona_juridica>` con `tipo_documento = "Cedula Ciudadania"` y campos `primer_nombre`/`primer_apellido` en lugar de `razon_social`. Esto ocurre porque la BD tiene `razon_social IS NOT NULL` para personas que realmente son naturales (posible error de datos).

- cun25524: 1 caso (WILLIAM BUITRAGO FANDINO, CC 79923259)
- cun25436: 9 casos (EDGAR CARDENAS, MONICA GUERRERO, LUIS VIVAS, etc.)

Este bug ya existia en la version anterior y el software lo toleraba, por lo que no es un riesgo nuevo.

---

## 6. Conclusiones

### El software contable SI puede fallar con el nuevo XML

Los puntos criticos son:

1. **Valores de catalogos incompatibles** (seccion 5.1): Es la causa mas probable de falla. Los valores de `condicion_predio`, `tipo_documento` y `destino_economico` cambiaron entre esquemas de BD y el software muy probablemente valida por texto exacto.

2. **codigo_nacional_anterior ausente** (seccion 5.2): Si el software requiere este campo, todos los predios fallarian.

3. **Interesados sin numero de identificacion** (seccion 5.3): Menor impacto (solo 9 casos), pero podria causar errores puntuales.

### Recomendaciones

1. **Homologar catalogos en el script**: Agregar un mapeo en `xml_generacion_nuevo_modelo.py` que convierta los valores del nuevo esquema a los valores que el software contable espera. Por ejemplo:
   ```python
   MAPEO_CONDICION = {
       "NPH": "No propiedad horizontal",
       "Condominio.Unidad Predial": "(Condominio) Unidad predial",
       "Bien Uso Publico": "Bien de uso publico",
       "Via": "Via",
   }
   ```

2. **Investigar `codigo_nacional_anterior`**: Verificar si la tabla `gc_predio` del esquema `cun25524_2` tiene este dato en otra columna, o si realmente no existe para este municipio.

3. **Validar con el equipo contable**: Antes de entregar el nuevo XML, confirmar que campos son obligatorios y que valores esperan en cada catalogo.

4. **Filtrar interesados sin identificacion**: Considerar excluir del XML los interesados que tengan `numero_identificacion` vacio, o completar esos datos en la BD.
