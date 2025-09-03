import streamlit as st
import re
import ast
from utils.helpers import download_button


def render_tools():
    st.header("🔍 Code Analysis Tools")

    tool_tabs = st.tabs([
        "Code Complexity", "Syntax Checker", "Code Metrics",
        "Dependency Analyzer", "Code Quality", "Performance Analyzer"
    ])

    with tool_tabs[0]:
        code_complexity()

    with tool_tabs[1]:
        syntax_checker()

    with tool_tabs[2]:
        code_metrics()

    with tool_tabs[3]:
        dependency_analyzer()

    with tool_tabs[4]:
        code_quality()

    with tool_tabs[5]:
        performance_analyzer()


def code_complexity():
    st.subheader("Code Complexity Analyzer")

    language = st.selectbox("Programming Language:", ["Python", "JavaScript", "Java", "C++"])

    code_input = st.text_area("Code to analyze:", height=300)

    if st.button("Analyze Complexity") and code_input:
        if language == "Python":
            analyze_python_complexity(code_input)
        else:
            analyze_general_complexity(code_input, language)


def analyze_python_complexity(code):
    try:
        tree = ast.parse(code)

        complexity_data = {
            'functions': 0,
            'classes': 0,
            'lines': len(code.split('\n')),
            'cyclomatic_complexity': 0,
            'max_nesting': 0
        }

        class ComplexityVisitor(ast.NodeVisitor):
            def __init__(self):
                self.complexity = 1  # Base complexity
                self.nesting_level = 0
                self.max_nesting = 0

            def visit_FunctionDef(self, node):
                complexity_data['functions'] += 1
                self.complexity += 1
                self.generic_visit(node)

            def visit_ClassDef(self, node):
                complexity_data['classes'] += 1
                self.generic_visit(node)

            def visit_If(self, node):
                self.complexity += 1
                self.nesting_level += 1
                self.max_nesting = max(self.max_nesting, self.nesting_level)
                self.generic_visit(node)
                self.nesting_level -= 1

            def visit_While(self, node):
                self.complexity += 1
                self.nesting_level += 1
                self.max_nesting = max(self.max_nesting, self.nesting_level)
                self.generic_visit(node)
                self.nesting_level -= 1

            def visit_For(self, node):
                self.complexity += 1
                self.nesting_level += 1
                self.max_nesting = max(self.max_nesting, self.nesting_level)
                self.generic_visit(node)
                self.nesting_level -= 1

        visitor = ComplexityVisitor()
        visitor.visit(tree)

        complexity_data['cyclomatic_complexity'] = visitor.complexity
        complexity_data['max_nesting'] = visitor.max_nesting

        # Display results
        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Lines of Code", complexity_data['lines'])
            st.metric("Functions", complexity_data['functions'])

        with col2:
            st.metric("Classes", complexity_data['classes'])
            st.metric("Max Nesting Level", complexity_data['max_nesting'])

        with col3:
            st.metric("Cyclomatic Complexity", complexity_data['cyclomatic_complexity'])

            # Complexity rating
            if complexity_data['cyclomatic_complexity'] <= 10:
                st.success("Low Complexity")
            elif complexity_data['cyclomatic_complexity'] <= 20:
                st.warning("Moderate Complexity")
            else:
                st.error("High Complexity")

        # Recommendations
        st.subheader("Recommendations:")

        if complexity_data['cyclomatic_complexity'] > 15:
            st.warning("Consider breaking down complex functions into smaller ones")

        if complexity_data['max_nesting'] > 4:
            st.warning("High nesting level detected. Consider refactoring to reduce nesting")

        if complexity_data['lines'] > 500:
            st.info("Large file detected. Consider splitting into multiple modules")

    except SyntaxError as e:
        st.error(f"Syntax error in Python code: {str(e)}")
    except Exception as e:
        st.error(f"Error analyzing code: {str(e)}")


def analyze_general_complexity(code, language):
    lines = code.split('\n')
    complexity_metrics = {
        'lines_of_code': len([line for line in lines if line.strip()]),
        'comment_lines': len([line for line in lines if line.strip().startswith('//')]),
        'blank_lines': len([line for line in lines if not line.strip()]),
        'functions': 0,
        'classes': 0,
        'conditional_statements': 0,
        'loops': 0
    }

    # Pattern matching for different languages
    if language == "JavaScript":
        complexity_metrics['functions'] = len(re.findall(r'function\s+\w+|=>\s*{|function\s*\(', code))
        complexity_metrics['classes'] = len(re.findall(r'class\s+\w+', code))
    elif language == "Java":
        complexity_metrics['functions'] = len(
            re.findall(r'(public|private|protected)?\s*(static\s+)?\w+\s+\w+\s*\(', code))
        complexity_metrics['classes'] = len(re.findall(r'class\s+\w+', code))
    elif language == "C++":
        complexity_metrics['functions'] = len(re.findall(r'\w+\s+\w+\s*\([^)]*\)\s*{', code))
        complexity_metrics['classes'] = len(re.findall(r'class\s+\w+', code))

    # Common patterns across languages
    complexity_metrics['conditional_statements'] = len(re.findall(r'\bif\b|\belse\b|\belif\b|\bswitch\b', code))
    complexity_metrics['loops'] = len(re.findall(r'\bfor\b|\bwhile\b|\bdo\b', code))

    # Display metrics
    col1, col2 = st.columns(2)

    with col1:
        st.metric("Lines of Code", complexity_metrics['lines_of_code'])
        st.metric("Functions/Methods", complexity_metrics['functions'])
        st.metric("Classes", complexity_metrics['classes'])

    with col2:
        st.metric("Conditional Statements", complexity_metrics['conditional_statements'])
        st.metric("Loops", complexity_metrics['loops'])
        st.metric("Comment Lines", complexity_metrics['comment_lines'])

    # Code quality assessment
    if complexity_metrics['lines_of_code'] > 0:
        comment_ratio = complexity_metrics['comment_lines'] / complexity_metrics['lines_of_code']

        st.subheader("Code Quality Indicators:")

        if comment_ratio > 0.2:
            st.success("Good documentation level")
        elif comment_ratio > 0.1:
            st.warning("Moderate documentation")
        else:
            st.error("Low documentation level")


def syntax_checker():
    st.subheader("Syntax Checker")

    language = st.selectbox("Language:", ["Python", "JavaScript", "JSON", "XML", "HTML"], key="syntax_lang")

    code_input = st.text_area("Code to check:", height=250)

    if st.button("Check Syntax") and code_input:
        check_syntax(code_input, language)


def check_syntax(code, language):
    errors = []

    try:
        if language == "Python":
            ast.parse(code)
            st.success("✅ Python syntax is valid!")

        elif language == "JSON":
            import json
            json.loads(code)
            st.success("✅ JSON syntax is valid!")

        elif language == "XML":
            import xml.etree.ElementTree as ET
            ET.fromstring(code)
            st.success("✅ XML syntax is valid!")

        elif language == "JavaScript":
            # Basic JavaScript syntax checking
            basic_js_check(code)

        elif language == "HTML":
            # Basic HTML validation
            basic_html_check(code)

    except SyntaxError as e:
        st.error(f"❌ Syntax Error: {str(e)}")
        if hasattr(e, 'lineno'):
            st.error(f"Line {e.lineno}: {e.text}")

    except Exception as e:
        st.error(f"❌ Error: {str(e)}")


def basic_js_check(code):
    # Basic JavaScript syntax validation
    errors = []

    # Check for balanced braces
    brace_count = code.count('{') - code.count('}')
    if brace_count != 0:
        errors.append(
            f"Unbalanced braces: {brace_count} extra opening braces" if brace_count > 0 else f"{abs(brace_count)} extra closing braces")

    # Check for balanced parentheses
    paren_count = code.count('(') - code.count(')')
    if paren_count != 0:
        errors.append(f"Unbalanced parentheses")

    # Check for balanced brackets
    bracket_count = code.count('[') - code.count(']')
    if bracket_count != 0:
        errors.append(f"Unbalanced brackets")

    if errors:
        for error in errors:
            st.error(f"❌ {error}")
    else:
        st.success("✅ Basic JavaScript syntax checks passed!")


def basic_html_check(code):
    # Basic HTML validation
    errors = []

    # Check for balanced tags (simplified)
    import re

    # Find all opening and closing tags
    opening_tags = re.findall(r'<(\w+)[^>]*(?<!/)>', code)
    closing_tags = re.findall(r'</(\w+)>', code)

    # Self-closing tags don't need closing tags
    self_closing = ['img', 'br', 'hr', 'input', 'meta', 'link']
    opening_tags = [tag for tag in opening_tags if tag.lower() not in self_closing]

    for tag in opening_tags:
        if tag not in closing_tags:
            errors.append(f"Missing closing tag for: <{tag}>")

    if errors:
        for error in errors:
            st.warning(f"⚠️ {error}")
    else:
        st.success("✅ Basic HTML structure checks passed!")


def code_metrics():
    st.subheader("Code Metrics Calculator")

    code_input = st.text_area("Code to analyze:", height=200)

    if st.button("Calculate Metrics") and code_input:
        lines = code_input.split('\n')

        metrics = {
            'total_lines': len(lines),
            'code_lines': len([line for line in lines if
                               line.strip() and not line.strip().startswith('#') and not line.strip().startswith(
                                   '//')]),
            'comment_lines': len(
                [line for line in lines if line.strip().startswith('#') or line.strip().startswith('//')]),
            'blank_lines': len([line for line in lines if not line.strip()]),
            'characters': len(code_input),
            'words': len(code_input.split()),
            'functions': len(re.findall(r'def\s+\w+|function\s+\w+', code_input)),
            'classes': len(re.findall(r'class\s+\w+', code_input))
        }

        # Display metrics in columns
        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Total Lines", metrics['total_lines'])
            st.metric("Code Lines", metrics['code_lines'])
            st.metric("Comment Lines", metrics['comment_lines'])

        with col2:
            st.metric("Blank Lines", metrics['blank_lines'])
            st.metric("Characters", metrics['characters'])
            st.metric("Words", metrics['words'])

        with col3:
            st.metric("Functions", metrics['functions'])
            st.metric("Classes", metrics['classes'])

            # Calculate ratios
            if metrics['total_lines'] > 0:
                comment_ratio = metrics['comment_lines'] / metrics['total_lines'] * 100
                st.metric("Comment Ratio", f"{comment_ratio:.1f}%")


def dependency_analyzer():
    st.subheader("Dependency Analyzer")

    language = st.selectbox("Language:", ["Python", "JavaScript", "Java"])

    code_input = st.text_area("Code to analyze for dependencies:", height=200)

    if st.button("Analyze Dependencies") and code_input:
        dependencies = []

        if language == "Python":
            # Find import statements
            import_matches = re.findall(r'^import\s+([\w\.]+)', code_input, re.MULTILINE)
            from_matches = re.findall(r'^from\s+([\w\.]+)\s+import', code_input, re.MULTILINE)
            dependencies = list(set(import_matches + from_matches))

        elif language == "JavaScript":
            # Find require and import statements
            require_matches = re.findall(r'require\([\'\"]([\w\-\.\/]+)[\'\"]\)', code_input)
            import_matches = re.findall(r'import.*from\s+[\'\"]([\w\-\.\/]+)[\'\"]', code_input)
            dependencies = list(set(require_matches + import_matches))

        elif language == "Java":
            # Find import statements
            import_matches = re.findall(r'^import\s+([\w\.]+)', code_input, re.MULTILINE)
            dependencies = list(set(import_matches))

        if dependencies:
            st.subheader("Dependencies Found:")
            for i, dep in enumerate(dependencies, 1):
                st.write(f"{i}. {dep}")

            # Create downloadable list
            dep_list = '\n'.join(dependencies)
            download_button(dep_list, f"{language.lower()}_dependencies.txt")
        else:
            st.info("No dependencies found in the code.")


def code_quality():
    st.subheader("Code Quality Analyzer")

    code_input = st.text_area("Code to analyze for quality:", height=200)

    if st.button("Analyze Quality") and code_input:
        quality_issues = []
        suggestions = []

        lines = code_input.split('\n')

        # Check for long lines
        long_lines = [i + 1 for i, line in enumerate(lines) if len(line) > 80]
        if long_lines:
            quality_issues.append(f"Long lines (>80 chars): Lines {', '.join(map(str, long_lines[:5]))}")
            suggestions.append("Consider breaking long lines for better readability")

        # Check for deep nesting
        max_indent = 0
        for line in lines:
            if line.strip():
                indent = len(line) - len(line.lstrip())
                max_indent = max(max_indent, indent // 4)  # Assuming 4-space indentation

        if max_indent > 4:
            quality_issues.append(f"Deep nesting detected: {max_indent} levels")
            suggestions.append("Consider refactoring to reduce nesting levels")

        # Check for TODO/FIXME comments
        todo_count = len(re.findall(r'#.*(?:TODO|FIXME|HACK)', code_input, re.IGNORECASE))
        if todo_count > 0:
            quality_issues.append(f"Found {todo_count} TODO/FIXME comments")
            suggestions.append("Address pending TODO and FIXME items")

        # Check for magic numbers
        magic_numbers = re.findall(r'\b(?<![\w\.])\d{2,}\b(?![\w\.])', code_input)
        if len(magic_numbers) > 3:
            quality_issues.append(f"Magic numbers detected: {len(magic_numbers)} instances")
            suggestions.append("Consider using named constants for magic numbers")

        # Display results
        if quality_issues:
            st.subheader("Quality Issues:")
            for issue in quality_issues:
                st.warning(f"⚠️ {issue}")

            st.subheader("Suggestions:")
            for suggestion in suggestions:
                st.info(f"💡 {suggestion}")
        else:
            st.success("✅ No major quality issues detected!")

        # Overall quality score
        score = max(0, 100 - len(quality_issues) * 15)
        st.subheader(f"Code Quality Score: {score}/100")

        if score >= 80:
            st.success("Excellent code quality!")
        elif score >= 60:
            st.warning("Good code quality with room for improvement")
        else:
            st.error("Code quality needs significant improvement")


def performance_analyzer():
    st.subheader("Performance Analyzer")

    code_input = st.text_area("Code to analyze for performance:", height=200)

    if st.button("Analyze Performance") and code_input:
        performance_issues = []
        recommendations = []

        # Check for common performance anti-patterns

        # Nested loops
        nested_loops = len(re.findall(r'for.*:\s*\n.*for.*:', code_input))
        if nested_loops > 0:
            performance_issues.append(f"Nested loops detected: {nested_loops} instances")
            recommendations.append("Consider optimizing nested loops or using more efficient algorithms")

        # String concatenation in loops
        string_concat = len(re.findall(r'for.*:\s*.*\+\s*["\']', code_input))
        if string_concat > 0:
            performance_issues.append("String concatenation in loops detected")
            recommendations.append("Use join() method for string concatenation in loops")

        # Global variables
        global_vars = len(re.findall(r'global\s+\w+', code_input))
        if global_vars > 0:
            performance_issues.append(f"Global variables: {global_vars} instances")
            recommendations.append("Minimize use of global variables for better performance")

        # List comprehensions vs loops
        for_loops = len(re.findall(r'for\s+\w+\s+in.*:\s*\n.*\.append\(', code_input))
        if for_loops > 0:
            performance_issues.append(f"Loops with append(): {for_loops} instances")
            recommendations.append("Consider using list comprehensions for better performance")

        # Display results
        if performance_issues:
            st.subheader("Performance Issues:")
            for issue in performance_issues:
                st.warning(f"⚠️ {issue}")

            st.subheader("Recommendations:")
            for rec in recommendations:
                st.info(f"🚀 {rec}")
        else:
            st.success("✅ No obvious performance issues detected!")

        # Performance score
        score = max(0, 100 - len(performance_issues) * 20)
        st.metric("Performance Score", f"{score}/100")
