import streamlit as st
import json
import base64
import urllib.parse
from utils.helpers import download_button


def render_tools():
    st.header("🔄 Code Conversion & Generation Tools")

    tool_tabs = st.tabs([
        "Base64 Encoder/Decoder", "URL Encoder/Decoder", "JSON to CSV",
        "SQL Generator", "Regex Generator", "Hash Generator", "QR Code Generator"
    ])

    with tool_tabs[0]:
        base64_tool()

    with tool_tabs[1]:
        url_encoder_decoder()

    with tool_tabs[2]:
        json_to_csv()

    with tool_tabs[3]:
        sql_generator()

    with tool_tabs[4]:
        regex_generator()

    with tool_tabs[5]:
        hash_generator()

    with tool_tabs[6]:
        qr_code_generator()


def base64_tool():
    st.subheader("Base64 Encoder/Decoder")

    operation = st.radio("Operation:", ["Encode", "Decode"])

    if operation == "Encode":
        text_input = st.text_area("Text to encode:", height=150)
        if st.button("Encode to Base64"):
            if text_input:
                encoded = base64.b64encode(text_input.encode('utf-8')).decode('utf-8')
                st.subheader("Encoded Result:")
                st.code(encoded)
                download_button(encoded, "encoded.txt")
            else:
                st.warning("Please enter text to encode.")

    else:
        base64_input = st.text_area("Base64 to decode:", height=150)
        if st.button("Decode from Base64"):
            if base64_input:
                try:
                    decoded = base64.b64decode(base64_input).decode('utf-8')
                    st.subheader("Decoded Result:")
                    st.text_area("Decoded text:", decoded, height=150)
                    download_button(decoded, "decoded.txt")
                except Exception as e:
                    st.error(f"Invalid Base64 input: {str(e)}")
            else:
                st.warning("Please enter Base64 text to decode.")


def url_encoder_decoder():
    st.subheader("URL Encoder/Decoder")

    operation = st.radio("Operation:", ["Encode", "Decode"], key="url_operation")

    if operation == "Encode":
        url_input = st.text_area("URL/Text to encode:", height=100)
        if st.button("URL Encode"):
            if url_input:
                encoded = urllib.parse.quote(url_input)
                st.subheader("Encoded URL:")
                st.code(encoded)
                download_button(encoded, "encoded_url.txt")
    else:
        encoded_input = st.text_area("Encoded URL to decode:", height=100)
        if st.button("URL Decode"):
            if encoded_input:
                try:
                    decoded = urllib.parse.unquote(encoded_input)
                    st.subheader("Decoded URL:")
                    st.code(decoded)
                    download_button(decoded, "decoded_url.txt")
                except Exception as e:
                    st.error(f"Error decoding URL: {str(e)}")


def json_to_csv():
    st.subheader("JSON to CSV Converter")

    json_input = st.text_area("JSON Data:", height=200,
                              placeholder='[{"name": "John", "age": 30}, {"name": "Jane", "age": 25}]')

    if st.button("Convert to CSV"):
        if json_input:
            try:
                data = json.loads(json_input)

                if isinstance(data, list) and len(data) > 0:
                    # Get headers from first object
                    headers = list(data[0].keys())

                    # Create CSV content
                    csv_content = ','.join(headers) + '\n'

                    for item in data:
                        row = []
                        for header in headers:
                            value = str(item.get(header, ''))
                            # Escape commas and quotes
                            if ',' in value or '"' in value:
                                value = '"' + value.replace('"', '""') + '"'
                            row.append(value)
                        csv_content += ','.join(row) + '\n'

                    st.subheader("CSV Output:")
                    st.text_area("Generated CSV:", csv_content, height=200)
                    download_button(csv_content, "converted.csv")

                else:
                    st.error("JSON must be an array of objects")

            except json.JSONDecodeError as e:
                st.error(f"Invalid JSON: {str(e)}")
            except Exception as e:
                st.error(f"Error converting: {str(e)}")


def sql_generator():
    st.subheader("SQL Query Generator")

    query_type = st.selectbox("Query Type:", ["SELECT", "INSERT", "UPDATE", "DELETE", "CREATE TABLE"])

    if query_type == "SELECT":
        table_name = st.text_input("Table Name:")
        columns = st.text_input("Columns (comma-separated, * for all):", value="*")
        where_clause = st.text_input("WHERE clause (optional):")
        order_by = st.text_input("ORDER BY (optional):")

        if st.button("Generate SELECT Query"):
            query = f"SELECT {columns} FROM {table_name}"
            if where_clause:
                query += f" WHERE {where_clause}"
            if order_by:
                query += f" ORDER BY {order_by}"
            query += ";"

            st.code(query, language="sql")
            download_button(query, "query.sql")

    elif query_type == "CREATE TABLE":
        table_name = st.text_input("Table Name:", key="create_table")
        columns_def = st.text_area(
            "Column Definitions (one per line):",
            height=150,
            placeholder="id INT PRIMARY KEY\nname VARCHAR(100) NOT NULL\nemail VARCHAR(255) UNIQUE"
        )

        if st.button("Generate CREATE TABLE Query"):
            if table_name and columns_def:
                columns_list = [col.strip() for col in columns_def.split('\n') if col.strip()]
                columns_str = ',\n    '.join(columns_list)

                query = f"CREATE TABLE {table_name} (\n    {columns_str}\n);"

                st.code(query, language="sql")
                download_button(query, "create_table.sql")


def regex_generator():
    st.subheader("Regex Pattern Generator")

    pattern_type = st.selectbox(
        "Common Patterns:",
        ["Email", "Phone Number", "URL", "IP Address", "Date", "Credit Card", "Custom"]
    )

    patterns = {
        "Email": r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$",
        "Phone Number": r"^\+?1?[-.\s]?\(?[0-9]{3}\)?[-.\s]?[0-9]{3}[-.\s]?[0-9]{4}$",
        "URL": r"^https?:\/\/(www\.)?[-a-zA-Z0-9@:%._\+~#=]{1,256}\.[a-zA-Z0-9()]{1,6}\b([-a-zA-Z0-9()@:%_\+.~#?&//=]*)$",
        "IP Address": r"^(?:(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)$",
        "Date": r"^\d{4}-\d{2}-\d{2}$",
        "Credit Card": r"^\d{4}[-\s]?\d{4}[-\s]?\d{4}[-\s]?\d{4}$"
    }

    if pattern_type != "Custom":
        pattern = patterns[pattern_type]
        st.code(pattern, language="regex")

        # Test input
        test_input = st.text_input(f"Test {pattern_type}:")
        if test_input:
            import re
            match = re.match(pattern, test_input)
            if match:
                st.success("✅ Pattern matches!")
            else:
                st.error("❌ Pattern does not match")

    else:
        st.subheader("Custom Regex Builder")

        col1, col2 = st.columns(2)

        with col1:
            st.write("**Common Elements:**")
            if st.button("Any digit (\\d)"):
                st.session_state.custom_regex = st.session_state.get('custom_regex', '') + '\\d'
            if st.button("Any letter ([a-zA-Z])"):
                st.session_state.custom_regex = st.session_state.get('custom_regex', '') + '[a-zA-Z]'
            if st.button("One or more (+)"):
                st.session_state.custom_regex = st.session_state.get('custom_regex', '') + '+'
            if st.button("Zero or more (*)"):
                st.session_state.custom_regex = st.session_state.get('custom_regex', '') + '*'

        custom_pattern = st.text_input(
            "Custom Pattern:",
            value=st.session_state.get('custom_regex', ''),
            key='regex_input'
        )

        if custom_pattern:
            st.code(custom_pattern, language="regex")

            test_text = st.text_input("Test Text:")
            if test_text:
                import re
                try:
                    matches = re.findall(custom_pattern, test_text)
                    if matches:
                        st.success(f"✅ Found {len(matches)} matches: {matches}")
                    else:
                        st.warning("No matches found")
                except re.error as e:
                    st.error(f"Invalid regex pattern: {str(e)}")


def hash_generator():
    st.subheader("Hash Generator")

    hash_type = st.selectbox("Hash Type:", ["MD5", "SHA1", "SHA256", "SHA512"])

    input_text = st.text_area("Text to hash:", height=150)

    if st.button("Generate Hash"):
        if input_text:
            import hashlib

            if hash_type == "MD5":
                hash_obj = hashlib.md5(input_text.encode())
            elif hash_type == "SHA1":
                hash_obj = hashlib.sha1(input_text.encode())
            elif hash_type == "SHA256":
                hash_obj = hashlib.sha256(input_text.encode())
            elif hash_type == "SHA512":
                hash_obj = hashlib.sha512(input_text.encode())

            hash_result = hash_obj.hexdigest()

            st.subheader(f"{hash_type} Hash:")
            st.code(hash_result)
            download_button(hash_result, f"hash_{hash_type.lower()}.txt")


def qr_code_generator():
    st.subheader("QR Code Generator")

    qr_text = st.text_area("Text for QR Code:", height=100)

    if st.button("Generate QR Code"):
        if qr_text:
            try:
                import qrcode
                from io import BytesIO

                qr = qrcode.QRCode(
                    version=1,
                    error_correction=qrcode.constants.ERROR_CORRECT_L,
                    box_size=10,
                    border=4,
                )
                qr.add_data(qr_text)
                qr.make(fit=True)

                # Since we can't generate actual images, show the data matrix
                st.success("QR Code would be generated here")
                st.info("QR Code generation requires additional image libraries")

                # Show QR data for reference
                st.text_area("QR Code Data:", qr_text, height=100)

            except ImportError:
                st.error("QR Code generation requires 'qrcode' library")
        else:
            st.warning("Please enter text for QR code generation")
