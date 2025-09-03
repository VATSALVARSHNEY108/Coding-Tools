import streamlit as st
import re
import hashlib
import secrets
from utils.helpers import download_button


def render_tools():
    st.header("🔒 Security & Testing Tools")

    tool_tabs = st.tabs([
        "Password Generator", "Security Scanner", "SQL Injection Tester",
        "XSS Vulnerability Checker", "Hash Validator", "JWT Decoder", "Encryption Tools"
    ])

    with tool_tabs[0]:
        password_generator()

    with tool_tabs[1]:
        security_scanner()

    with tool_tabs[2]:
        sql_injection_tester()

    with tool_tabs[3]:
        xss_checker()

    with tool_tabs[4]:
        hash_validator()

    with tool_tabs[5]:
        jwt_decoder()

    with tool_tabs[6]:
        encryption_tools()


def password_generator():
    st.subheader("Secure Password Generator")

    col1, col2 = st.columns(2)

    with col1:
        length = st.slider("Password Length:", 8, 64, 16)
        include_uppercase = st.checkbox("Include Uppercase Letters", value=True)
        include_lowercase = st.checkbox("Include Lowercase Letters", value=True)
        include_numbers = st.checkbox("Include Numbers", value=True)
        include_symbols = st.checkbox("Include Symbols", value=True)
        exclude_ambiguous = st.checkbox("Exclude Ambiguous Characters (0, O, l, I)", value=False)

    with col2:
        num_passwords = st.selectbox("Number of Passwords:", [1, 5, 10, 20])

    if st.button("Generate Passwords", type="primary"):
        characters = ""

        if include_lowercase:
            chars = "abcdefghijklmnopqrstuvwxyz"
            if exclude_ambiguous:
                chars = chars.replace('l', '')
            characters += chars

        if include_uppercase:
            chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
            if exclude_ambiguous:
                chars = chars.replace('O', '').replace('I', '')
            characters += chars

        if include_numbers:
            chars = "0123456789"
            if exclude_ambiguous:
                chars = chars.replace('0', '')
            characters += chars

        if include_symbols:
            characters += "!@#$%^&*()_+-=[]{}|;:,.<>?"

        if not characters:
            st.error("Please select at least one character type!")
            return

        passwords = []
        for _ in range(num_passwords):
            password = ''.join(secrets.choice(characters) for _ in range(length))
            passwords.append(password)

        st.subheader("Generated Passwords:")
        for i, pwd in enumerate(passwords, 1):
            st.code(f"{i}. {pwd}")

            # Password strength analysis
            strength = analyze_password_strength(pwd)
            if strength >= 80:
                st.success(f"Strong password (Score: {strength}/100)")
            elif strength >= 60:
                st.warning(f"Moderate password (Score: {strength}/100)")
            else:
                st.error(f"Weak password (Score: {strength}/100)")

        # Download option
        password_list = '\n'.join(f"{i}. {pwd}" for i, pwd in enumerate(passwords, 1))
        download_button(password_list, "generated_passwords.txt")


def analyze_password_strength(password):
    score = 0

    # Length scoring
    if len(password) >= 12:
        score += 25
    elif len(password) >= 8:
        score += 15
    elif len(password) >= 6:
        score += 5

    # Character variety
    if re.search(r'[a-z]', password):
        score += 15
    if re.search(r'[A-Z]', password):
        score += 15
    if re.search(r'[0-9]', password):
        score += 15
    if re.search(r'[!@#$%^&*()_+\-=\[\]{}|;:,.<>?]', password):
        score += 20

    # Patterns (deduct points)
    if re.search(r'(.)\1{2,}', password):  # Repeated characters
        score -= 10
    if re.search(r'(012|123|234|345|456|567|678|789|890)', password):  # Sequential numbers
        score -= 10
    if re.search(r'(abc|bcd|cde|def|efg|fgh|ghi|hij|ijk|jkl|klm|lmn|mno|nop|opq|pqr|qrs|rst|stu|tuv|uvw|vwx|wxy|xyz)',
                 password.lower()):
        score -= 10

    return max(0, min(100, score))


def security_scanner():
    st.subheader("Code Security Scanner")

    scan_type = st.selectbox("Scan Type:",
                             ["General Security", "Python Security", "JavaScript Security", "SQL Security"])

    code_input = st.text_area("Code to scan:", height=300)

    if st.button("Scan for Vulnerabilities") and code_input:
        vulnerabilities = []
        recommendations = []

        if scan_type == "Python Security":
            vulnerabilities, recommendations = scan_python_security(code_input)
        elif scan_type == "JavaScript Security":
            vulnerabilities, recommendations = scan_javascript_security(code_input)
        elif scan_type == "SQL Security":
            vulnerabilities, recommendations = scan_sql_security(code_input)
        else:
            vulnerabilities, recommendations = scan_general_security(code_input)

        display_security_results(vulnerabilities, recommendations)


def scan_python_security(code):
    vulnerabilities = []
    recommendations = []

    # Check for eval() usage
    if re.search(r'\beval\s*\(', code):
        vulnerabilities.append("HIGH: Use of eval() function detected")
        recommendations.append("Avoid using eval(). Use ast.literal_eval() for safe evaluation")

    # Check for exec() usage
    if re.search(r'\bexec\s*\(', code):
        vulnerabilities.append("HIGH: Use of exec() function detected")
        recommendations.append("Avoid using exec(). Consider alternative approaches")

    # Check for shell command execution
    if re.search(r'os\.system|subprocess\.call|subprocess\.run', code):
        vulnerabilities.append("MEDIUM: Shell command execution detected")
        recommendations.append("Validate and sanitize all inputs to shell commands")

    # Check for pickle usage
    if re.search(r'pickle\.loads?|pickle\.dumps?', code):
        vulnerabilities.append("MEDIUM: Pickle usage detected")
        recommendations.append("Avoid pickle for untrusted data. Use JSON or other safe serialization")

    # Check for SQL queries
    if re.search(r'["\'].*SELECT.*FROM.*["\']', code, re.IGNORECASE):
        vulnerabilities.append("MEDIUM: SQL query detected")
        recommendations.append("Use parameterized queries to prevent SQL injection")

    # Check for hardcoded credentials
    if re.search(r'password\s*=\s*["\'][^"\']+["\']', code, re.IGNORECASE):
        vulnerabilities.append("HIGH: Hardcoded password detected")
        recommendations.append("Use environment variables or secure credential storage")

    return vulnerabilities, recommendations


def scan_javascript_security(code):
    vulnerabilities = []
    recommendations = []

    # Check for eval() usage
    if re.search(r'\beval\s*\(', code):
        vulnerabilities.append("HIGH: Use of eval() function detected")
        recommendations.append("Avoid using eval(). Use JSON.parse() for parsing JSON")

    # Check for innerHTML usage
    if re.search(r'\.innerHTML\s*=', code):
        vulnerabilities.append("MEDIUM: innerHTML usage detected")
        recommendations.append("Use textContent or properly sanitize HTML to prevent XSS")

    # Check for document.write()
    if re.search(r'document\.write\s*\(', code):
        vulnerabilities.append("MEDIUM: document.write() usage detected")
        recommendations.append("Avoid document.write(). Use DOM manipulation methods")

    # Check for setTimeout with string
    if re.search(r'setTimeout\s*\(\s*["\']', code):
        vulnerabilities.append("MEDIUM: setTimeout with string detected")
        recommendations.append("Use function references instead of strings in setTimeout")

    # Check for window.open without restrictions
    if re.search(r'window\.open\s*\([^,)]*\)', code):
        vulnerabilities.append("LOW: window.open without restrictions")
        recommendations.append("Use window.open with proper security restrictions")

    return vulnerabilities, recommendations


def scan_sql_security(code):
    vulnerabilities = []
    recommendations = []

    # Check for string concatenation in queries
    if re.search(r'["\'].*SELECT.*\+.*["\']', code, re.IGNORECASE):
        vulnerabilities.append("HIGH: SQL injection risk - string concatenation detected")
        recommendations.append("Use parameterized queries or prepared statements")

    # Check for format string in queries
    if re.search(r'["\'].*SELECT.*%s.*["\']', code, re.IGNORECASE):
        vulnerabilities.append("HIGH: SQL injection risk - format string detected")
        recommendations.append("Use parameterized queries instead of format strings")

    # Check for SELECT *
    if re.search(r'SELECT\s+\*', code, re.IGNORECASE):
        vulnerabilities.append("LOW: SELECT * usage detected")
        recommendations.append("Specify column names instead of using SELECT *")

    # Check for missing WHERE clause in DELETE/UPDATE
    if re.search(r'DELETE\s+FROM\s+\w+(?!\s+WHERE)', code, re.IGNORECASE):
        vulnerabilities.append("HIGH: DELETE without WHERE clause")
        recommendations.append("Always use WHERE clause with DELETE statements")

    if re.search(r'UPDATE\s+\w+\s+SET\s+[^WHERE]+$', code, re.IGNORECASE):
        vulnerabilities.append("HIGH: UPDATE without WHERE clause")
        recommendations.append("Always use WHERE clause with UPDATE statements")

    return vulnerabilities, recommendations


def scan_general_security(code):
    vulnerabilities = []
    recommendations = []

    # Check for hardcoded secrets
    secret_patterns = [
        (r'api[_-]?key["\']?\s*[:=]\s*["\'][^"\']+["\']', "API key"),
        (r'secret[_-]?key["\']?\s*[:=]\s*["\'][^"\']+["\']', "Secret key"),
        (r'token["\']?\s*[:=]\s*["\'][^"\']+["\']', "Token"),
        (r'password["\']?\s*[:=]\s*["\'][^"\']+["\']', "Password")
    ]

    for pattern, secret_type in secret_patterns:
        if re.search(pattern, code, re.IGNORECASE):
            vulnerabilities.append(f"HIGH: Hardcoded {secret_type} detected")
            recommendations.append(f"Use environment variables for {secret_type}")

    # Check for HTTP URLs
    if re.search(r'http://[^"\'\s]+', code):
        vulnerabilities.append("MEDIUM: HTTP URL detected")
        recommendations.append("Use HTTPS instead of HTTP for secure communication")

    # Check for weak randomness
    if re.search(r'Math\.random|random\.random', code):
        vulnerabilities.append("LOW: Weak randomness detected")
        recommendations.append("Use cryptographically secure random generators for security purposes")

    return vulnerabilities, recommendations


def display_security_results(vulnerabilities, recommendations):
    if vulnerabilities:
        st.subheader("🚨 Security Issues Found:")

        for vuln in vulnerabilities:
            if vuln.startswith("HIGH"):
                st.error(vuln)
            elif vuln.startswith("MEDIUM"):
                st.warning(vuln)
            else:
                st.info(vuln)

        st.subheader("💡 Recommendations:")
        for rec in recommendations:
            st.info(f"• {rec}")

        # Generate report
        report = "Security Scan Report\n" + "=" * 50 + "\n\n"
        report += "Vulnerabilities:\n" + "-" * 20 + "\n"
        for vuln in vulnerabilities:
            report += f"• {vuln}\n"
        report += "\nRecommendations:\n" + "-" * 20 + "\n"
        for rec in recommendations:
            report += f"• {rec}\n"

        download_button(report, "security_report.txt")
    else:
        st.success("✅ No obvious security issues detected!")


def sql_injection_tester():
    st.subheader("SQL Injection Vulnerability Tester")

    test_url = st.text_input("Test URL (optional):")
    sql_query = st.text_area("SQL Query to test:", height=150)

    if st.button("Test for SQL Injection"):
        if sql_query:
            test_sql_injection(sql_query)
        else:
            st.warning("Please enter a SQL query to test")


def test_sql_injection(query):
    st.subheader("SQL Injection Test Results:")

    # Common SQL injection payloads
    injection_payloads = [
        "' OR '1'='1",
        "' OR 1=1--",
        "'; DROP TABLE users;--",
        "' UNION SELECT * FROM users--",
        "' AND (SELECT COUNT(*) FROM users) > 0--",
        "1' OR '1'='1' /*",
        "admin'--",
        "' OR 'x'='x",
        "1; EXEC xp_cmdshell('dir')--"
    ]

    vulnerabilities_found = []

    for payload in injection_payloads:
        # Check if the query is vulnerable to this payload
        if "'" in query and "WHERE" in query.upper():
            test_query = query.replace("'", f"'{payload}")

            # Analyze the modified query for dangerous patterns
            if any(dangerous in test_query.upper() for dangerous in
                   ["DROP", "DELETE", "UPDATE", "INSERT", "EXEC", "UNION"]):
                vulnerabilities_found.append({
                    'payload': payload,
                    'risk': 'HIGH',
                    'description': 'Query allows dangerous SQL operations'
                })
            elif "OR" in test_query.upper() and "=" in test_query:
                vulnerabilities_found.append({
                    'payload': payload,
                    'risk': 'MEDIUM',
                    'description': 'Query may bypass authentication'
                })

    if vulnerabilities_found:
        st.error(f"🚨 {len(vulnerabilities_found)} potential SQL injection vulnerabilities found!")

        for vuln in vulnerabilities_found:
            risk_color = "error" if vuln['risk'] == 'HIGH' else "warning"
            getattr(st, risk_color)(f"{vuln['risk']}: {vuln['description']} (Payload: {vuln['payload']})")

        st.subheader("Mitigation Recommendations:")
        st.info("• Use parameterized queries or prepared statements")
        st.info("• Validate and sanitize all user inputs")
        st.info("• Use stored procedures with proper input validation")
        st.info("• Implement least privilege access for database users")
        st.info("• Use Web Application Firewalls (WAF)")
    else:
        st.success("✅ No obvious SQL injection vulnerabilities detected!")


def xss_checker():
    st.subheader("XSS Vulnerability Checker")

    html_input = st.text_area("HTML/JavaScript code to check:", height=200)

    if st.button("Check for XSS Vulnerabilities"):
        if html_input:
            check_xss_vulnerabilities(html_input)


def check_xss_vulnerabilities(html_code):
    vulnerabilities = []

    # Check for unescaped user input
    if re.search(r'<script[^>]*>.*</script>', html_code, re.IGNORECASE | re.DOTALL):
        vulnerabilities.append("HIGH: Script tags detected - potential XSS vulnerability")

    # Check for dangerous event handlers
    dangerous_events = ['onload', 'onclick', 'onmouseover', 'onerror', 'onsubmit']
    for event in dangerous_events:
        if re.search(f'{event}\\s*=', html_code, re.IGNORECASE):
            vulnerabilities.append(f"MEDIUM: {event} event handler detected")

    # Check for javascript: URLs
    if re.search(r'javascript:', html_code, re.IGNORECASE):
        vulnerabilities.append("HIGH: javascript: URL detected")

    # Check for innerHTML usage
    if re.search(r'\.innerHTML\s*=', html_code):
        vulnerabilities.append("MEDIUM: innerHTML usage without sanitization")

    # Check for document.write
    if re.search(r'document\.write\s*\(', html_code):
        vulnerabilities.append("MEDIUM: document.write() usage detected")

    # Check for eval usage
    if re.search(r'\beval\s*\(', html_code):
        vulnerabilities.append("HIGH: eval() function usage")

    if vulnerabilities:
        st.error(f"🚨 {len(vulnerabilities)} XSS vulnerabilities found!")

        for vuln in vulnerabilities:
            if vuln.startswith("HIGH"):
                st.error(vuln)
            else:
                st.warning(vuln)

        st.subheader("XSS Prevention Recommendations:")
        st.info("• Escape all user input before displaying in HTML")
        st.info("• Use Content Security Policy (CSP) headers")
        st.info("• Validate and sanitize all input data")
        st.info("• Use textContent instead of innerHTML when possible")
        st.info("• Implement proper output encoding")
    else:
        st.success("✅ No obvious XSS vulnerabilities detected!")


def hash_validator():
    st.subheader("Hash Validator & Analyzer")

    hash_input = st.text_input("Hash to analyze:")

    if hash_input:
        # Detect hash type based on length and characters
        hash_types = []

        if len(hash_input) == 32 and all(c in '0123456789abcdefABCDEF' for c in hash_input):
            hash_types.append("MD5")

        if len(hash_input) == 40 and all(c in '0123456789abcdefABCDEF' for c in hash_input):
            hash_types.append("SHA1")

        if len(hash_input) == 64 and all(c in '0123456789abcdefABCDEF' for c in hash_input):
            hash_types.append("SHA256")

        if len(hash_input) == 128 and all(c in '0123456789abcdefABCDEF' for c in hash_input):
            hash_types.append("SHA512")

        if hash_types:
            st.success(f"Detected hash type(s): {', '.join(hash_types)}")

            # Hash strength analysis
            if "MD5" in hash_types:
                st.warning("⚠️ MD5 is cryptographically broken and should not be used for security purposes")
            elif "SHA1" in hash_types:
                st.warning("⚠️ SHA1 is deprecated and should be replaced with SHA-256 or higher")
            elif "SHA256" in hash_types or "SHA512" in hash_types:
                st.success("✅ Strong hash algorithm detected")
        else:
            st.error("Unable to identify hash type")

        # Optional: Test against common hashes
        st.subheader("Hash Verification")
        test_input = st.text_input("Test input to verify hash:")

        if test_input and st.button("Verify Hash"):
            verify_hash(hash_input, test_input, hash_types)


def verify_hash(target_hash, test_input, possible_types):
    matches = []

    for hash_type in possible_types:
        if hash_type == "MD5":
            computed = hashlib.md5(test_input.encode()).hexdigest()
        elif hash_type == "SHA1":
            computed = hashlib.sha1(test_input.encode()).hexdigest()
        elif hash_type == "SHA256":
            computed = hashlib.sha256(test_input.encode()).hexdigest()
        elif hash_type == "SHA512":
            computed = hashlib.sha512(test_input.encode()).hexdigest()

        if computed.lower() == target_hash.lower():
            matches.append(hash_type)

    if matches:
        st.success(f"✅ Hash verified! Matches {', '.join(matches)} of input text")
    else:
        st.error("❌ Hash does not match the input text")


def jwt_decoder():
    st.subheader("JWT Token Decoder")

    jwt_token = st.text_area("JWT Token:", height=100)

    if st.button("Decode JWT") and jwt_token:
        try:
            # Basic JWT decoding (header and payload only)
            parts = jwt_token.strip().split('.')

            if len(parts) != 3:
                st.error("Invalid JWT format. JWT should have 3 parts separated by dots.")
                return

            import base64

            # Decode header
            header_data = parts[0]
            # Add padding if needed
            header_data += '=' * (4 - len(header_data) % 4)
            header_decoded = base64.urlsafe_b64decode(header_data)

            # Decode payload
            payload_data = parts[1]
            payload_data += '=' * (4 - len(payload_data) % 4)
            payload_decoded = base64.urlsafe_b64decode(payload_data)

            import json

            st.subheader("JWT Header:")
            header_json = json.loads(header_decoded)
            st.json(header_json)

            st.subheader("JWT Payload:")
            payload_json = json.loads(payload_decoded)
            st.json(payload_json)

            # Check for security issues
            st.subheader("Security Analysis:")

            if header_json.get('alg') == 'none':
                st.error("🚨 Algorithm is set to 'none' - this is insecure!")
            elif header_json.get('alg') in ['HS256', 'HS384', 'HS512']:
                st.info("Uses HMAC algorithm - ensure secret key is strong")
            elif header_json.get('alg') in ['RS256', 'RS384', 'RS512']:
                st.success("Uses RSA algorithm - good security practice")

            # Check expiration
            if 'exp' in payload_json:
                import datetime
                exp_time = datetime.datetime.fromtimestamp(payload_json['exp'])
                if exp_time < datetime.datetime.now():
                    st.warning(f"⚠️ Token expired on {exp_time}")
                else:
                    st.success(f"✅ Token valid until {exp_time}")

        except Exception as e:
            st.error(f"Error decoding JWT: {str(e)}")


def encryption_tools():
    st.subheader("Basic Encryption Tools")

    operation = st.selectbox("Operation:", ["Caesar Cipher", "Base64 Encode/Decode", "ROT13"])

    if operation == "Caesar Cipher":
        caesar_cipher_tool()
    elif operation == "ROT13":
        rot13_tool()


def caesar_cipher_tool():
    st.subheader("Caesar Cipher")

    text_input = st.text_area("Text to encrypt/decrypt:")
    shift = st.slider("Shift value:", -25, 25, 3)
    operation = st.radio("Operation:", ["Encrypt", "Decrypt"])

    if st.button("Process") and text_input:
        if operation == "Decrypt":
            shift = -shift

        result = ""
        for char in text_input:
            if char.isalpha():
                ascii_offset = 65 if char.isupper() else 97
                shifted = (ord(char) - ascii_offset + shift) % 26
                result += chr(shifted + ascii_offset)
            else:
                result += char

        st.subheader("Result:")
        st.code(result)
        download_button(result, "caesar_result.txt")


def rot13_tool():
    st.subheader("ROT13 Cipher")

    text_input = st.text_area("Text to process with ROT13:")

    if st.button("Apply ROT13") and text_input:
        result = ""
        for char in text_input:
            if char.isalpha():
                ascii_offset = 65 if char.isupper() else 97
                shifted = (ord(char) - ascii_offset + 13) % 26
                result += chr(shifted + ascii_offset)
            else:
                result += char

        st.subheader("ROT13 Result:")
        st.code(result)
        download_button(result, "rot13_result.txt")
