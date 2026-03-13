# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

Single-script Python project that extracts cadastral property data (predios) from a PostgreSQL database and generates an XML file. Used internally at ACC for Colombian land registry (catastro) data processing.

## Run Command

```bash
python xml_generacion_nuevo_modelo.py
```

Requires `psycopg2` (`pip install psycopg2` or `pip install psycopg2-binary`).

## Architecture

**`xml_generacion_nuevo_modelo.py`** — The entire application in one file:

1. **Database connection**: Connects to a local PostgreSQL database (`pandi`) on port 5433 using psycopg2.
2. **SQL query**: A UNION query against schema `cun25524_2` joining ~15 tables from the LADM-COL cadastral model (gc_predio, gc_interesado, gc_terreno, etc.). The first SELECT gets direct property owners (`gc_interesado`), the second gets grouped owners (`gc_agrupacioninteresados` → `col_miembros`). Filtered by `vigencia` date.
3. **Data grouping**: Rows are grouped by `codigo_predial_nacional` into a dict. Interesados (stakeholders) are stored as a set of tuples to deduplicate.
4. **XML generation**: Uses `xml.etree.ElementTree` to build `<predios>` → `<predio>` → fields + `<avaluo_catastral>` + `<interesados>` with `<persona_natural>` or `<persona_juridica>` subelements. Output file: `predios.xml`.

## Key Domain Concepts

- **Predio**: A cadastral property parcel
- **Interesado**: A stakeholder/owner (persona natural = individual, persona jurídica = legal entity)
- **NIT/Secuencial**: Document types that indicate a legal entity → use `razon_social` instead of individual name fields
- **Vigencia**: The valuation date filter (currently hardcoded to `2026-01-01`)
- **LADM-COL**: Colombian land administration domain model — the database schema follows this standard

## Important Notes

- The database schema name (`cun25524_2`) is hardcoded and changes per municipality dataset
- Database credentials are hardcoded in the script
- The `vigencia` WHERE clause date must be updated for each run/year

## Documentation

- [Comparacion XML cun25524 vs cun25436](docs/comparacion_xml_cun25524_vs_cun25436.md) — Analisis comparativo entre los XML generados por `xml_generacion_nuevo_modelo.py` (nuevo modelo, esquema cun25524_2) y `xml_generacion.py` (version anterior, esquema cun25436). Incluye diferencias en estructura, catalogos, JOINs y conclusiones.
