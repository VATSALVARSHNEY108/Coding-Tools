import streamlit as st
import json
import requests
import urllib.parse
from utils.helpers import download_button


def render_tools():
    st.header("🔌 API & Integration Tools")

    tool_tabs = st.tabs([
        "API Tester", "Webhook Simulator", "OpenAPI Generator",
        "GraphQL Query Builder", "Postman Collection Generator", "API Documentation Generator"
    ])

    with tool_tabs[0]:
        api_tester()

    with tool_tabs[1]:
        webhook_simulator()

    with tool_tabs[2]:
        openapi_generator()

    with tool_tabs[3]:
        graphql_builder()

    with tool_tabs[4]:
        postman_generator()

    with tool_tabs[5]:
        api_docs_generator()


def api_tester():
    st.subheader("API Request Tester")

    col1, col2 = st.columns([2, 1])

    with col1:
        url = st.text_input("API Endpoint URL:", placeholder="https://api.example.com/users")

    with col2:
        method = st.selectbox("HTTP Method:", ["GET", "POST", "PUT", "DELETE", "PATCH", "HEAD", "OPTIONS"])

    # Headers section
    st.subheader("Headers")
    headers_input = st.text_area(
        "Request Headers (JSON format):",
        value='{\n  "Content-Type": "application/json",\n  "Authorization": "Bearer your-token"\n}',
        height=100
    )

    # Parameters section
    if method == "GET":
        st.subheader("Query Parameters")
        params_input = st.text_area(
            "Query Parameters (JSON format):",
            value='{\n  "page": 1,\n  "limit": 10\n}',
            height=80
        )

    # Request body section
    if method in ["POST", "PUT", "PATCH"]:
        st.subheader("Request Body")
        body_type = st.selectbox("Body Type:", ["JSON", "Form Data", "Raw Text"])

        if body_type == "JSON":
            body_input = st.text_area(
                "Request Body (JSON):",
                value='{\n  "name": "John Doe",\n  "email": "john@example.com"\n}',
                height=150
            )
        elif body_type == "Form Data":
            body_input = st.text_area(
                "Form Data (key=value, one per line):",
                placeholder="name=John Doe\nemail=john@example.com",
                height=100
            )
        else:
            body_input = st.text_area("Raw Body:", height=100)

    # Authentication section
    st.subheader("Authentication")
    auth_type = st.selectbox("Authentication Type:", ["None", "Bearer Token", "Basic Auth", "API Key"])

    if auth_type == "Bearer Token":
        token = st.text_input("Token:", type="password")
    elif auth_type == "Basic Auth":
        username = st.text_input("Username:")
        password = st.text_input("Password:", type="password")
    elif auth_type == "API Key":
        api_key_header = st.text_input("API Key Header Name:", value="X-API-Key")
        api_key_value = st.text_input("API Key Value:", type="password")

    if st.button("Send Request", type="primary"):
        if not url:
            st.error("Please enter an API endpoint URL")
            return

        try:
            # Parse headers
            headers = {}
            if headers_input.strip():
                headers = json.loads(headers_input)

            # Add authentication headers
            if auth_type == "Bearer Token" and token:
                headers["Authorization"] = f"Bearer {token}"
            elif auth_type == "Basic Auth" and username and password:
                import base64
                credentials = base64.b64encode(f"{username}:{password}".encode()).decode()
                headers["Authorization"] = f"Basic {credentials}"
            elif auth_type == "API Key" and api_key_header and api_key_value:
                headers[api_key_header] = api_key_value

            # Prepare request parameters
            request_params = {
                'method': method,
                'url': url,
                'headers': headers,
                'timeout': 30
            }

            # Add query parameters for GET requests
            if method == "GET" and 'params_input' in locals() and params_input.strip():
                request_params['params'] = json.loads(params_input)

            # Add request body for POST/PUT/PATCH
            if method in ["POST", "PUT", "PATCH"] and 'body_input' in locals() and body_input.strip():
                if body_type == "JSON":
                    request_params['json'] = json.loads(body_input)
                elif body_type == "Form Data":
                    form_data = {}
                    for line in body_input.split('\n'):
                        if '=' in line:
                            key, value = line.split('=', 1)
                            form_data[key.strip()] = value.strip()
                    request_params['data'] = form_data
                else:
                    request_params['data'] = body_input

            # Make the request
            response = requests.request(**request_params)

            # Display response
            st.subheader("Response")

            col1, col2, col3 = st.columns(3)
            with col1:
                status_color = "success" if 200 <= response.status_code < 300 else "error" if response.status_code >= 400 else "warning"
                getattr(st, status_color)(f"Status: {response.status_code}")

            with col2:
                st.info(f"Time: {response.elapsed.total_seconds():.3f}s")

            with col3:
                st.info(f"Size: {len(response.content)} bytes")

            # Response headers
            st.subheader("Response Headers")
            st.json(dict(response.headers))

            # Response body
            st.subheader("Response Body")
            try:
                response_json = response.json()
                st.json(response_json)
                download_button(json.dumps(response_json, indent=2), "api_response.json")
            except:
                st.code(response.text)
                download_button(response.text, "api_response.txt")

        except json.JSONDecodeError as e:
            st.error(f"JSON parsing error: {str(e)}")
        except requests.exceptions.RequestException as e:
            st.error(f"Request failed: {str(e)}")
        except Exception as e:
            st.error(f"Error: {str(e)}")


def webhook_simulator():
    st.subheader("Webhook Simulator")

    st.info("This tool helps you test webhook payloads and simulate webhook events")

    webhook_type = st.selectbox(
        "Webhook Type:",
        ["GitHub", "GitLab", "Stripe", "PayPal", "Slack", "Discord", "Custom"]
    )

    if webhook_type == "GitHub":
        event_type = st.selectbox("GitHub Event:", ["push", "pull_request", "issues", "release"])
        payload = generate_github_webhook_payload(event_type)
    elif webhook_type == "GitLab":
        event_type = st.selectbox("GitLab Event:", ["push", "merge_request", "issue", "pipeline"])
        payload = generate_gitlab_webhook_payload(event_type)
    elif webhook_type == "Stripe":
        event_type = st.selectbox("Stripe Event:", ["payment_intent.succeeded", "customer.created", "invoice.paid"])
        payload = generate_stripe_webhook_payload(event_type)
    else:
        payload = '{\n  "event": "custom.event",\n  "data": {\n    "message": "Hello, World!"\n  }\n}'

    st.subheader("Webhook Payload")
    edited_payload = st.text_area("Edit payload:", value=payload, height=300)

    col1, col2 = st.columns(2)

    with col1:
        webhook_url = st.text_input("Webhook URL:", placeholder="https://your-app.com/webhook")

    with col2:
        secret = st.text_input("Webhook Secret (optional):", type="password")

    if st.button("Send Webhook"):
        if not webhook_url:
            st.error("Please enter a webhook URL")
            return

        try:
            headers = {"Content-Type": "application/json"}

            # Add signature if secret is provided
            if secret:
                import hmac
                import hashlib
                signature = hmac.new(
                    secret.encode(),
                    edited_payload.encode(),
                    hashlib.sha256
                ).hexdigest()
                headers["X-Hub-Signature-256"] = f"sha256={signature}"

            response = requests.post(
                webhook_url,
                data=edited_payload,
                headers=headers,
                timeout=10
            )

            st.success(f"Webhook sent! Status: {response.status_code}")
            st.code(response.text)

        except Exception as e:
            st.error(f"Failed to send webhook: {str(e)}")


def generate_github_webhook_payload(event_type):
    if event_type == "push":
        return """{
  "ref": "refs/heads/main",
  "before": "abc123",
  "after": "def456",
  "repository": {
    "name": "my-repo",
    "full_name": "user/my-repo",
    "private": false
  },
  "pusher": {
    "name": "developer",
    "email": "dev@example.com"
  },
  "commits": [
    {
      "id": "def456",
      "message": "Add new feature",
      "author": {
        "name": "Developer",
        "email": "dev@example.com"
      }
    }
  ]
}"""
    elif event_type == "pull_request":
        return """{
  "action": "opened",
  "number": 1,
  "pull_request": {
    "title": "Add new feature",
    "body": "This PR adds a new feature",
    "state": "open",
    "head": {
      "ref": "feature-branch",
      "sha": "abc123"
    },
    "base": {
      "ref": "main",
      "sha": "def456"
    }
  }
}"""
    return "{}"


def generate_gitlab_webhook_payload(event_type):
    if event_type == "push":
        return """{
  "object_kind": "push",
  "event_name": "push",
  "before": "abc123",
  "after": "def456",
  "ref": "refs/heads/main",
  "project": {
    "name": "My Project",
    "path_with_namespace": "user/my-project"
  },
  "commits": [
    {
      "id": "def456",
      "message": "Add new feature",
      "author": {
        "name": "Developer",
        "email": "dev@example.com"
      }
    }
  ]
}"""
    return "{}"


def generate_stripe_webhook_payload(event_type):
    if event_type == "payment_intent.succeeded":
        return """{
  "id": "evt_1234567890",
  "object": "event",
  "api_version": "2020-08-27",
  "created": 1609459200,
  "data": {
    "object": {
      "id": "pi_1234567890",
      "object": "payment_intent",
      "amount": 2000,
      "currency": "usd",
      "status": "succeeded"
    }
  },
  "livemode": false,
  "pending_webhooks": 1,
  "request": {
    "id": "req_1234567890",
    "idempotency_key": null
  },
  "type": "payment_intent.succeeded"
}"""
    return "{}"


def openapi_generator():
    st.subheader("OpenAPI/Swagger Specification Generator")

    # Basic API information
    col1, col2 = st.columns(2)

    with col1:
        api_title = st.text_input("API Title:", "My API")
        api_version = st.text_input("API Version:", "1.0.0")
        api_description = st.text_area("API Description:", "A sample API")

    with col2:
        server_url = st.text_input("Server URL:", "https://api.example.com")
        contact_email = st.text_input("Contact Email:")
        license_name = st.text_input("License:", "MIT")

    # Endpoints
    st.subheader("API Endpoints")

    endpoints = []
    num_endpoints = st.number_input("Number of endpoints:", min_value=1, max_value=10, value=2)

    for i in range(num_endpoints):
        with st.expander(f"Endpoint {i + 1}"):
            path = st.text_input(f"Path:", f"/users", key=f"path_{i}")
            method = st.selectbox(f"Method:", ["GET", "POST", "PUT", "DELETE"], key=f"method_{i}")
            summary = st.text_input(f"Summary:", f"Get users", key=f"summary_{i}")
            description = st.text_area(f"Description:", key=f"desc_{i}")

            # Parameters
            if method == "GET":
                params = st.text_area(f"Query Parameters (name:type:description, one per line):",
                                      "page:integer:Page number\nlimit:integer:Items per page",
                                      key=f"params_{i}")

            # Request body for POST/PUT
            if method in ["POST", "PUT"]:
                request_body = st.text_area(f"Request Body Schema (JSON):",
                                            '{"name": "string", "email": "string"}',
                                            key=f"body_{i}")

            # Response
            response_schema = st.text_area(f"Response Schema (JSON):",
                                           '{"id": "integer", "name": "string", "email": "string"}',
                                           key=f"response_{i}")

            endpoints.append({
                'path': path,
                'method': method.lower(),
                'summary': summary,
                'description': description,
                'parameters': params if method == "GET" and 'params' in locals() else None,
                'request_body': request_body if method in ["POST", "PUT"] and 'request_body' in locals() else None,
                'response_schema': response_schema
            })

    if st.button("Generate OpenAPI Specification"):
        openapi_spec = generate_openapi_spec(
            api_title, api_version, api_description, server_url,
            contact_email, license_name, endpoints
        )

        st.subheader("Generated OpenAPI Specification:")
        st.code(openapi_spec, language="yaml")
        download_button(openapi_spec, "openapi.yaml")


def generate_openapi_spec(title, version, description, server_url, contact_email, license_name, endpoints):
    spec = f"""openapi: 3.0.3
info:
  title: {title}
  description: {description}
  version: {version}
  contact:
    email: {contact_email}
  license:
    name: {license_name}
servers:
  - url: {server_url}
    description: Production server

paths:
"""

    for endpoint in endpoints:
        spec += f"""  {endpoint['path']}:
    {endpoint['method']}:
      summary: {endpoint['summary']}
      description: {endpoint['description']}
"""

        # Add parameters
        if endpoint['parameters']:
            spec += "      parameters:\n"
            for param in endpoint['parameters'].split('\n'):
                if ':' in param:
                    parts = param.split(':')
                    if len(parts) >= 3:
                        name, param_type, desc = parts[0], parts[1], ':'.join(parts[2:])
                        spec += f"""        - name: {name}
          in: query
          schema:
            type: {param_type}
          description: {desc}
"""

        # Add request body
        if endpoint['request_body']:
            spec += """      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              properties:
"""
            try:
                body_schema = json.loads(endpoint['request_body'])
                for prop, prop_type in body_schema.items():
                    spec += f"""                {prop}:
                  type: {prop_type}
"""
            except:
                pass

        # Add responses
        spec += """      responses:
        '200':
          description: Successful response
          content:
            application/json:
              schema:
                type: object
                properties:
"""

        try:
            response_schema = json.loads(endpoint['response_schema'])
            for prop, prop_type in response_schema.items():
                spec += f"""                  {prop}:
                    type: {prop_type}
"""
        except:
            pass

        spec += """        '400':
          description: Bad request
        '500':
          description: Internal server error

"""

    return spec


def graphql_builder():
    st.subheader("GraphQL Query Builder")

    query_type = st.selectbox("Query Type:", ["Query", "Mutation", "Subscription"])

    if query_type == "Query":
        st.subheader("Build GraphQL Query")

        # Query name
        query_name = st.text_input("Query Name:", "getUsers")

        # Arguments
        st.subheader("Arguments")
        args_input = st.text_area(
            "Arguments (name: type = default, one per line):",
            "first: Int = 10\nafter: String",
            height=100
        )

        # Fields
        st.subheader("Fields to Return")
        fields_input = st.text_area(
            "Fields (one per line, use spaces for nesting):",
            """id
name
email
profile {
  avatar
  bio
}
posts {
  id
  title
  createdAt
}""",
            height=200
        )

        if st.button("Generate Query"):
            query = build_graphql_query(query_name, args_input, fields_input, query_type)
            st.subheader("Generated GraphQL Query:")
            st.code(query, language="graphql")
            download_button(query, "query.graphql")

    elif query_type == "Mutation":
        st.subheader("Build GraphQL Mutation")

        mutation_name = st.text_input("Mutation Name:", "createUser")

        # Input variables
        input_vars = st.text_area(
            "Input Variables:",
            "$name: String!\n$email: String!",
            height=100
        )

        # Mutation arguments
        mutation_args = st.text_input("Mutation Arguments:", "name: $name, email: $email")

        # Return fields
        return_fields = st.text_area(
            "Return Fields:",
            """id
name
email
createdAt""",
            height=100
        )

        if st.button("Generate Mutation"):
            mutation = build_graphql_mutation(mutation_name, input_vars, mutation_args, return_fields)
            st.subheader("Generated GraphQL Mutation:")
            st.code(mutation, language="graphql")
            download_button(mutation, "mutation.graphql")


def build_graphql_query(query_name, args_input, fields_input, query_type):
    # Parse arguments
    args = []
    for line in args_input.split('\n'):
        if ':' in line and line.strip():
            args.append(line.strip())

    # Build query
    query = f"{query_type.lower()} "

    if args:
        query += "(" + ", ".join(f"${arg}" for arg in args) + ") "

    query += "{\n"

    # Add query name with arguments
    query += f"  {query_name}"

    if args:
        arg_values = []
        for arg in args:
            name = arg.split(':')[0].strip()
            arg_values.append(f"{name}: ${name}")
        query += "(" + ", ".join(arg_values) + ")"

    query += " {\n"

    # Add fields
    for line in fields_input.split('\n'):
        if line.strip():
            indent = "    " + "  " * (len(line) - len(line.lstrip())) // 2
            field = line.strip()
            if '{' in field:
                query += f"{indent}{field}\n"
            elif field.endswith('}'):
                query += f"{indent}{field}\n"
            else:
                query += f"{indent}{field}\n"

    query += "  }\n}\n"

    return query


def build_graphql_mutation(mutation_name, input_vars, mutation_args, return_fields):
    mutation = "mutation "

    if input_vars.strip():
        vars_list = [var.strip() for var in input_vars.split('\n') if var.strip()]
        mutation += "(" + ", ".join(vars_list) + ") "

    mutation += "{\n"
    mutation += f"  {mutation_name}({mutation_args}) {{\n"

    for field in return_fields.split('\n'):
        if field.strip():
            mutation += f"    {field.strip()}\n"

    mutation += "  }\n}\n"

    return mutation


def postman_generator():
    st.subheader("Postman Collection Generator")

    # Collection info
    collection_name = st.text_input("Collection Name:", "My API Collection")
    collection_description = st.text_area("Collection Description:", "API endpoints for my application")

    # Base URL
    base_url = st.text_input("Base URL:", "https://api.example.com")

    # Requests
    st.subheader("API Requests")

    requests_data = []
    num_requests = st.number_input("Number of requests:", min_value=1, max_value=15, value=3)

    for i in range(num_requests):
        with st.expander(f"Request {i + 1}"):
            req_name = st.text_input("Request Name:", f"Get Users", key=f"req_name_{i}")
            req_method = st.selectbox("Method:", ["GET", "POST", "PUT", "DELETE"], key=f"req_method_{i}")
            req_path = st.text_input("Path:", "/users", key=f"req_path_{i}")

            # Headers
            req_headers = st.text_area("Headers (key:value, one per line):",
                                       "Content-Type:application/json\nAuthorization:Bearer {{token}}",
                                       key=f"req_headers_{i}")

            # Body for POST/PUT
            req_body = ""
            if req_method in ["POST", "PUT"]:
                req_body = st.text_area("Request Body:",
                                        '{\n  "name": "{{name}}",\n  "email": "{{email}}"\n}',
                                        key=f"req_body_{i}")

            # Tests
            req_tests = st.text_area("Tests (JavaScript):",
                                     'pm.test("Status code is 200", function () {\n    pm.response.to.have.status(200);\n});',
                                     key=f"req_tests_{i}")

            requests_data.append({
                'name': req_name,
                'method': req_method,
                'path': req_path,
                'headers': req_headers,
                'body': req_body,
                'tests': req_tests
            })

    if st.button("Generate Postman Collection"):
        collection = generate_postman_collection(collection_name, collection_description, base_url, requests_data)

        st.subheader("Generated Postman Collection:")
        st.code(json.dumps(collection, indent=2), language="json")
        download_button(json.dumps(collection, indent=2),
                        f"{collection_name.lower().replace(' ', '_')}.postman_collection.json")


def generate_postman_collection(name, description, base_url, requests_data):
    collection = {
        "info": {
            "name": name,
            "description": description,
            "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"
        },
        "variable": [
            {
                "key": "baseUrl",
                "value": base_url,
                "type": "string"
            }
        ],
        "item": []
    }

    for req in requests_data:
        # Parse headers
        headers = []
        for header_line in req['headers'].split('\n'):
            if ':' in header_line and header_line.strip():
                key, value = header_line.split(':', 1)
                headers.append({
                    "key": key.strip(),
                    "value": value.strip()
                })

        # Build request item
        item = {
            "name": req['name'],
            "request": {
                "method": req['method'],
                "header": headers,
                "url": {
                    "raw": f"{{{{baseUrl}}}}{req['path']}",
                    "host": ["{{baseUrl}}"],
                    "path": req['path'].strip('/').split('/')
                }
            },
            "response": []
        }

        # Add body for POST/PUT
        if req['method'] in ["POST", "PUT"] and req['body']:
            item["request"]["body"] = {
                "mode": "raw",
                "raw": req['body'],
                "options": {
                    "raw": {
                        "language": "json"
                    }
                }
            }

        # Add tests
        if req['tests']:
            item["event"] = [
                {
                    "listen": "test",
                    "script": {
                        "exec": req['tests'].split('\n'),
                        "type": "text/javascript"
                    }
                }
            ]

        collection["item"].append(item)

    return collection


def api_docs_generator():
    st.subheader("API Documentation Generator")

    st.info("Generate beautiful API documentation from your endpoints")

    # Documentation format
    doc_format = st.selectbox("Documentation Format:", ["Markdown", "HTML", "ReDoc"])

    # API Information
    st.subheader("API Information")
    col1, col2 = st.columns(2)

    with col1:
        api_name = st.text_input("API Name:", "My API")
        api_version = st.text_input("Version:", "v1.0")
        api_description = st.text_area("Description:", "A comprehensive API for managing resources")

    with col2:
        base_url = st.text_input("Base URL:", "https://api.example.com/v1")
        contact_info = st.text_input("Contact:", "api-support@example.com")

    # Authentication
    st.subheader("Authentication")
    auth_methods = st.multiselect("Authentication Methods:",
                                  ["API Key", "Bearer Token", "Basic Auth", "OAuth 2.0"])

    # Endpoints documentation
    st.subheader("Endpoints")
    endpoints_yaml = st.text_area(
        "Endpoints (YAML format):",
        """endpoints:
  - path: /users
    method: GET
    description: Retrieve all users
    parameters:
      - name: page
        type: integer
        description: Page number
      - name: limit
        type: integer
        description: Items per page
    response:
      type: object
      properties:
        data:
          type: array
          items:
            type: object
            properties:
              id: integer
              name: string
              email: string

  - path: /users
    method: POST
    description: Create a new user
    requestBody:
      type: object
      properties:
        name:
          type: string
          required: true
        email:
          type: string
          required: true
    response:
      type: object
      properties:
        id: integer
        name: string
        email: string""",
        height=400
    )

    if st.button("Generate Documentation"):
        try:
            import yaml
            endpoints_data = yaml.safe_load(endpoints_yaml)

            if doc_format == "Markdown":
                docs = generate_markdown_docs(api_name, api_version, api_description,
                                              base_url, contact_info, auth_methods, endpoints_data)
                st.subheader("Generated Documentation:")
                st.code(docs, language="markdown")
                download_button(docs, f"{api_name.lower().replace(' ', '_')}_docs.md")

            elif doc_format == "HTML":
                docs = generate_html_docs(api_name, api_version, api_description,
                                          base_url, contact_info, auth_methods, endpoints_data)
                st.subheader("Generated Documentation:")
                st.code(docs, language="html")
                download_button(docs, f"{api_name.lower().replace(' ', '_')}_docs.html")

        except Exception as e:
            st.error(f"Error generating documentation: {str(e)}")


def generate_markdown_docs(api_name, version, description, base_url, contact, auth_methods, endpoints_data):
    docs = f"""# {api_name} Documentation

**Version:** {version}
**Base URL:** `{base_url}`
**Contact:** {contact}

## Description

{description}

## Authentication

"""

    for auth in auth_methods:
        if auth == "API Key":
            docs += "### API Key\nInclude your API key in the `X-API-Key` header:\n```\nX-API-Key: your-api-key\n```\n\n"
        elif auth == "Bearer Token":
            docs += "### Bearer Token\nInclude your token in the Authorization header:\n```\nAuthorization: Bearer your-token\n```\n\n"

    docs += "## Endpoints\n\n"

    if endpoints_data and 'endpoints' in endpoints_data:
        for endpoint in endpoints_data['endpoints']:
            docs += f"### {endpoint['method']} {endpoint['path']}\n\n"
            docs += f"{endpoint['description']}\n\n"

            if 'parameters' in endpoint:
                docs += "#### Parameters\n\n"
                docs += "| Name | Type | Description |\n"
                docs += "|------|------|-------------|\n"
                for param in endpoint['parameters']:
                    docs += f"| {param['name']} | {param['type']} | {param['description']} |\n"
                docs += "\n"

            if 'requestBody' in endpoint:
                docs += "#### Request Body\n\n"
                docs += "```json\n{\n"
                for prop, details in endpoint['requestBody']['properties'].items():
                    required = "(required)" if details.get('required') else ""
                    docs += f'  "{prop}": "{details["type"]}" {required}\n'
                docs += "}\n```\n\n"

            docs += "#### Response\n\n"
            docs += "```json\n"
            if 'response' in endpoint:
                docs += generate_json_example(endpoint['response'])
            docs += "\n```\n\n"
            docs += "---\n\n"

    return docs


def generate_html_docs(api_name, version, description, base_url, contact, auth_methods, endpoints_data):
    docs = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{api_name} API Documentation</title>
    <style>
        body {{ font-family: Arial, sans-serif; max-width: 1200px; margin: 0 auto; padding: 20px; }}
        .header {{ background: #f8f9fa; padding: 20px; border-radius: 8px; margin-bottom: 30px; }}
        .endpoint {{ border: 1px solid #ddd; margin: 20px 0; padding: 20px; border-radius: 8px; }}
        .method {{ display: inline-block; padding: 4px 8px; border-radius: 4px; color: white; font-weight: bold; }}
        .get {{ background: #28a745; }}
        .post {{ background: #007bff; }}
        .put {{ background: #ffc107; color: black; }}
        .delete {{ background: #dc3545; }}
        code {{ background: #f8f9fa; padding: 2px 4px; border-radius: 4px; }}
        pre {{ background: #f8f9fa; padding: 15px; border-radius: 4px; overflow-x: auto; }}
    </style>
</head>
<body>
    <div class="header">
        <h1>{api_name} API Documentation</h1>
        <p><strong>Version:</strong> {version}</p>
        <p><strong>Base URL:</strong> <code>{base_url}</code></p>
        <p><strong>Contact:</strong> {contact}</p>
    </div>

    <h2>Description</h2>
    <p>{description}</p>

    <h2>Authentication</h2>
"""

    for auth in auth_methods:
        if auth == "API Key":
            docs += "<h3>API Key</h3><p>Include your API key in the <code>X-API-Key</code> header.</p>"
        elif auth == "Bearer Token":
            docs += "<h3>Bearer Token</h3><p>Include your token in the <code>Authorization</code> header.</p>"

    docs += "<h2>Endpoints</h2>"

    if endpoints_data and 'endpoints' in endpoints_data:
        for endpoint in endpoints_data['endpoints']:
            method_class = endpoint['method'].lower()
            docs += f"""
    <div class="endpoint">
        <h3><span class="method {method_class}">{endpoint['method']}</span> {endpoint['path']}</h3>
        <p>{endpoint['description']}</p>
"""

            if 'parameters' in endpoint:
                docs += "<h4>Parameters</h4><table border='1' style='border-collapse: collapse; width: 100%;'>"
                docs += "<tr><th>Name</th><th>Type</th><th>Description</th></tr>"
                for param in endpoint['parameters']:
                    docs += f"<tr><td>{param['name']}</td><td>{param['type']}</td><td>{param['description']}</td></tr>"
                docs += "</table>"

            docs += "</div>"

    docs += "</body></html>"
    return docs


def generate_json_example(schema):
    if schema['type'] == 'object' and 'properties' in schema:
        example = "{\n"
        for prop, details in schema['properties'].items():
            if details['type'] == 'string':
                example += f'  "{prop}": "example_string",\n'
            elif details['type'] == 'integer':
                example += f'  "{prop}": 123,\n'
            elif details['type'] == 'array':
                example += f'  "{prop}": [...],\n'
        example = example.rstrip(',\n') + "\n}"
        return example
    return "{}"
