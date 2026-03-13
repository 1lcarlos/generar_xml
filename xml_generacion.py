import psycopg2
import xml.etree.ElementTree as ET

# Conectar a la base de datos
try:
    with psycopg2.connect(
        dbname="manta_produccion",
        user="usu_super_admin",
        password="4dm1n!5.$vp3r#AcC7m2{r8T3***",
        host="150.230.183.209",
        port="5434"
    ) as conn:
        with conn.cursor() as cursor:
            # Ejecutar la consulta SQL
            query = """
            SELECT 
                gp.departamento, 
                gp.municipio, 
                gp.numero_predial AS codigo_predial_nacional, 
                gp.numero_predial_anterior AS codigo_nacional_anterior, 
                gp.nupre as codigo_homologado,
                gp.matricula_inmobiliaria, 
                e.nombre_predio as direccion,
                gp.area AS area_terreno, 
                gp.area_construida, 
                gd.dispname AS destino_economico, 
                gc.dispname AS condicion_predio,
                gc2.dispname as tipo_predio,
                gd3.dispname AS tipo_derecho, 
                e2.vigencia, 
                e2.avaluo_catastral, 
                case 
                    when gi.razon_social is not null
                    then 'persona_juridica'
                    else 'persona_natural'
                end as tipo_persona, 
                gi2.dispname AS tipo_documento, 
                gi.documento_identidad AS numero_identificacion, 
                gi.primer_nombre, 
                gi.segundo_nombre, 
                gi.primer_apellido, 
                gi.segundo_apellido, 
                gi.razon_social
            FROM cun25436.gc_predio gp
            JOIN cun25436.gc_destinacioneconomicatipo gd ON gd.id = gp.destinacion_economica
            LEFT JOIN cun25436.extdireccion e ON e.gc_predio_direccion = gp.id
            LEFT JOIN cun25436.gc_terreno gt ON gt.codigo = gp.numero_predial
            JOIN cun25436.gc_condicionprediotipo gc ON gc.id = gp.condicion_predio
            JOIN cun25436.gc_derecho gd2 ON gd2.baunit = gp.id
            JOIN cun25436.gc_derechotipo gd3 ON gd2.tipo = gd3.id
            JOIN cun25436.extavaluo e2 ON e2.gc_predio_avaluo = gp.id
            JOIN cun25436.gc_interesado gi ON gi.id = gd2.interesado_gc_interesado
            JOIN cun25436.gc_interesadodocumentotipo gi2 ON gi2.id = gi.tipo_documento
            LEFT JOIN cun25436.extdireccion_clase_via_principal extc ON extc.id = CAST(e.clase_via_principal AS bigint)
            LEFT JOIN cun25436.extdireccion_sector_ciudad exts ON exts.id = CAST(e.valor_via_generadora AS bigint)
            LEFT JOIN cun25436.gc_clasesuelotipo gc2 ON gc2.id = gp.clase_suelo 
            WHERE e2.vigencia = '2026-01-01' 
            UNION
            SELECT 
                gp.departamento, 
                gp.municipio, 
                gp.numero_predial AS codigo_predial_nacional, 
                gp.numero_predial_anterior AS codigo_nacional_anterior, 
                gp.nupre as codigo_homologado,
                gp.matricula_inmobiliaria, 
                e.nombre_predio as direccion,
                gp.area AS area_terreno, 
                gp.area_construida, 
                gd.dispname AS destino_economico, 
                gc.dispname AS condicion_predio,
                gc2.dispname as tipo_predio,
                gd3.dispname AS tipo_derecho, 
                e2.vigencia, 
                e2.avaluo_catastral, 
                case 
                    when gi.razon_social is not null
                    then 'persona_juridica'
                    else 'persona_natural'
                end as tipo_persona, 
                gi2.dispname AS tipo_documento, 
                gi.documento_identidad AS numero_identificacion, 
                gi.primer_nombre, 
                gi.segundo_nombre, 
                gi.primer_apellido, 
                gi.segundo_apellido, 
                gi.razon_social
            FROM cun25436.gc_predio gp
            JOIN cun25436.gc_destinacioneconomicatipo gd ON gd.id = gp.destinacion_economica
            LEFT JOIN cun25436.extdireccion e ON e.gc_predio_direccion = gp.id
            LEFT JOIN cun25436.gc_terreno gt ON gt.codigo = gp.numero_predial
            JOIN cun25436.gc_condicionprediotipo gc ON gc.id = gp.condicion_predio
            JOIN cun25436.gc_derecho gd2 ON gd2.baunit = gp.id
            JOIN cun25436.gc_derechotipo gd3 ON gd2.tipo = gd3.id
            JOIN cun25436.extavaluo e2 ON e2.gc_predio_avaluo = gp.id
            JOIN cun25436.gc_agrupacioninteresados ga ON ga.id = gd2.interesado_gc_agrupacioninteresados
            JOIN cun25436.col_miembros cm ON cm.agrupacion = ga.id
            JOIN cun25436.gc_interesado gi ON gi.id = cm.interesado_gc_interesado
            JOIN cun25436.gc_interesadodocumentotipo gi2 ON gi2.id = gi.tipo_documento
            LEFT JOIN cun25436.extdireccion_clase_via_principal extc ON extc.id = CAST(e.clase_via_principal AS bigint)
            LEFT JOIN cun25436.extdireccion_sector_ciudad exts ON exts.id = CAST(e.valor_via_generadora AS bigint)
            LEFT JOIN cun25436.gc_clasesuelotipo gc2 ON gc2.id = gp.clase_suelo 
            WHERE e2.vigencia = '2026-01-01' 
            """

            cursor.execute(query)
            datos = cursor.fetchall()

            # Agrupar datos por predio utilizando el código predial como clave única
            predios = {}

            for row in datos:
                codigo_predial = row[2]  # código_predial_nacional
                if codigo_predial not in predios:
                    predios[codigo_predial] = {
                        "departamento": row[0] or "",
                        "municipio": row[1] or "",
                        "codigo_predial_nacional": row[2] or "",
                        "codigo_nacional_anterior": row[3] or "",
                        "codigo_homologado": row[4] or "",  # Código homologado
                        "matricula_inmobiliaria": row[5] or "",
                        "direccion": row[6] or "",  # Se extrae una única dirección
                        "area_terreno": row[7] or 0,
                        "area_construida": row[8] or 0,
                        "destino_economico": row[9] or "",
                        "condicion_predio": row[10] or "",
                        "tipo_predio": row[11] or "",
                        "tipo_derecho": row[12] or "",
                        "avaluo": {"vigencia": row[13] or "", "avaluo": row[14] or 0},
                        "interesados": set()  # Usamos un set para evitar duplicados
                    }
                # Agregar los interesados (como tupla para deduplicar)
                interesado = (
                    row[15] or "",  # tipo_persona
                    row[16] or "",  # tipo_documento
                    row[17] or "",  # numero_identificacion
                    row[18] or "",  # primer_nombre
                    row[19] or "",  # segundo_nombre
                    row[20] or "",  # primer_apellido
                    row[21] or "",  # segundo_apellido
                    row[22] or ""   # razon_social
                )
                predios[codigo_predial]["interesados"].add(interesado)

            # Crear el archivo XML
            root = ET.Element("predios")

            for predio_data in predios.values():
                predio = ET.SubElement(root, "predio")
                ET.SubElement(predio, "departamento").text = predio_data["departamento"]
                ET.SubElement(predio, "municipio").text = predio_data["municipio"]
                ET.SubElement(predio, "codigo_predial_nacional").text = predio_data["codigo_predial_nacional"]
                ET.SubElement(predio, "codigo_nacional_anterior").text = predio_data["codigo_nacional_anterior"]
                ET.SubElement(predio, "codigo_homologado").text = predio_data["codigo_homologado"]  # Código homologado
                ET.SubElement(predio, "matricula_inmobiliaria").text = predio_data["matricula_inmobiliaria"]
                ET.SubElement(predio, "direccion").text = predio_data["direccion"]
                ET.SubElement(predio, "area_terreno").text = str(predio_data["area_terreno"])
                ET.SubElement(predio, "area_construida").text = str(predio_data["area_construida"])
                ET.SubElement(predio, "destino_economico").text = predio_data["destino_economico"]
                ET.SubElement(predio, "condicion_predio").text = predio_data["condicion_predio"]
                ET.SubElement(predio, "tipo_predio").text = predio_data["tipo_predio"]
                ET.SubElement(predio, "tipo_derecho").text = predio_data["tipo_derecho"]

                # Agregar el avalúo (único)
                avaluo_element = ET.SubElement(predio, "avaluo_catastral")
                ET.SubElement(avaluo_element, "vigencia").text = str(predio_data["avaluo"]["vigencia"])
                ET.SubElement(avaluo_element, "avaluo").text = str(predio_data["avaluo"]["avaluo"])

                # Agregar interesados
                interesados_element = ET.SubElement(predio, "interesados")
                for interesado in predio_data["interesados"]:
                    tipo_persona = interesado[0]
                    if tipo_persona == "persona_natural":
                        interesado_element = ET.SubElement(interesados_element, "persona_natural")
                    else:
                        interesado_element = ET.SubElement(interesados_element, "persona_juridica")
                        
                    ET.SubElement(interesado_element, "tipo_persona").text = interesado[0]  # tipo_persona
                    ET.SubElement(interesado_element, "tipo_documento").text = interesado[1]
                    ET.SubElement(interesado_element, "numero_identificacion").text = interesado[2]
                    
                    # Incluir la razón social si el tipo de documento es "NIT" o "Secuencial" y la razón social no es nula ni vacía
                    if interesado[1].strip().upper() in ["NIT", "SECUENCIAL"] and interesado[7] and interesado[7].strip():
                        ET.SubElement(interesado_element, "razon_social").text = interesado[7]  # razón social
                    else:
                        # Si no hay razón social o el tipo de documento no es "NIT" o "Secuencial", incluir nombres y apellidos
                        ET.SubElement(interesado_element, "primer_nombre").text = interesado[3] or ""
                        ET.SubElement(interesado_element, "segundo_nombre").text = interesado[4] or ""
                        ET.SubElement(interesado_element, "primer_apellido").text = interesado[5] or ""
                        ET.SubElement(interesado_element, "segundo_apellido").text = interesado[6] or ""

            # Guardar el archivo XML
            tree = ET.ElementTree(root)
            tree.write("predios.xml", encoding="utf-8", xml_declaration=True)

            print("Archivo XML creado exitosamente.")

except psycopg2.Error as e:
    print(f"Error al conectar a la base de datos: {e}")
except Exception as e:
    print(f"Error inesperado: {e}")
