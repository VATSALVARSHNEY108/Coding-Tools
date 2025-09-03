import streamlit as st
import json
import re
from utils.helpers import syntax_highlight, download_button


def render_tools():
    st.header("🖋️ Code Writing & Formatting Tools")

    tool_tabs = st.tabs([
        "Code Formatter", "Syntax Highlighter", "Code Minifier",
        "Code Beautifier", "Indentation Fixer", "Comment Generator"
    ])

    with tool_tabs[0]:
        code_formatter()

    with tool_tabs[1]:
        syntax_highlighter()

    with tool_tabs[2]:
        code_minifier()

    with tool_tabs[3]:
        code_beautifier()

    with tool_tabs[4]:
        indentation_fixer()

    with tool_tabs[5]:
        comment_generator()


def code_formatter():
    st.subheader("Code Formatter")

    col1, col2 = st.columns(2)

    with col1:
        language = st.selectbox(
            "Select Language:",
            ["Python", "JavaScript", "C++", "C", "Java", "JSON", "CSS", "HTML", "SQL", "XML"]
        )

        input_code = st.text_area(
            "Paste your code here:",
            height=300,
            placeholder="Enter your code to format..."
        )

    with col2:
        if st.button("Format Code", type="primary"):
            if input_code.strip():
                try:
                    if language == "JSON":
                        formatted_code = json.dumps(json.loads(input_code), indent=2)
                    elif language == "Python":
                        # Basic Python formatting
                        lines = input_code.split('\n')
                        formatted_lines = []
                        indent_level = 0

                        for line in lines:
                            stripped = line.strip()
                            if stripped:
                                if stripped.endswith(':'):
                                    formatted_lines.append('    ' * indent_level + stripped)
                                    indent_level += 1
                                elif stripped in ['else:', 'elif', 'except:', 'finally:']:
                                    indent_level = max(0, indent_level - 1)
                                    formatted_lines.append('    ' * indent_level + stripped)
                                    indent_level += 1
                                else:
                                    formatted_lines.append('    ' * indent_level + stripped)
                            else:
                                formatted_lines.append('')
                        formatted_code = '\n'.join(formatted_lines)
                    elif language in ["C++", "C", "Java"]:
                        # Enhanced C/C++/Java formatting with corrections
                        formatted_code = format_c_style_code_with_corrections(input_code, language)
                    else:
                        # Basic formatting for other languages
                        formatted_code = input_code.strip()

                    st.code(formatted_code, language=language.lower())
                    download_button(formatted_code, f"formatted_code.{language.lower()}")

                except Exception as e:
                    st.error(f"Error formatting code: {str(e)}")
            else:
                st.warning("Please enter some code to format.")


def syntax_highlighter():
    st.subheader("Syntax Highlighter")

    language = st.selectbox(
        "Programming Language:",
        ["python", "javascript", "java", "cpp", "c", "html", "css", "sql", "json", "xml"]
    )

    code_input = st.text_area(
        "Enter your code:",
        height=200,
        placeholder="Paste your code here for syntax highlighting..."
    )

    if code_input:
        st.subheader("Highlighted Code:")
        st.code(code_input, language=language)


def code_minifier():
    st.subheader("Code Minifier")

    language = st.selectbox(
        "Code Type:",
        ["JavaScript", "CSS", "JSON", "HTML", "C++", "C", "Java"]
    )

    input_code = st.text_area(
        "Code to minify:",
        height=200,
        placeholder="Enter code to minify..."
    )

    if st.button("Minify Code") and input_code:
        try:
            if language == "JSON":
                minified = json.dumps(json.loads(input_code), separators=(',', ':'))
            elif language == "CSS":
                # Basic CSS minification
                minified = re.sub(r'\s+', ' ', input_code)
                minified = re.sub(r';\s*}', '}', minified)
                minified = re.sub(r'{\s*', '{', minified)
                minified = re.sub(r'}\s*', '}', minified)
            elif language == "JavaScript":
                # Basic JS minification
                minified = re.sub(r'\s+', ' ', input_code)
                minified = re.sub(r';\s*', ';', minified)
            elif language in ["C++", "C", "Java"]:
                # Basic C/C++/Java minification
                minified = re.sub(r'\s+', ' ', input_code)
                minified = re.sub(r'{\s*', '{', minified)
                minified = re.sub(r'}\s*', '}', minified)
                minified = re.sub(r';\s*', ';', minified)
            else:
                # Basic HTML minification
                minified = re.sub(r'>\s+<', '><', input_code)
                minified = re.sub(r'\s+', ' ', minified)

            st.subheader("Minified Code:")
            st.code(minified, language=language.lower())

            # Show compression stats
            original_size = len(input_code)
            minified_size = len(minified)
            compression_ratio = (1 - minified_size / original_size) * 100

            st.success(
                f"Compression: {compression_ratio:.1f}% reduction ({original_size} → {minified_size} characters)")
            download_button(minified, f"minified.{language.lower()}")

        except Exception as e:
            st.error(f"Error minifying code: {str(e)}")


def code_beautifier():
    st.subheader("Code Beautifier")

    language = st.selectbox(
        "Language:",
        ["JSON", "XML", "HTML", "CSS", "C++", "C", "Java"]
    )

    ugly_code = st.text_area(
        "Ugly/compressed code:",
        height=150,
        placeholder="Paste compressed or ugly code here..."
    )

    if st.button("Beautify") and ugly_code:
        try:
            if language == "JSON":
                beautiful = json.dumps(json.loads(ugly_code), indent=2, sort_keys=True)
            elif language == "XML":
                import xml.dom.minidom
                dom = xml.dom.minidom.parseString(ugly_code)
                beautiful = dom.toprettyxml(indent="  ")
            elif language in ["C++", "C", "Java"]:
                # Use the enhanced formatter for C/C++/Java
                beautiful = format_c_style_code_with_corrections(ugly_code, language)
            else:
                # Basic beautification for HTML/CSS
                beautiful = ugly_code.replace('>', '>\n').replace('<', '\n<')
                beautiful = '\n'.join(line.strip() for line in beautiful.split('\n') if line.strip())

            st.subheader("Beautified Code:")
            st.code(beautiful, language=language.lower())
            download_button(beautiful, f"beautified.{language.lower()}")

        except Exception as e:
            st.error(f"Error beautifying code: {str(e)}")


def indentation_fixer():
    st.subheader("Indentation Fixer")

    col1, col2 = st.columns(2)

    with col1:
        indent_type = st.radio("Indentation Type:", ["Spaces", "Tabs"])
        if indent_type == "Spaces":
            indent_size = st.selectbox("Spaces per indent:", [2, 4, 8])

    with col2:
        language = st.selectbox("Language:", ["Python", "JavaScript", "Java", "C++", "Other"])

    code_input = st.text_area(
        "Code with indentation issues:",
        height=200,
        placeholder="Paste code with mixed or incorrect indentation..."
    )

    if st.button("Fix Indentation") and code_input:
        lines = code_input.split('\n')
        fixed_lines = []
        indent_level = 0

        indent_char = '\t' if indent_type == "Tabs" else ' ' * indent_size

        for line in lines:
            stripped = line.strip()
            if stripped:
                if stripped.endswith(':') or stripped.endswith('{'):
                    fixed_lines.append(indent_char * indent_level + stripped)
                    indent_level += 1
                elif stripped.startswith('}') or stripped.startswith('end'):
                    indent_level = max(0, indent_level - 1)
                    fixed_lines.append(indent_char * indent_level + stripped)
                else:
                    fixed_lines.append(indent_char * indent_level + stripped)
            else:
                fixed_lines.append('')

        fixed_code = '\n'.join(fixed_lines)

        st.subheader("Fixed Code:")
        st.code(fixed_code, language=language.lower())
        download_button(fixed_code, f"fixed_indentation.{language.lower()}")


def comment_generator():
    st.subheader("Comment Generator")

    comment_type = st.selectbox(
        "Comment Type:",
        ["Function Documentation", "Class Documentation", "File Header", "TODO Comments", "API Documentation"]
    )

    if comment_type == "Function Documentation":
        function_name = st.text_input("Function Name:")
        function_params = st.text_area("Parameters (one per line):", height=100)
        function_description = st.text_area("Function Description:")
        return_type = st.text_input("Return Type:")

        if st.button("Generate Documentation"):
            if function_name:
                params = [p.strip() for p in function_params.split('\n') if p.strip()]

                doc_comment = f'"""\n{function_description}\n\nArgs:\n'
                for param in params:
                    doc_comment += f"    {param}: Description of {param}\n"
                doc_comment += f"\nReturns:\n    {return_type}: Description of return value\n\nRaises:\n    Exception: Description of when this exception is raised\n\"\"\""

                st.code(doc_comment, language="python")
                download_button(doc_comment, "function_doc.py")

    elif comment_type == "File Header":
        file_name = st.text_input("File Name:")
        author = st.text_input("Author:")
        description = st.text_area("File Description:")

        if st.button("Generate Header"):
            header = f'''"""
File: {file_name}
Author: {author}
Created: {st.session_state.get('current_date', 'YYYY-MM-DD')}
Description: {description}

Copyright (c) {st.session_state.get('current_year', 'YYYY')} {author}
"""'''
            st.code(header, language="python")
            download_button(header, "file_header.py")


def format_c_style_code_with_corrections(code, language):
    """Enhanced C/C++/Java formatting with automatic corrections"""
    # First apply basic formatting
    lines = code.split('\n')
    formatted_lines = []
    indent_level = 0

    # Apply language-specific corrections
    if language == "C++":
        # Add missing headers
        if "#include <iostream>" not in code and ("cout" in code or "cin" in code):
            formatted_lines.append("#include <iostream>")
        if "using namespace std;" not in code and ("cout" in code or "cin" in code):
            formatted_lines.append("using namespace std;")
        if formatted_lines:  # Add blank line after headers
            formatted_lines.append("")

    elif language == "C":
        # Add missing headers for C
        if "#include <stdio.h>" not in code and ("printf" in code or "scanf" in code):
            formatted_lines.append("#include <stdio.h>")
        if "#include <stdlib.h>" not in code and ("malloc" in code or "free" in code):
            formatted_lines.append("#include <stdlib.h>")
        if formatted_lines:  # Add blank line after headers
            formatted_lines.append("")

    elif language == "Java":
        # Java-specific corrections will be applied during formatting
        pass

    # Format with proper indentation
    for line in lines:
        stripped = line.strip()
        if not stripped:
            formatted_lines.append('')
            continue

        # Skip if it's a header we already added
        if language in ["C++", "C"] and stripped.startswith("#include"):
            if stripped not in [l for l in formatted_lines if l.startswith("#include")]:
                continue
        if language == "C++" and stripped == "using namespace std;":
            continue

        # Decrease indent for closing braces
        if stripped.startswith('}'):
            indent_level = max(0, indent_level - 1)

        # Add the line with proper indentation
        formatted_line = '    ' * indent_level + stripped

        # Language-specific corrections
        if language in ["C++", "C"] and not stripped.endswith((';', '{', '}', ':', '//')):
            if any(keyword in stripped for keyword in ['return', 'printf', 'cout', 'scanf', 'cin', '=', '++', '--']):
                if not stripped.startswith('#'):
                    formatted_line += ';'

        elif language == "Java":
            # Java semicolon fixes
            if not stripped.endswith((';', '{', '}', ':', '//')):
                if any(keyword in stripped for keyword in ['return', 'System.out', '=', '++', '--', 'new ']):
                    if not stripped.startswith('import') and not stripped.startswith('package'):
                        formatted_line += ';'

            # Add public modifier to main method
            if 'static void main' in stripped and 'public' not in stripped:
                formatted_line = formatted_line.replace('static void main', 'public static void main')

            # Add public to class if missing
            if stripped.startswith('class ') and not any(mod in stripped for mod in ['public', 'private', 'protected']):
                formatted_line = formatted_line.replace('class ', 'public class ')

        formatted_lines.append(formatted_line)

        # Increase indent for opening braces
        if stripped.endswith('{'):
            indent_level += 1

    # Add return 0 for C/C++ main functions if missing
    if language in ["C", "C++"] and "int main(" in code and "return 0;" not in code:
        for i, line in enumerate(formatted_lines):
            if line.strip() == '}' and i > 0 and 'main' in ''.join(formatted_lines[max(0, i - 10):i]):
                formatted_lines.insert(i, "    return 0;")
                break

    return '\n'.join(formatted_lines)

