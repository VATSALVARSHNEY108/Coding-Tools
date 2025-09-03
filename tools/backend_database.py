import streamlit as st
import json
import re
import sqlite3
import os
from utils.helpers import download_button


def render_tools():
    st.header("🗄️ Backend & Database Tools")

    tool_tabs = st.tabs([
        "SQL Query Builder", "Database Schema Generator", "API Endpoint Generator",
        "Database Migration Generator", "ORM Model Generator", "Connection String Builder"
    ])

    with tool_tabs[0]:
        sql_query_builder()

    with tool_tabs[1]:
        database_schema_generator()

    with tool_tabs[2]:
        api_endpoint_generator()

    with tool_tabs[3]:
        database_migration_generator()

    with tool_tabs[4]:
        orm_model_generator()

    with tool_tabs[5]:
        connection_string_builder()


def sql_query_builder():
    st.subheader("SQL Query Builder")

    query_type = st.selectbox("Query Type:", ["SELECT", "INSERT", "UPDATE", "DELETE", "CREATE TABLE", "ALTER TABLE"])

    if query_type == "SELECT":
        build_select_query()
    elif query_type == "INSERT":
        build_insert_query()
    elif query_type == "UPDATE":
        build_update_query()
    elif query_type == "DELETE":
        build_delete_query()
    elif query_type == "CREATE TABLE":
        build_create_table_query()
    elif query_type == "ALTER TABLE":
        build_alter_table_query()


def build_select_query():
    st.subheader("SELECT Query Builder")

    col1, col2 = st.columns(2)

    with col1:
        table_name = st.text_input("Table Name:", "users")
        columns = st.text_area("Columns (one per line or * for all):", "*\nid\nname\nemail")

    with col2:
        joins = st.text_area("JOIN clauses:", "LEFT JOIN profiles ON users.id = profiles.user_id")
        where_conditions = st.text_area("WHERE conditions:", "users.active = 1\nAND users.created_at > '2023-01-01'")

    group_by = st.text_input("GROUP BY:", "")
    having = st.text_input("HAVING:", "")
    order_by = st.text_input("ORDER BY:", "users.created_at DESC")
    limit_value = st.number_input("LIMIT:", min_value=0, value=0)

    if st.button("Generate SELECT Query"):
        # Parse columns
        if columns.strip() == "*":
            select_columns = "*"
        else:
            col_list = [col.strip() for col in columns.split('\n') if col.strip()]
            select_columns = ', '.join(col_list)

        # Build query
        query = f"SELECT {select_columns}\nFROM {table_name}"

        # Add JOINs
        if joins.strip():
            join_list = [join.strip() for join in joins.split('\n') if join.strip()]
            for join in join_list:
                query += f"\n{join}"

        # Add WHERE
        if where_conditions.strip():
            condition_list = [cond.strip() for cond in where_conditions.split('\n') if cond.strip()]
            query += f"\nWHERE {' '.join(condition_list)}"

        # Add GROUP BY
        if group_by.strip():
            query += f"\nGROUP BY {group_by}"

        # Add HAVING
        if having.strip():
            query += f"\nHAVING {having}"

        # Add ORDER BY
        if order_by.strip():
            query += f"\nORDER BY {order_by}"

        # Add LIMIT
        if limit_value > 0:
            query += f"\nLIMIT {limit_value}"

        query += ";"

        st.subheader("Generated Query:")
        st.code(query, language="sql")
        download_button(query, "select_query.sql")


def build_insert_query():
    st.subheader("INSERT Query Builder")

    table_name = st.text_input("Table Name:", "users")

    insert_type = st.radio("Insert Type:", ["Single Row", "Multiple Rows", "From SELECT"])

    if insert_type == "Single Row":
        columns_values = st.text_area(
            "Columns and Values (column:value, one per line):",
            "name:John Doe\nemail:john@example.com\nage:30\ncreated_at:NOW()"
        )

        if st.button("Generate INSERT Query"):
            lines = [line.strip() for line in columns_values.split('\n') if line.strip() and ':' in line]

            columns = []
            values = []

            for line in lines:
                col, val = line.split(':', 1)
                columns.append(col.strip())
                # Handle special functions like NOW()
                if val.strip().upper() in ['NOW()', 'CURRENT_TIMESTAMP', 'NULL']:
                    values.append(val.strip())
                else:
                    values.append(f"'{val.strip()}'")

            query = f"""INSERT INTO {table_name} ({', '.join(columns)})
VALUES ({', '.join(values)});"""

            st.subheader("Generated Query:")
            st.code(query, language="sql")
            download_button(query, "insert_query.sql")

    elif insert_type == "Multiple Rows":
        columns = st.text_input("Columns (comma-separated):", "name, email, age")
        rows_data = st.text_area(
            "Rows (one per line, values separated by |):",
            "John Doe|john@example.com|30\nJane Smith|jane@example.com|25\nBob Johnson|bob@example.com|35"
        )

        if st.button("Generate Multi-Row INSERT Query"):
            col_list = [col.strip() for col in columns.split(',')]
            rows = [row.strip() for row in rows_data.split('\n') if row.strip()]

            values_list = []
            for row in rows:
                values = [f"'{val.strip()}'" for val in row.split('|')]
                values_list.append(f"({', '.join(values)})")

            values_text = ',\n'.join(values_list)
            query = f"""INSERT INTO {table_name} ({columns})
VALUES
{values_text};"""

            st.subheader("Generated Query:")
            st.code(query, language="sql")
            download_button(query, "multi_insert_query.sql")


def build_update_query():
    st.subheader("UPDATE Query Builder")

    col1, col2 = st.columns(2)

    with col1:
        table_name = st.text_input("Table Name:", "users")
        set_clauses = st.text_area(
            "SET clauses (column=value, one per line):",
            "name='Updated Name'\nemail='new@example.com'\nupdated_at=NOW()"
        )

    with col2:
        where_conditions = st.text_area(
            "WHERE conditions:",
            "id = 1\nAND active = 1"
        )
        add_limit = st.checkbox("Add LIMIT clause for safety")
        limit_value = st.number_input("LIMIT:", min_value=1, value=1) if add_limit else 0

    if st.button("Generate UPDATE Query"):
        # Parse SET clauses
        set_list = [clause.strip() for clause in set_clauses.split('\n') if clause.strip()]
        set_clause = ',\n    '.join(set_list)

        # Parse WHERE conditions
        where_list = [cond.strip() for cond in where_conditions.split('\n') if cond.strip()]
        where_clause = ' '.join(where_list)

        query = f"""UPDATE {table_name}
SET {set_clause}"""

        if where_clause:
            query += f"\nWHERE {where_clause}"

        if add_limit and limit_value > 0:
            query += f"\nLIMIT {limit_value}"

        query += ";"

        st.subheader("Generated Query:")
        st.code(query, language="sql")

        if not where_conditions.strip():
            st.warning("⚠️ Warning: UPDATE query without WHERE clause will affect all rows!")

        download_button(query, "update_query.sql")


def build_delete_query():
    st.subheader("DELETE Query Builder")

    table_name = st.text_input("Table Name:", "users")
    where_conditions = st.text_area(
        "WHERE conditions (REQUIRED for safety):",
        "id = 1\nAND active = 0"
    )

    add_limit = st.checkbox("Add LIMIT clause for safety", value=True)
    limit_value = st.number_input("LIMIT:", min_value=1, value=1) if add_limit else 0

    if st.button("Generate DELETE Query"):
        if not where_conditions.strip():
            st.error("❌ WHERE clause is required for DELETE queries for safety!")
            return

        where_list = [cond.strip() for cond in where_conditions.split('\n') if cond.strip()]
        where_clause = ' '.join(where_list)

        query = f"DELETE FROM {table_name}\nWHERE {where_clause}"

        if add_limit and limit_value > 0:
            query += f"\nLIMIT {limit_value}"

        query += ";"

        st.subheader("Generated Query:")
        st.code(query, language="sql")
        download_button(query, "delete_query.sql")


def build_create_table_query():
    st.subheader("CREATE TABLE Query Builder")

    table_name = st.text_input("Table Name:", "users")

    st.subheader("Table Columns")

    # Initialize session state for columns
    if 'table_columns' not in st.session_state:
        st.session_state.table_columns = [
            {'name': 'id', 'type': 'INT', 'constraints': 'PRIMARY KEY AUTO_INCREMENT'},
            {'name': 'name', 'type': 'VARCHAR(255)', 'constraints': 'NOT NULL'},
            {'name': 'email', 'type': 'VARCHAR(255)', 'constraints': 'UNIQUE NOT NULL'},
            {'name': 'created_at', 'type': 'TIMESTAMP', 'constraints': 'DEFAULT CURRENT_TIMESTAMP'}
        ]

    # Display existing columns
    for i, col in enumerate(st.session_state.table_columns):
        col1, col2, col3, col4 = st.columns([2, 2, 3, 1])

        with col1:
            col['name'] = st.text_input(f"Column {i + 1} Name:", value=col['name'], key=f"col_name_{i}")

        with col2:
            col['type'] = st.selectbox(
                f"Type {i + 1}:",
                ["INT", "BIGINT", "VARCHAR(255)", "VARCHAR(100)", "TEXT", "TIMESTAMP", "DATE", "BOOLEAN",
                 "DECIMAL(10,2)", "FLOAT"],
                index=["INT", "BIGINT", "VARCHAR(255)", "VARCHAR(100)", "TEXT", "TIMESTAMP", "DATE", "BOOLEAN",
                       "DECIMAL(10,2)", "FLOAT"].index(col['type']) if col['type'] in ["INT", "BIGINT", "VARCHAR(255)",
                                                                                       "VARCHAR(100)", "TEXT",
                                                                                       "TIMESTAMP", "DATE", "BOOLEAN",
                                                                                       "DECIMAL(10,2)", "FLOAT"] else 0,
                key=f"col_type_{i}"
            )

        with col3:
            col['constraints'] = st.text_input(f"Constraints {i + 1}:", value=col['constraints'],
                                               key=f"col_constraints_{i}")

        with col4:
            if st.button("🗑️", key=f"delete_col_{i}"):
                st.session_state.table_columns.pop(i)
                st.rerun()

    # Add new column button
    if st.button("Add Column"):
        st.session_state.table_columns.append({'name': '', 'type': 'VARCHAR(255)', 'constraints': ''})
        st.rerun()

    # Additional table options
    st.subheader("Table Options")
    engine = st.selectbox("Engine (MySQL):", ["InnoDB", "MyISAM"])
    charset = st.selectbox("Character Set:", ["utf8mb4", "utf8", "latin1"])

    if st.button("Generate CREATE TABLE Query"):
        column_definitions = []

        for col in st.session_state.table_columns:
            if col['name']:
                definition = f"    {col['name']} {col['type']}"
                if col['constraints']:
                    definition += f" {col['constraints']}"
                column_definitions.append(definition)

        if not column_definitions:
            st.error("Please add at least one column!")
            return

        columns_text = ',\n'.join(column_definitions)
        query = f"""CREATE TABLE {table_name} (
{columns_text}
) ENGINE={engine} DEFAULT CHARSET={charset};"""

        st.subheader("Generated Query:")
        st.code(query, language="sql")
        download_button(query, f"create_{table_name}_table.sql")


def build_alter_table_query():
    st.subheader("ALTER TABLE Query Builder")

    table_name = st.text_input("Table Name:", "users")

    operation = st.selectbox(
        "Operation:",
        ["ADD COLUMN", "DROP COLUMN", "MODIFY COLUMN", "ADD INDEX", "DROP INDEX", "ADD FOREIGN KEY"]
    )

    if operation == "ADD COLUMN":
        col_name = st.text_input("Column Name:", "new_column")
        col_type = st.selectbox("Data Type:", ["VARCHAR(255)", "INT", "TEXT", "TIMESTAMP", "BOOLEAN"])
        col_constraints = st.text_input("Constraints:", "NOT NULL")
        position = st.selectbox("Position:", ["LAST", "FIRST", "AFTER column_name"])

        if st.button("Generate ALTER TABLE Query"):
            query = f"ALTER TABLE {table_name}\nADD COLUMN {col_name} {col_type}"
            if col_constraints:
                query += f" {col_constraints}"
            if position != "LAST":
                query += f" {position}"
            query += ";"

            st.code(query, language="sql")
            download_button(query, f"alter_{table_name}_add_column.sql")

    elif operation == "DROP COLUMN":
        col_name = st.text_input("Column Name to Drop:", "old_column")

        if st.button("Generate ALTER TABLE Query"):
            query = f"ALTER TABLE {table_name}\nDROP COLUMN {col_name};"
            st.code(query, language="sql")
            download_button(query, f"alter_{table_name}_drop_column.sql")

    elif operation == "ADD INDEX":
        index_name = st.text_input("Index Name:", "idx_column_name")
        columns = st.text_input("Columns (comma-separated):", "column1, column2")
        index_type = st.selectbox("Index Type:", ["INDEX", "UNIQUE INDEX", "FULLTEXT INDEX"])

        if st.button("Generate ALTER TABLE Query"):
            query = f"ALTER TABLE {table_name}\nADD {index_type} {index_name} ({columns});"
            st.code(query, language="sql")
            download_button(query, f"alter_{table_name}_add_index.sql")


def database_schema_generator():
    st.subheader("Database Schema Generator")

    schema_format = st.selectbox("Schema Format:", ["SQL DDL", "JSON Schema", "YAML Schema", "Markdown Documentation"])

    st.subheader("Database Information")
    db_name = st.text_input("Database Name:", "my_application_db")
    db_description = st.text_area("Database Description:", "Main application database")

    # Tables definition
    st.subheader("Tables")

    if 'schema_tables' not in st.session_state:
        st.session_state.schema_tables = [
            {
                'name': 'users',
                'description': 'User accounts',
                'columns': [
                    {'name': 'id', 'type': 'INT', 'constraints': 'PRIMARY KEY AUTO_INCREMENT',
                     'description': 'User ID'},
                    {'name': 'email', 'type': 'VARCHAR(255)', 'constraints': 'UNIQUE NOT NULL',
                     'description': 'User email'},
                    {'name': 'name', 'type': 'VARCHAR(255)', 'constraints': 'NOT NULL',
                     'description': 'User full name'},
                    {'name': 'created_at', 'type': 'TIMESTAMP', 'constraints': 'DEFAULT CURRENT_TIMESTAMP',
                     'description': 'Creation timestamp'}
                ]
            }
        ]

    for table_idx, table in enumerate(st.session_state.schema_tables):
        with st.expander(f"Table: {table['name']}", expanded=True):
            table['name'] = st.text_input(f"Table Name:", value=table['name'], key=f"table_name_{table_idx}")
            table['description'] = st.text_area(f"Table Description:", value=table['description'],
                                                key=f"table_desc_{table_idx}")

            st.write("**Columns:**")
            for col_idx, column in enumerate(table['columns']):
                col1, col2, col3, col4, col5 = st.columns([2, 2, 2, 3, 1])

                with col1:
                    column['name'] = st.text_input("Name:", value=column['name'], key=f"col_name_{table_idx}_{col_idx}")

                with col2:
                    column['type'] = st.text_input("Type:", value=column['type'], key=f"col_type_{table_idx}_{col_idx}")

                with col3:
                    column['constraints'] = st.text_input("Constraints:", value=column['constraints'],
                                                          key=f"col_constraints_{table_idx}_{col_idx}")

                with col4:
                    column['description'] = st.text_input("Description:", value=column['description'],
                                                          key=f"col_desc_{table_idx}_{col_idx}")

                with col5:
                    if st.button("🗑️", key=f"delete_col_{table_idx}_{col_idx}"):
                        table['columns'].pop(col_idx)
                        st.rerun()

            if st.button(f"Add Column to {table['name']}", key=f"add_col_{table_idx}"):
                table['columns'].append({'name': '', 'type': 'VARCHAR(255)', 'constraints': '', 'description': ''})
                st.rerun()

            if st.button(f"Delete Table {table['name']}", key=f"delete_table_{table_idx}"):
                st.session_state.schema_tables.pop(table_idx)
                st.rerun()

    if st.button("Add New Table"):
        st.session_state.schema_tables.append({
            'name': 'new_table',
            'description': 'Table description',
            'columns': [{'name': 'id', 'type': 'INT', 'constraints': 'PRIMARY KEY AUTO_INCREMENT',
                         'description': 'Primary key'}]
        })
        st.rerun()

    if st.button("Generate Schema"):
        if schema_format == "SQL DDL":
            schema = generate_sql_ddl_schema(db_name, st.session_state.schema_tables)
        elif schema_format == "JSON Schema":
            schema = generate_json_schema(db_name, db_description, st.session_state.schema_tables)
        elif schema_format == "YAML Schema":
            schema = generate_yaml_schema(db_name, db_description, st.session_state.schema_tables)
        elif schema_format == "Markdown Documentation":
            schema = generate_markdown_schema(db_name, db_description, st.session_state.schema_tables)

        st.subheader(f"Generated {schema_format}:")
        file_extension = {
            "SQL DDL": "sql",
            "JSON Schema": "json",
            "YAML Schema": "yaml",
            "Markdown Documentation": "md"
        }

        st.code(schema, language=file_extension[schema_format])
        download_button(schema, f"database_schema.{file_extension[schema_format]}")


def generate_sql_ddl_schema(db_name, tables):
    schema = f"-- Database Schema for {db_name}\n"
    schema += f"-- Generated on {st.session_state.get('current_date', 'YYYY-MM-DD')}\n\n"
    schema += f"CREATE DATABASE IF NOT EXISTS {db_name};\nUSE {db_name};\n\n"

    for table in tables:
        schema += f"-- Table: {table['name']}\n"
        schema += f"-- Description: {table['description']}\n"
        schema += f"CREATE TABLE {table['name']} (\n"

        column_definitions = []
        for column in table['columns']:
            definition = f"    {column['name']} {column['type']}"
            if column['constraints']:
                definition += f" {column['constraints']}"
            if column['description']:
                definition += f" COMMENT '{column['description']}'"
            column_definitions.append(definition)

        schema += ',\n'.join(column_definitions)
        schema += f"\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='{table['description']}';\n\n"

    return schema


def generate_json_schema(db_name, db_description, tables):
    schema = {
        "database": {
            "name": db_name,
            "description": db_description,
            "tables": {}
        }
    }

    for table in tables:
        schema["database"]["tables"][table['name']] = {
            "description": table['description'],
            "columns": {}
        }

        for column in table['columns']:
            schema["database"]["tables"][table['name']]["columns"][column['name']] = {
                "type": column['type'],
                "constraints": column['constraints'],
                "description": column['description']
            }

    return json.dumps(schema, indent=2)


def generate_yaml_schema(db_name, db_description, tables):
    import yaml

    schema = {
        "database": {
            "name": db_name,
            "description": db_description,
            "tables": {}
        }
    }

    for table in tables:
        schema["database"]["tables"][table['name']] = {
            "description": table['description'],
            "columns": {}
        }

        for column in table['columns']:
            schema["database"]["tables"][table['name']]["columns"][column['name']] = {
                "type": column['type'],
                "constraints": column['constraints'],
                "description": column['description']
            }

    return yaml.dump(schema, default_flow_style=False, sort_keys=False)


def generate_markdown_schema(db_name, db_description, tables):
    schema = f"# Database Schema: {db_name}\n\n"
    schema += f"{db_description}\n\n"
    schema += f"**Generated on:** {st.session_state.get('current_date', 'YYYY-MM-DD')}\n\n"

    schema += "## Tables\n\n"

    for table in tables:
        schema += f"### {table['name']}\n\n"
        schema += f"{table['description']}\n\n"
        schema += "| Column | Type | Constraints | Description |\n"
        schema += "|--------|------|-------------|-------------|\n"

        for column in table['columns']:
            schema += f"| {column['name']} | {column['type']} | {column['constraints']} | {column['description']} |\n"

        schema += "\n"

    return schema


def api_endpoint_generator():
    st.subheader("API Endpoint Generator")

    framework = st.selectbox("Framework:", ["Express.js", "Flask", "FastAPI", "Django REST", "Spring Boot"])

    st.subheader("Endpoint Configuration")

    endpoint_name = st.text_input("Endpoint Name:", "users")
    base_path = st.text_input("Base Path:", "/api/v1")
    description = st.text_area("Endpoint Description:", "User management endpoints")

    # CRUD operations
    st.subheader("CRUD Operations")
    operations = {
        "GET (List)": st.checkbox("GET /{endpoint} - List all", value=True),
        "GET (Single)": st.checkbox("GET /{endpoint}/:id - Get by ID", value=True),
        "POST": st.checkbox("POST /{endpoint} - Create new", value=True),
        "PUT": st.checkbox("PUT /{endpoint}/:id - Update", value=True),
        "DELETE": st.checkbox("DELETE /{endpoint}/:id - Delete", value=True)
    }

    # Model fields
    st.subheader("Model Fields")
    model_fields = st.text_area(
        "Model fields (name:type, one per line):",
        "id:integer\nname:string\nemail:string\nage:integer\ncreated_at:datetime"
    )

    if st.button("Generate API Endpoints"):
        if framework == "Express.js":
            code = generate_express_endpoints(endpoint_name, base_path, operations, model_fields)
        elif framework == "Flask":
            code = generate_flask_endpoints(endpoint_name, base_path, operations, model_fields)
        elif framework == "FastAPI":
            code = generate_fastapi_endpoints(endpoint_name, base_path, operations, model_fields)
        elif framework == "Django REST":
            code = generate_django_endpoints(endpoint_name, base_path, operations, model_fields)
        elif framework == "Spring Boot":
            code = generate_spring_endpoints(endpoint_name, base_path, operations, model_fields)

        st.subheader(f"Generated {framework} Code:")
        st.code(code, language="python" if framework in ["Flask", "FastAPI",
                                                         "Django REST"] else "javascript" if framework == "Express.js" else "java")
        download_button(code,
                        f"{endpoint_name}_endpoints.{'py' if framework in ['Flask', 'FastAPI', 'Django REST'] else 'js' if framework == 'Express.js' else 'java'}")


def generate_express_endpoints(endpoint_name, base_path, operations, model_fields):
    fields = parse_model_fields(model_fields)

    code = f"""const express = require('express');
const router = express.Router();

// {endpoint_name.title()} endpoints
"""

    if operations.get("GET (List)"):
        code += f"""
// GET {base_path}/{endpoint_name} - List all {endpoint_name}
router.get('/{endpoint_name}', async (req, res) => {{
    try {{
        const {{ page = 1, limit = 10 }} = req.query;

        // TODO: Implement database query
        const {endpoint_name} = await {endpoint_name.title()}.findAll({{
            limit: parseInt(limit),
            offset: (parseInt(page) - 1) * parseInt(limit)
        }});

        res.json({{
            success: true,
            data: {endpoint_name},
            pagination: {{
                page: parseInt(page),
                limit: parseInt(limit)
            }}
        }});
    }} catch (error) {{
        res.status(500).json({{
            success: false,
            error: error.message
        }});
    }}
}});
"""

    if operations.get("GET (Single)"):
        code += f"""
// GET {base_path}/{endpoint_name}/:id - Get {endpoint_name} by ID
router.get('/{endpoint_name}/:id', async (req, res) => {{
    try {{
        const {{ id }} = req.params;

        const {endpoint_name[:-1]} = await {endpoint_name.title()}.findByPk(id);

        if (!{endpoint_name[:-1]}) {{
            return res.status(404).json({{
                success: false,
                error: '{endpoint_name.title()[:-1]} not found'
            }});
        }}

        res.json({{
            success: true,
            data: {endpoint_name[:-1]}
        }});
    }} catch (error) {{
        res.status(500).json({{
            success: false,
            error: error.message
        }});
    }}
}});
"""

    if operations.get("POST"):
        field_validation = ', '.join([f"{field['name']}" for field in fields if field['name'] != 'id'])
        code += f"""
// POST {base_path}/{endpoint_name} - Create new {endpoint_name[:-1]}
router.post('/{endpoint_name}', async (req, res) => {{
    try {{
        const {{ {field_validation} }} = req.body;

        // Validation
        if (!{' || !'.join([field['name'] for field in fields if field['name'] not in ['id', 'created_at']])}) {{
            return res.status(400).json({{
                success: false,
                error: 'Missing required fields'
            }});
        }}

        const new{endpoint_name.title()[:-1]} = await {endpoint_name.title()}.create({{
            {', '.join([field['name'] for field in fields if field['name'] != 'id'])}
        }});

        res.status(201).json({{
            success: true,
            data: new{endpoint_name.title()[:-1]}
        }});
    }} catch (error) {{
        res.status(500).json({{
            success: false,
            error: error.message
        }});
    }}
}});
"""

    code += "\nmodule.exports = router;"

    return code


def generate_flask_endpoints(endpoint_name, base_path, operations, model_fields):
    fields = parse_model_fields(model_fields)

    code = f"""from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
db = SQLAlchemy(app)

# {endpoint_name.title()} model
class {endpoint_name.title()[:-1]}(db.Model):
    __tablename__ = '{endpoint_name}'

"""

    for field in fields:
        if field['type'] == 'integer':
            if field['name'] == 'id':
                code += f"    {field['name']} = db.Column(db.Integer, primary_key=True)\n"
            else:
                code += f"    {field['name']} = db.Column(db.Integer)\n"
        elif field['type'] == 'string':
            code += f"    {field['name']} = db.Column(db.String(255))\n"
        elif field['type'] == 'datetime':
            code += f"    {field['name']} = db.Column(db.DateTime, default=datetime.utcnow)\n"

    code += """
    def to_dict(self):
        return {column.name: getattr(self, column.name) for column in self.__table__.columns}

"""

    if operations.get("GET (List)"):
        code += f"""
@app.route('{base_path}/{endpoint_name}', methods=['GET'])
def get_{endpoint_name}():
    try:
        page = request.args.get('page', 1, type=int)
        limit = request.args.get('limit', 10, type=int)

        {endpoint_name}_query = {endpoint_name.title()[:-1]}.query.paginate(
            page=page, per_page=limit, error_out=False
        )

        return jsonify({{
            'success': True,
            'data': [{endpoint_name[:-1]}.to_dict() for {endpoint_name[:-1]} in {endpoint_name}_query.items],
            'pagination': {{
                'page': page,
                'limit': limit,
                'total': {endpoint_name}_query.total
            }}
        }})
    except Exception as e:
        return jsonify({{'success': False, 'error': str(e)}}), 500
"""

    if operations.get("GET (Single)"):
        code += f"""
@app.route('{base_path}/{endpoint_name}/<int:id>', methods=['GET'])
def get_{endpoint_name[:-1]}(id):
    try:
        {endpoint_name[:-1]} = {endpoint_name.title()[:-1]}.query.get(id)

        if not {endpoint_name[:-1]}:
            return jsonify({{'success': False, 'error': '{endpoint_name.title()[:-1]} not found'}}), 404

        return jsonify({{
            'success': True,
            'data': {endpoint_name[:-1]}.to_dict()
        }})
    except Exception as e:
        return jsonify({{'success': False, 'error': str(e)}}), 500
"""

    if operations.get("POST"):
        code += f"""
@app.route('{base_path}/{endpoint_name}', methods=['POST'])
def create_{endpoint_name[:-1]}():
    try:
        data = request.get_json()

        new_{endpoint_name[:-1]} = {endpoint_name.title()[:-1]}(
            {', '.join([f"{field['name']}=data.get('{field['name']}')" for field in fields if field['name'] != 'id'])}
        )

        db.session.add(new_{endpoint_name[:-1]})
        db.session.commit()

        return jsonify({{
            'success': True,
            'data': new_{endpoint_name[:-1]}.to_dict()
        }}), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({{'success': False, 'error': str(e)}}), 500
"""

    code += """
if __name__ == '__main__':
    app.run(debug=True)
"""

    return code


def generate_fastapi_endpoints(endpoint_name, base_path, operations, model_fields):
    fields = parse_model_fields(model_fields)

    code = f"""from fastapi import FastAPI, HTTPException, Depends, Query
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
import uvicorn

app = FastAPI(title="{endpoint_name.title()} API")

# Pydantic models
class {endpoint_name.title()[:-1]}Base(BaseModel):
"""

    for field in fields:
        if field['name'] != 'id':
            if field['type'] == 'integer':
                code += f"    {field['name']}: int\n"
            elif field['type'] == 'string':
                code += f"    {field['name']}: str\n"
            elif field['type'] == 'datetime':
                code += f"    {field['name']}: Optional[datetime] = None\n"

    code += f"""
class {endpoint_name.title()[:-1]}Create({endpoint_name.title()[:-1]}Base):
    pass

class {endpoint_name.title()[:-1]}Response({endpoint_name.title()[:-1]}Base):
    id: int

    class Config:
        from_attributes = True

"""

    if operations.get("GET (List)"):
        code += f"""
@app.get("{base_path}/{endpoint_name}", response_model=List[{endpoint_name.title()[:-1]}Response])
async def get_{endpoint_name}(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100)
):
    try:
        # TODO: Implement database query
        # This is a placeholder - replace with actual database logic
        {endpoint_name} = []  # Query from database

        return {endpoint_name}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
"""

    if operations.get("GET (Single)"):
        code += f"""
@app.get("{base_path}/{endpoint_name}/{{id}}", response_model={endpoint_name.title()[:-1]}Response)
async def get_{endpoint_name[:-1]}(id: int):
    try:
        # TODO: Implement database query
        {endpoint_name[:-1]} = None  # Query from database

        if not {endpoint_name[:-1]}:
            raise HTTPException(status_code=404, detail="{endpoint_name.title()[:-1]} not found")

        return {endpoint_name[:-1]}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
"""

    if operations.get("POST"):
        code += f"""
@app.post("{base_path}/{endpoint_name}", response_model={endpoint_name.title()[:-1]}Response, status_code=201)
async def create_{endpoint_name[:-1]}({endpoint_name[:-1]}: {endpoint_name.title()[:-1]}Create):
    try:
        # TODO: Implement database insertion
        new_{endpoint_name[:-1]} = None  # Create in database

        return new_{endpoint_name[:-1]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
"""

    code += """
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
"""

    return code


def generate_django_endpoints(endpoint_name, base_path, operations, model_fields):
    # Generate Django REST framework code
    return "# Django REST framework code would be generated here"


def generate_spring_endpoints(endpoint_name, base_path, operations, model_fields):
    # Generate Spring Boot code
    return "// Spring Boot code would be generated here"


def parse_model_fields(model_fields_text):
    fields = []
    for line in model_fields_text.split('\n'):
        if ':' in line and line.strip():
            name, field_type = line.split(':', 1)
            fields.append({
                'name': name.strip(),
                'type': field_type.strip()
            })
    return fields


def database_migration_generator():
    st.subheader("Database Migration Generator")

    migration_type = st.selectbox(
        "Migration Type:",
        ["Create Table", "Add Column", "Drop Column", "Modify Column", "Add Index", "Drop Index"]
    )

    migration_name = st.text_input("Migration Name:", f"{migration_type.lower().replace(' ', '_')}_migration")
    table_name = st.text_input("Table Name:", "users")

    if migration_type == "Create Table":
        columns_definition = st.text_area(
            "Columns (name:type:constraints, one per line):",
            "id:INT:PRIMARY KEY AUTO_INCREMENT\nname:VARCHAR(255):NOT NULL\nemail:VARCHAR(255):UNIQUE NOT NULL\ncreated_at:TIMESTAMP:DEFAULT CURRENT_TIMESTAMP"
        )
    elif migration_type == "Add Column":
        column_name = st.text_input("Column Name:", "new_column")
        column_type = st.text_input("Column Type:", "VARCHAR(255)")
        column_constraints = st.text_input("Constraints:", "NOT NULL")
    elif migration_type == "Drop Column":
        column_name = st.text_input("Column Name to Drop:", "old_column")
    elif migration_type == "Modify Column":
        column_name = st.text_input("Column Name:", "existing_column")
        new_column_type = st.text_input("New Column Type:", "TEXT")
        new_constraints = st.text_input("New Constraints:", "NOT NULL")

    if st.button("Generate Migration"):
        migration_code = generate_migration_code(migration_type, migration_name, table_name, locals())

        st.subheader("Generated Migration:")
        st.code(migration_code, language="sql")
        download_button(migration_code, f"{migration_name}.sql")


def generate_migration_code(migration_type, migration_name, table_name, params):
    timestamp = "20231201000000"  # Placeholder timestamp

    code = f"-- Migration: {migration_name}\n"
    code += f"-- Created: {timestamp}\n\n"

    if migration_type == "Create Table":
        columns = []
        for line in params.get('columns_definition', '').split('\n'):
            if ':' in line and line.strip():
                parts = line.split(':')
                if len(parts) >= 2:
                    name, col_type = parts[0].strip(), parts[1].strip()
                    constraints = parts[2].strip() if len(parts) > 2 else ""
                    column_def = f"    {name} {col_type}"
                    if constraints:
                        column_def += f" {constraints}"
                    columns.append(column_def)

        code += f"-- UP\nCREATE TABLE {table_name} (\n"
        code += ',\n'.join(columns)
        code += "\n);\n\n"
        code += f"-- DOWN\nDROP TABLE IF EXISTS {table_name};\n"

    elif migration_type == "Add Column":
        col_name = params.get('column_name', '')
        col_type = params.get('column_type', '')
        constraints = params.get('column_constraints', '')

        code += f"-- UP\nALTER TABLE {table_name}\nADD COLUMN {col_name} {col_type}"
        if constraints:
            code += f" {constraints}"
        code += ";\n\n"
        code += f"-- DOWN\nALTER TABLE {table_name}\nDROP COLUMN {col_name};\n"

    elif migration_type == "Drop Column":
        col_name = params.get('column_name', '')

        code += f"-- UP\nALTER TABLE {table_name}\nDROP COLUMN {col_name};\n\n"
        code += f"-- DOWN\n-- Note: Add back the column definition\n"
        code += f"-- ALTER TABLE {table_name}\n-- ADD COLUMN {col_name} [TYPE] [CONSTRAINTS];\n"

    return code


def orm_model_generator():
    st.subheader("ORM Model Generator")

    orm_framework = st.selectbox(
        "ORM Framework:",
        ["SQLAlchemy (Python)", "Sequelize (Node.js)", "Eloquent (Laravel)", "Django ORM", "TypeORM (TypeScript)"]
    )

    model_name = st.text_input("Model Name:", "User")
    table_name = st.text_input("Table Name:", "users")

    st.subheader("Model Fields")
    fields_definition = st.text_area(
        "Fields (name:type:options, one per line):",
        "id:integer:primary_key,auto_increment\nname:string:required,max_length=255\nemail:string:unique,required\nage:integer:nullable\ncreated_at:datetime:auto_now_add"
    )

    # Relationships
    st.subheader("Relationships")
    relationships = st.text_area(
        "Relationships (type:model:foreign_key, one per line):",
        "has_many:Post:user_id\nbelongs_to:Profile:user_id"
    )

    if st.button("Generate ORM Model"):
        model_code = generate_orm_model(orm_framework, model_name, table_name, fields_definition, relationships)

        st.subheader(f"Generated {orm_framework} Model:")
        language = "python" if "Python" in orm_framework or "Django" in orm_framework else "javascript" if "Node.js" in orm_framework or "TypeScript" in orm_framework else "php"
        st.code(model_code, language=language)

        file_extension = "py" if "Python" in orm_framework or "Django" in orm_framework else "js" if "Node.js" in orm_framework or "TypeScript" in orm_framework else "php"
        download_button(model_code, f"{model_name.lower()}.{file_extension}")


def generate_orm_model(framework, model_name, table_name, fields_def, relationships_def):
    if "SQLAlchemy" in framework:
        return generate_sqlalchemy_model(model_name, table_name, fields_def, relationships_def)
    elif "Sequelize" in framework:
        return generate_sequelize_model(model_name, table_name, fields_def, relationships_def)
    elif "Django" in framework:
        return generate_django_model(model_name, table_name, fields_def, relationships_def)
    elif "TypeORM" in framework:
        return generate_typeorm_model(model_name, table_name, fields_def, relationships_def)
    else:
        return "# Model generation for this framework is not implemented yet"


def generate_sqlalchemy_model(model_name, table_name, fields_def, relationships_def):
    code = f"""from sqlalchemy import Column, Integer, String, DateTime, Text, Boolean, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()

class {model_name}(Base):
    __tablename__ = '{table_name}'

"""

    # Parse fields
    for line in fields_def.split('\n'):
        if ':' in line and line.strip():
            parts = line.split(':')
            if len(parts) >= 2:
                field_name = parts[0].strip()
                field_type = parts[1].strip()
                options = parts[2].strip() if len(parts) > 2 else ""

                sqlalchemy_type = {
                    'integer': 'Integer',
                    'string': 'String(255)',
                    'text': 'Text',
                    'datetime': 'DateTime',
                    'boolean': 'Boolean'
                }.get(field_type, 'String(255)')

                column_def = f"    {field_name} = Column({sqlalchemy_type}"

                if 'primary_key' in options:
                    column_def += ", primary_key=True"
                if 'auto_increment' in options and field_type == 'integer':
                    column_def += ", autoincrement=True"
                if 'unique' in options:
                    column_def += ", unique=True"
                if 'required' in options:
                    column_def += ", nullable=False"
                if 'nullable' in options:
                    column_def += ", nullable=True"
                if 'auto_now_add' in options:
                    column_def += ", default=datetime.utcnow"

                column_def += ")"
                code += column_def + "\n"

    # Parse relationships
    if relationships_def.strip():
        code += "\n    # Relationships\n"
        for line in relationships_def.split('\n'):
            if ':' in line and line.strip():
                parts = line.split(':')
                if len(parts) >= 2:
                    rel_type = parts[0].strip()
                    rel_model = parts[1].strip()
                    foreign_key = parts[2].strip() if len(parts) > 2 else ""

                    if rel_type == "has_many":
                        code += f"    {rel_model.lower()}s = relationship('{rel_model}', back_populates='{model_name.lower()}')\n"
                    elif rel_type == "belongs_to":
                        code += f"    {rel_model.lower()}_id = Column(Integer, ForeignKey('{rel_model.lower()}s.id'))\n"
                        code += f"    {rel_model.lower()} = relationship('{rel_model}', back_populates='{model_name.lower()}s')\n"

    code += f"""
    def __repr__(self):
        return f"<{model_name}(id={{self.id}})>"

    def to_dict(self):
        return {{column.name: getattr(self, column.name) for column in self.__table__.columns}}
"""

    return code


def generate_sequelize_model(model_name, table_name, fields_def, relationships_def):
    code = f"""const {{ DataTypes }} = require('sequelize');
const sequelize = require('../database'); // Adjust import path

const {model_name} = sequelize.define('{model_name}', {{
"""

    # Parse fields
    field_definitions = []
    for line in fields_def.split('\n'):
        if ':' in line and line.strip():
            parts = line.split(':')
            if len(parts) >= 2:
                field_name = parts[0].strip()
                field_type = parts[1].strip()
                options = parts[2].strip() if len(parts) > 2 else ""

                sequelize_type = {
                    'integer': 'DataTypes.INTEGER',
                    'string': 'DataTypes.STRING',
                    'text': 'DataTypes.TEXT',
                    'datetime': 'DataTypes.DATE',
                    'boolean': 'DataTypes.BOOLEAN'
                }.get(field_type, 'DataTypes.STRING')

                field_def = f"  {field_name}: {{\n    type: {sequelize_type}"

                if 'primary_key' in options:
                    field_def += ",\n    primaryKey: true"
                if 'auto_increment' in options:
                    field_def += ",\n    autoIncrement: true"
                if 'unique' in options:
                    field_def += ",\n    unique: true"
                if 'required' in options:
                    field_def += ",\n    allowNull: false"
                if 'nullable' in options:
                    field_def += ",\n    allowNull: true"

                field_def += "\n  }"
                field_definitions.append(field_def)

    code += ',\n'.join(field_definitions)
    code += f"""
}}, {{
  sequelize,
  modelName: '{model_name}',
  tableName: '{table_name}',
  timestamps: true
}});

module.exports = {model_name};
"""

    return code


def generate_django_model(model_name, table_name, fields_def, relationships_def):
    code = f"""from django.db import models
from django.utils import timezone

class {model_name}(models.Model):
"""

    # Parse fields
    for line in fields_def.split('\n'):
        if ':' in line and line.strip():
            parts = line.split(':')
            if len(parts) >= 2:
                field_name = parts[0].strip()
                field_type = parts[1].strip()
                options = parts[2].strip() if len(parts) > 2 else ""

                if field_name == 'id' and 'primary_key' in options:
                    continue  # Django auto-creates id field

                django_field = {
                    'integer': 'models.IntegerField',
                    'string': 'models.CharField',
                    'text': 'models.TextField',
                    'datetime': 'models.DateTimeField',
                    'boolean': 'models.BooleanField'
                }.get(field_type, 'models.CharField')

                field_def = f"    {field_name} = {django_field}("

                field_options = []
                if field_type == 'string' and 'max_length' not in options:
                    field_options.append("max_length=255")
                if 'unique' in options:
                    field_options.append("unique=True")
                if 'required' not in options and 'nullable' in options:
                    field_options.append("null=True, blank=True")
                if 'auto_now_add' in options:
                    field_options.append("auto_now_add=True")

                if field_options:
                    field_def += ', '.join(field_options)

                field_def += ")"
                code += field_def + "\n"

    code += f"""
    class Meta:
        db_table = '{table_name}'

    def __str__(self):
        return f"{model_name} {{self.pk}}"
"""

    return code


def generate_typeorm_model(model_name, table_name, fields_def, relationships_def):
    code = f"""import {{ Entity, PrimaryGeneratedColumn, Column, CreateDateColumn, UpdateDateColumn }} from 'typeorm';

@Entity('{table_name}')
export class {model_name} {{
"""

    # Parse fields
    for line in fields_def.split('\n'):
        if ':' in line and line.strip():
            parts = line.split(':')
            if len(parts) >= 2:
                field_name = parts[0].strip()
                field_type = parts[1].strip()
                options = parts[2].strip() if len(parts) > 2 else ""

                if field_name == 'id' and 'primary_key' in options:
                    code += "  @PrimaryGeneratedColumn()\n"
                    code += "  id: number;\n\n"
                    continue

                typeorm_type = {
                    'integer': 'number',
                    'string': 'string',
                    'text': 'string',
                    'datetime': 'Date',
                    'boolean': 'boolean'
                }.get(field_type, 'string')

                column_options = []
                if field_type == 'string':
                    column_options.append("length: 255")
                if 'unique' in options:
                    column_options.append("unique: true")
                if 'nullable' in options:
                    column_options.append("nullable: true")

                if 'auto_now_add' in options:
                    code += "  @CreateDateColumn()\n"
                    code += f"  {field_name}: Date;\n\n"
                else:
                    if column_options:
                        code += f"  @Column({{ {', '.join(column_options)} }})\n"
                    else:
                        code += "  @Column()\n"
                    code += f"  {field_name}: {typeorm_type};\n\n"

    code += "}\n"

    return code


def connection_string_builder():
    st.subheader("Database Connection String Builder")

    db_type = st.selectbox(
        "Database Type:",
        ["MySQL", "PostgreSQL", "SQL Server", "MongoDB", "SQLite", "Oracle", "Redis"]
    )

    if db_type in ["MySQL", "PostgreSQL", "SQL Server", "Oracle"]:
        col1, col2 = st.columns(2)

        with col1:
            host = st.text_input("Host:", "localhost")
            port = st.number_input("Port:",
                                   value=3306 if db_type == "MySQL" else 5432 if db_type == "PostgreSQL" else 1433)
            database = st.text_input("Database Name:", "myapp_db")

        with col2:
            username = st.text_input("Username:",
                                     "root" if db_type == "MySQL" else "postgres" if db_type == "PostgreSQL" else "sa")
            password = st.text_input("Password:", type="password")

        # Additional options
        st.subheader("Additional Options")

        if db_type == "MySQL":
            charset = st.selectbox("Charset:", ["utf8mb4", "utf8", "latin1"])
            ssl_mode = st.selectbox("SSL Mode:", ["DISABLED", "PREFERRED", "REQUIRED"])

        elif db_type == "PostgreSQL":
            ssl_mode = st.selectbox("SSL Mode:", ["disable", "allow", "prefer", "require"])
            schema = st.text_input("Schema:", "public")

        elif db_type == "SQL Server":
            encrypt = st.checkbox("Encrypt Connection", value=True)
            trust_cert = st.checkbox("Trust Server Certificate")

    elif db_type == "MongoDB":
        host = st.text_input("Host:", "localhost")
        port = st.number_input("Port:", value=27017)
        database = st.text_input("Database Name:", "myapp_db")
        username = st.text_input("Username (optional):")
        password = st.text_input("Password (optional):", type="password")

        auth_source = st.text_input("Auth Source:", "admin")
        replica_set = st.text_input("Replica Set (optional):")

    elif db_type == "SQLite":
        file_path = st.text_input("Database File Path:", "./database.sqlite")

    elif db_type == "Redis":
        host = st.text_input("Host:", "localhost")
        port = st.number_input("Port:", value=6379)
        password = st.text_input("Password (optional):", type="password")
        database = st.number_input("Database Number:", value=0, min_value=0, max_value=15)

    if st.button("Generate Connection String"):
        connection_string = generate_connection_string(db_type, locals())

        st.subheader("Generated Connection String:")
        st.code(connection_string)

        # Also generate environment variable format
        env_format = f"DATABASE_URL={connection_string}"

        st.subheader("Environment Variable Format:")
        st.code(env_format)

        # Language-specific examples
        st.subheader("Language-Specific Examples:")

        examples = generate_language_examples(db_type, connection_string)

        for lang, example in examples.items():
            with st.expander(f"{lang} Example"):
                st.code(example, language=lang.lower())

        download_button(f"{connection_string}\n\n{env_format}\n\n" + "\n\n".join(
            [f"# {lang}\n{example}" for lang, example in examples.items()]), "connection_config.txt")


def generate_connection_string(db_type, params):
    if db_type == "MySQL":
        conn_str = f"mysql://{params['username']}:{params['password']}@{params['host']}:{params['port']}/{params['database']}"

        options = []
        if params.get('charset'):
            options.append(f"charset={params['charset']}")
        if params.get('ssl_mode'):
            options.append(f"sslmode={params['ssl_mode']}")

        if options:
            conn_str += "?" + "&".join(options)

        return conn_str

    elif db_type == "PostgreSQL":
        conn_str = f"postgresql://{params['username']}:{params['password']}@{params['host']}:{params['port']}/{params['database']}"

        options = []
        if params.get('ssl_mode'):
            options.append(f"sslmode={params['ssl_mode']}")
        if params.get('schema'):
            options.append(f"currentSchema={params['schema']}")

        if options:
            conn_str += "?" + "&".join(options)

        return conn_str

    elif db_type == "SQL Server":
        conn_str = f"mssql://{params['username']}:{params['password']}@{params['host']}:{params['port']}/{params['database']}"

        options = []
        if params.get('encrypt'):
            options.append("encrypt=true")
        if params.get('trust_cert'):
            options.append("trustServerCertificate=true")

        if options:
            conn_str += "?" + "&".join(options)

        return conn_str

    elif db_type == "MongoDB":
        if params['username'] and params['password']:
            conn_str = f"mongodb://{params['username']}:{params['password']}@{params['host']}:{params['port']}/{params['database']}"
        else:
            conn_str = f"mongodb://{params['host']}:{params['port']}/{params['database']}"

        options = []
        if params.get('auth_source'):
            options.append(f"authSource={params['auth_source']}")
        if params.get('replica_set'):
            options.append(f"replicaSet={params['replica_set']}")

        if options:
            conn_str += "?" + "&".join(options)

        return conn_str

    elif db_type == "SQLite":
        return f"sqlite:///{params['file_path']}"

    elif db_type == "Redis":
        if params['password']:
            return f"redis://:{params['password']}@{params['host']}:{params['port']}/{params['database']}"
        else:
            return f"redis://{params['host']}:{params['port']}/{params['database']}"

    return "Connection string generation not implemented for this database type"


def generate_language_examples(db_type, connection_string):
    examples = {}

    if db_type in ["MySQL", "PostgreSQL", "SQL Server"]:
        examples["Python"] = f"""import os
from sqlalchemy import create_engine

# Using environment variable
DATABASE_URL = os.getenv('DATABASE_URL', '{connection_string}')
engine = create_engine(DATABASE_URL)

# Using individual parameters
import psycopg2  # for PostgreSQL
# import mysql.connector  # for MySQL

conn = psycopg2.connect(
    host="localhost",
    database="myapp_db",
    user="username",
    password="password"
)"""

        examples["Node.js"] = f"""const {{ Sequelize }} = require('sequelize');

// Using connection string
const sequelize = new Sequelize('{connection_string}');

// Using individual parameters
const sequelize = new Sequelize('database', 'username', 'password', {{
  host: 'localhost',
  dialect: '{"mysql" if db_type == "MySQL" else "postgres" if db_type == "PostgreSQL" else "mssql"}'
}});"""

        examples["Java"] = f"""// JDBC Connection String
String url = "jdbc:{"mysql" if db_type == "MySQL" else "postgresql" if db_type == "PostgreSQL" else "sqlserver"}://localhost:3306/myapp_db";
String username = "root";
String password = "password";

Connection connection = DriverManager.getConnection(url, username, password);"""

    elif db_type == "MongoDB":
        examples["Python"] = f"""from pymongo import MongoClient

# Using connection string
client = MongoClient('{connection_string}')

# Using individual parameters
client = MongoClient('localhost', 27017)
db = client['myapp_db']"""

        examples["Node.js"] = f"""const {{ MongoClient }} = require('mongodb');

// Using connection string
const client = new MongoClient('{connection_string}');

// Using individual parameters
const client = new MongoClient('mongodb://localhost:27017');"""

    elif db_type == "Redis":
        examples["Python"] = f"""import redis

# Using connection string
r = redis.from_url('{connection_string}')

# Using individual parameters
r = redis.Redis(host='localhost', port=6379, db=0)"""

        examples["Node.js"] = f"""const redis = require('redis');

// Using connection string
const client = redis.createClient({{
  url: '{connection_string}'
}});

// Using individual parameters
const client = redis.createClient({{
  host: 'localhost',
  port: 6379
}});"""

    return examples
