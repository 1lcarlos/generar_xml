import psycopg2
import xml.etree.ElementTree as ET

# Conectar a la base de datos
try:
    with psycopg2.connect(
        dbname="pandi",
        user="postgres",
        password="carlos123",
        host="localhost",
        port="5433"
    ) as conn:
        with conn.cursor() as cursor:
            # Ejecutar la consulta SQL
            query = """
            SELECT 
                gp.departamento, 
                gp.municipio, 
                gp.numero_predial_nacional AS codigo_predial_nacional, 
                gp.numero_predial_anterior AS codigo_nacional_anterior, 
                gp.nupre as codigo_homologado,
                gp.matricula_inmobiliaria::varchar, 
                e.nombre_predio as direccion,
                gp.area_catastral_terreno AS area_terreno, 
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
                gi.numero_documento AS numero_identificacion, 
                gi.primer_nombre, 
                gi.segundo_nombre, 
                gi.primer_apellido, 
                gi.segundo_apellido, 
                gi.razon_social
                --etn.ilicode as tipo_novedad
            FROM cun25524_2.gc_predio gp
            JOIN cun25524_2.gc_destinacioneconomicatipo gd ON gd.t_id = gp.destinacion_economica
            LEFT JOIN cun25524_2.extdireccion e ON e.gc_predio_direccion = gp.t_id
            LEFT JOIN cun25524_2.gc_terreno gt ON gt.codigo = gp.numero_predial_nacional
            LEFT JOIN cun25524_2.gc_condicionprediotipo gc ON gc.t_id = gp.condicion_predio
            LEFT JOIN cun25524_2.gc_derechocatastral gd2 ON gd2.unidad = gp.t_id
            LEFT JOIN cun25524_2.gc_derechocatastraltipo gd3 ON gd2.tipo = gd3.t_id
            LEFT JOIN cun25524_2.gc_estructuraavaluo e2 ON e2.gc_predio_avaluo = gp.t_id
            LEFT JOIN cun25524_2.gc_interesado gi ON gi.t_id = gd2.interesado_gc_interesado
            LEFT JOIN cun25524_2.col_documentotipo gi2 ON gi2.t_id = gi.tipo_documento
            LEFT JOIN cun25524_2.extdireccion_clase_via_principal extc ON extc.t_id = CAST(e.clase_via_principal AS bigint)
            LEFT JOIN cun25524_2.extdireccion_sector_ciudad exts ON exts.t_id = CAST(e.valor_via_generadora AS bigint)
            LEFT JOIN cun25524_2.gc_clasesuelotipo gc2 ON gc2.t_id = gp.clase_suelo 
            LEFT JOIN cun25524_2.gc_datosadicionaleslevantamientocatastral da ON gp.t_id = da.gc_predio            
            LEFT join cun25524_2. gc_estructuranovedadnumeropredial en on da.t_id = en.gc_dtsdcnlstmntctstral_novedad_numeros_prediales 
            left join cun25524_2.gc_estructuranovedadnumeropredial_tipo_novedad etn on en.tipo_novedad = etn.t_id   
            WHERE e2.vigencia = '2026-01-01'
            UNION
            SELECT 
                gp.departamento, 
                gp.municipio, 
                gp.numero_predial_nacional AS codigo_predial_nacional, 
                gp.numero_predial_anterior AS codigo_nacional_anterior, 
                gp.nupre as codigo_homologado,
                gp.matricula_inmobiliaria::varchar, 
                e.nombre_predio as direccion,
                gp.area_catastral_terreno AS area_terreno, 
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
                gi.numero_documento AS numero_identificacion, 
                gi.primer_nombre, 
                gi.segundo_nombre, 
                gi.primer_apellido, 
                gi.segundo_apellido, 
                gi.razon_social
                --etn.ilicode as tipo_novedad
            FROM cun25524_2.gc_predio gp
            LEFT JOIN cun25524_2.gc_destinacioneconomicatipo gd ON gd.t_id = gp.destinacion_economica
            LEFT JOIN cun25524_2.extdireccion e ON e.gc_predio_direccion = gp.t_id
            LEFT JOIN cun25524_2.gc_terreno gt ON gt.codigo = gp.numero_predial_nacional
            LEFT JOIN cun25524_2.gc_condicionprediotipo gc ON gc.t_id = gp.condicion_predio
            LEFT JOIN cun25524_2.gc_derechocatastral gd2 ON gd2.unidad = gp.t_id
            LEFT JOIN cun25524_2.gc_derechocatastraltipo gd3 ON gd2.tipo = gd3.t_id
            LEFT JOIN cun25524_2.gc_estructuraavaluo e2 ON e2.gc_predio_avaluo = gp.t_id
            LEFT JOIN cun25524_2.gc_agrupacioninteresados ga ON ga.t_id = gd2.interesado_gc_agrupacioninteresados
            LEFT JOIN cun25524_2.col_miembros cm ON cm.agrupacion = ga.t_id
            LEFT JOIN cun25524_2.gc_interesado gi ON gi.t_id = cm.interesado_gc_interesado
            LEFT JOIN cun25524_2.col_documentotipo gi2 ON gi2.t_id = gi.tipo_documento
            LEFT JOIN cun25524_2.extdireccion_clase_via_principal extc ON extc.t_id = CAST(e.clase_via_principal AS bigint)
            LEFT JOIN cun25524_2.extdireccion_sector_ciudad exts ON exts.t_id = CAST(e.valor_via_generadora AS bigint)
            LEFT JOIN cun25524_2.gc_clasesuelotipo gc2 ON gc2.t_id = gp.clase_suelo 
            LEFT JOIN cun25524_2.gc_datosadicionaleslevantamientocatastral da on gp.t_id = da.gc_predio             
            LEFT join cun25524_2. gc_estructuranovedadnumeropredial en on da.t_id = en.gc_dtsdcnlstmntctstral_novedad_numeros_prediales 
            LEFT join cun25524_2.gc_estructuranovedadnumeropredial_tipo_novedad etn on en.tipo_novedad = etn.t_id  
             WHERE e2.vigencia = '2026-01-01'
            """

            cursor.execute(query)
            datos = cursor.fetchall()
            print(f"Filas retornadas por la consulta: {len(datos)}")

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
                ET.SubElement(predio, "departamento").text = str(predio_data["departamento"])
                ET.SubElement(predio, "municipio").text = str(predio_data["municipio"])
                ET.SubElement(predio, "codigo_predial_nacional").text = str(predio_data["codigo_predial_nacional"])
                ET.SubElement(predio, "codigo_nacional_anterior").text = str(predio_data["codigo_nacional_anterior"])
                ET.SubElement(predio, "codigo_homologado").text = str(predio_data["codigo_homologado"])  # Código homologado
                ET.SubElement(predio, "matricula_inmobiliaria").text = str(predio_data["matricula_inmobiliaria"])
                ET.SubElement(predio, "direccion").text = str(predio_data["direccion"])
                ET.SubElement(predio, "area_terreno").text = str(predio_data["area_terreno"])
                ET.SubElement(predio, "area_construida").text = str(predio_data["area_construida"])
                ET.SubElement(predio, "destino_economico").text = str(predio_data["destino_economico"])
                ET.SubElement(predio, "condicion_predio").text = str(predio_data["condicion_predio"])
                ET.SubElement(predio, "tipo_predio").text = str(predio_data["tipo_predio"])
                ET.SubElement(predio, "tipo_derecho").text = str(predio_data["tipo_derecho"])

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
                        
                    ET.SubElement(interesado_element, "tipo_persona").text = str(interesado[0])  # tipo_persona
                    ET.SubElement(interesado_element, "tipo_documento").text = str(interesado[1])
                    ET.SubElement(interesado_element, "numero_identificacion").text = str(interesado[2])

                    # Incluir la razón social si el tipo de documento es "NIT" o "Secuencial" y la razón social no es nula ni vacía
                    if str(interesado[1]).strip().upper() in ["NIT", "SECUENCIAL"] and interesado[7] and str(interesado[7]).strip():
                        ET.SubElement(interesado_element, "razon_social").text = str(interesado[7])  # razón social
                    else:
                        # Si no hay razón social o el tipo de documento no es "NIT" o "Secuencial", incluir nombres y apellidos
                        ET.SubElement(interesado_element, "primer_nombre").text = str(interesado[3] or "")
                        ET.SubElement(interesado_element, "segundo_nombre").text = str(interesado[4] or "")
                        ET.SubElement(interesado_element, "primer_apellido").text = str(interesado[5] or "")
                        ET.SubElement(interesado_element, "segundo_apellido").text = str(interesado[6] or "")

            # Guardar el archivo XML
            import os
            output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "predios.xml")
            tree = ET.ElementTree(root)
            tree.write(output_path, encoding="utf-8", xml_declaration=True)

            print(f"Total predios generados: {len(predios)}")
            print(f"Archivo XML creado exitosamente en: {output_path}")

except psycopg2.Error as e:
    print(f"Error al conectar a la base de datos: {e}")
except Exception as e:
    print(f"Error inesperado: {e}")
