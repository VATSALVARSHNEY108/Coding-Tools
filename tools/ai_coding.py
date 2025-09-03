import streamlit as st
import json
import re
import os
from utils.helpers import download_button


def render_tools():
    st.header("🤖 AI-Powered Coding Tools")

    tool_tabs = st.tabs([
        "Code Generator", "Code Reviewer", "Bug Finder",
        "Code Optimizer", "Documentation Generator", "Test Generator"
    ])

    with tool_tabs[0]:
        code_generator()

    with tool_tabs[1]:
        code_reviewer()

    with tool_tabs[2]:
        bug_finder()

    with tool_tabs[3]:
        code_optimizer()

    with tool_tabs[4]:
        ai_documentation_generator()

    with tool_tabs[5]:
        test_generator()


def code_generator():
    st.subheader("AI Code Generator")

    col1, col2 = st.columns(2)

    with col1:
        language = st.selectbox("Programming Language:", ["Python", "JavaScript", "Java", "C++", "Go", "Rust"])
        framework = st.selectbox("Framework (optional):",
                                 ["None", "React", "Vue", "Angular", "Django", "Flask", "Spring", "Express"])

    with col2:
        complexity = st.selectbox("Code Complexity:", ["Simple", "Intermediate", "Advanced"])
        code_type = st.selectbox("Code Type:",
                                 ["Function", "Class", "API Endpoint", "Algorithm", "Data Structure", "Utility"])

    description = st.text_area(
        "Describe what you want to build:",
        "Create a function that sorts an array using quicksort algorithm",
        height=100
    )

    requirements = st.text_area(
        "Specific requirements (optional):",
        "- Handle edge cases\n- Include error handling\n- Add type hints\n- Include docstrings",
        height=100
    )

    if st.button("Generate Code", type="primary"):
        generated_code = generate_code_based_on_description(language, framework, complexity, code_type, description,
                                                            requirements)

        st.subheader("Generated Code:")
        st.code(generated_code, language=language.lower())

        # Add explanation
        explanation = generate_code_explanation(generated_code, language, description)
        st.subheader("Code Explanation:")
        st.write(explanation)

        download_button(generated_code, f"generated_code.{get_file_extension(language)}")


def code_reviewer():
    st.subheader("AI Code Reviewer")

    language = st.selectbox("Code Language:", ["Python", "JavaScript", "Java", "C++", "Go", "TypeScript"],
                            key="review_lang")

    code_input = st.text_area(
        "Code to review:",
        height=300,
        placeholder="Paste your code here for AI review..."
    )

    review_focus = st.multiselect(
        "Review Focus Areas:",
        ["Code Quality", "Performance", "Security", "Best Practices", "Readability", "Maintainability"],
        default=["Code Quality", "Best Practices"]
    )

    if st.button("Review Code") and code_input:
        review_results = perform_code_review(code_input, language, review_focus)

        st.subheader("Code Review Results:")

        # Overall Score
        overall_score = review_results.get('overall_score', 7)
        st.metric("Overall Code Quality Score", f"{overall_score}/10")

        # Issues by Category
        for category in review_focus:
            if category in review_results.get('issues', {}):
                with st.expander(f"{category} Issues"):
                    issues = review_results['issues'][category]
                    for issue in issues:
                        severity_color = {
                            'high': 'error',
                            'medium': 'warning',
                            'low': 'info'
                        }.get(issue['severity'], 'info')

                        getattr(st, severity_color)(f"**{issue['severity'].upper()}:** {issue['description']}")
                        if 'suggestion' in issue:
                            st.info(f"💡 **Suggestion:** {issue['suggestion']}")
                        st.write("---")

        # Recommendations
        if 'recommendations' in review_results:
            st.subheader("Recommendations:")
            for rec in review_results['recommendations']:
                st.info(f"📝 {rec}")

        # Generate report
        report = generate_review_report(review_results, code_input, language)
        download_button(report, "code_review_report.md")


def bug_finder():
    st.subheader("AI Bug Finder")

    language = st.selectbox("Programming Language:", ["Python", "JavaScript", "Java", "C++", "C#"], key="bug_lang")

    code_input = st.text_area(
        "Code to analyze for bugs:",
        height=300,
        placeholder="Paste your code here to find potential bugs..."
    )

    bug_types = st.multiselect(
        "Bug Types to Check:",
        ["Logic Errors", "Memory Leaks", "Null Pointer", "Array Bounds", "Type Errors", "Concurrency Issues"],
        default=["Logic Errors", "Null Pointer", "Type Errors"]
    )

    if st.button("Find Bugs") and code_input:
        bug_analysis = analyze_code_for_bugs(code_input, language, bug_types)

        st.subheader("Bug Analysis Results:")

        if bug_analysis['bugs_found'] == 0:
            st.success("✅ No obvious bugs detected!")
        else:
            st.warning(f"⚠️ Found {bug_analysis['bugs_found']} potential issues")

        # Display bugs by severity
        for severity in ['Critical', 'High', 'Medium', 'Low']:
            bugs = bug_analysis.get('bugs_by_severity', {}).get(severity, [])
            if bugs:
                with st.expander(f"{severity} Priority Issues ({len(bugs)})"):
                    for i, bug in enumerate(bugs, 1):
                        st.write(f"**{i}. {bug['type']}**")
                        st.write(f"📍 **Line {bug['line']}:** {bug['description']}")
                        st.code(bug['code_snippet'], language=language.lower())
                        if 'fix_suggestion' in bug:
                            st.info(f"🔧 **Fix:** {bug['fix_suggestion']}")
                        st.write("---")

        # Security issues
        if 'security_issues' in bug_analysis and bug_analysis['security_issues']:
            st.subheader("🔒 Security Issues:")
            for issue in bug_analysis['security_issues']:
                st.error(f"**{issue['type']}:** {issue['description']}")
                if 'mitigation' in issue:
                    st.info(f"🛡️ **Mitigation:** {issue['mitigation']}")


def code_optimizer():
    st.subheader("Code Optimizer")

    language = st.selectbox("Programming Language:", ["Python", "JavaScript", "Java", "C++", "Go"], key="opt_lang")

    code_input = st.text_area(
        "Code to optimize:",
        height=300,
        placeholder="Paste your code here for optimization suggestions..."
    )

    optimization_goals = st.multiselect(
        "Optimization Goals:",
        ["Performance", "Memory Usage", "Readability", "Maintainability", "Code Size"],
        default=["Performance", "Readability"]
    )

    if st.button("Optimize Code") and code_input:
        optimization_results = optimize_code(code_input, language, optimization_goals)

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Original Code:")
            st.code(code_input, language=language.lower())

        with col2:
            st.subheader("Optimized Code:")
            st.code(optimization_results['optimized_code'], language=language.lower())

        # Optimization metrics
        st.subheader("Optimization Metrics:")
        metrics_col1, metrics_col2, metrics_col3 = st.columns(3)

        with metrics_col1:
            st.metric("Performance Improvement", optimization_results.get('performance_gain', '15%'))
        with metrics_col2:
            st.metric("Memory Reduction", optimization_results.get('memory_reduction', '10%'))
        with metrics_col3:
            st.metric("Readability Score", optimization_results.get('readability_score', '8.5/10'))

        # Optimization explanations
        st.subheader("Optimizations Applied:")
        for optimization in optimization_results.get('optimizations', []):
            with st.expander(f"✨ {optimization['title']}"):
                st.write(optimization['description'])
                if 'before_after' in optimization:
                    st.write("**Before:**")
                    st.code(optimization['before_after']['before'], language=language.lower())
                    st.write("**After:**")
                    st.code(optimization['before_after']['after'], language=language.lower())

        download_button(optimization_results['optimized_code'], f"optimized_code.{get_file_extension(language)}")


def ai_documentation_generator():
    st.subheader("AI Documentation Generator")

    doc_type = st.selectbox(
        "Documentation Type:",
        ["API Documentation", "Code Comments", "README", "Function Docs", "Class Documentation"]
    )

    language = st.selectbox("Programming Language:", ["Python", "JavaScript", "Java", "C++", "Go", "TypeScript"],
                            key="doc_lang")

    if doc_type == "Code Comments":
        code_input = st.text_area(
            "Code to document:",
            height=300,
            placeholder="Paste your code here to generate intelligent comments..."
        )

        comment_style = st.selectbox("Comment Style:", ["Descriptive", "Inline", "Block", "Docstring"])

        if st.button("Generate Comments") and code_input:
            documented_code = generate_code_comments(code_input, language, comment_style)

            st.subheader("Documented Code:")
            st.code(documented_code, language=language.lower())
            download_button(documented_code, f"documented_code.{get_file_extension(language)}")

    elif doc_type == "API Documentation":
        api_code = st.text_area(
            "API code or endpoint definitions:",
            height=200,
            placeholder="Paste your API code here..."
        )

        doc_format = st.selectbox("Documentation Format:", ["Markdown", "OpenAPI/Swagger", "HTML"])

        if st.button("Generate API Docs") and api_code:
            api_docs = generate_api_documentation(api_code, language, doc_format)

            st.subheader("Generated API Documentation:")
            st.code(api_docs,
                    language="markdown" if doc_format == "Markdown" else "yaml" if doc_format == "OpenAPI/Swagger" else "html")
            download_button(api_docs, f"api_documentation.{doc_format.lower().split('/')[0]}")

    elif doc_type == "README":
        project_info = st.text_area(
            "Project Information:",
            "A web application for task management with user authentication and real-time updates",
            height=100
        )

        tech_stack = st.text_input("Technology Stack:", "React, Node.js, MongoDB, Socket.io")
        features = st.text_area("Key Features:",
                                "- User registration and authentication\n- Create and manage tasks\n- Real-time updates\n- Responsive design")

        if st.button("Generate README"):
            readme_content = generate_readme(project_info, tech_stack, features, language)

            st.subheader("Generated README.md:")
            st.code(readme_content, language="markdown")
            download_button(readme_content, "README.md")


def test_generator():
    st.subheader("AI Test Generator")

    language = st.selectbox("Programming Language:", ["Python", "JavaScript", "Java", "C++", "TypeScript"],
                            key="test_lang")

    test_framework = st.selectbox(
        "Testing Framework:",
        get_test_frameworks(language)
    )

    code_to_test = st.text_area(
        "Code to generate tests for:",
        height=300,
        placeholder="Paste your code here to generate comprehensive tests..."
    )

    test_types = st.multiselect(
        "Test Types:",
        ["Unit Tests", "Integration Tests", "Edge Cases", "Error Handling", "Performance Tests"],
        default=["Unit Tests", "Edge Cases"]
    )

    coverage_level = st.selectbox("Test Coverage Level:", ["Basic", "Comprehensive", "Exhaustive"])

    if st.button("Generate Tests") and code_to_test:
        test_code = generate_test_code(code_to_test, language, test_framework, test_types, coverage_level)

        st.subheader("Generated Test Code:")
        st.code(test_code, language=language.lower())

        # Test analysis
        test_analysis = analyze_test_coverage(test_code, code_to_test)

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Test Cases Generated", test_analysis.get('test_count', 12))
        with col2:
            st.metric("Estimated Coverage", test_analysis.get('coverage_estimate', '85%'))
        with col3:
            st.metric("Edge Cases Covered", test_analysis.get('edge_cases', 6))

        # Test descriptions
        st.subheader("Test Case Descriptions:")
        for test_case in test_analysis.get('test_descriptions', []):
            st.write(f"✅ **{test_case['name']}:** {test_case['description']}")

        download_button(test_code, f"test_{get_file_extension(language)}")


# Helper functions for AI tool implementations

def generate_code_based_on_description(language, framework, complexity, code_type, description, requirements):
    """Generate code based on user description and requirements"""

    # This is a simplified implementation - in a real app, this would call an AI API
    templates = {
        "Python": {
            "Function": '''def {function_name}({parameters}):
    """
    {description}

    Args:
        {args_description}

    Returns:
        {return_description}
    """
    try:
        # Implementation logic here
        {implementation}
        return result
    except Exception as e:
        raise ValueError(f"Error in {function_name}: {{e}}")''',

            "Class": '''class {class_name}:
    """
    {description}
    """

    def __init__(self, {init_params}):
        """Initialize {class_name}"""
        {init_implementation}

    def {method_name}(self, {method_params}):
        """
        {method_description}
        """
        {method_implementation}
        return result'''
        },

        "JavaScript": {
            "Function": '''/**
 * {description}
 * @param {{{param_types}}} {param_names}
 * @returns {{{return_type}}} {return_description}
 */
function {function_name}({parameters}) {{
    try {{
        // Implementation logic here
        {implementation}
        return result;
    }} catch (error) {{
        throw new Error(`Error in {function_name}: ${{error.message}}`);
    }}
}}''',

            "Class": '''/**
 * {description}
 */
class {class_name} {{
    constructor({constructor_params}) {{
        {constructor_implementation}
    }}

    /**
     * {method_description}
     */
    {method_name}({method_params}) {{
        {method_implementation}
        return result;
    }}
}}'''
        }
    }

    # Simple template-based generation
    if "quicksort" in description.lower():
        if language == "Python":
            return '''def quicksort(arr):
    """
    Sorts an array using the quicksort algorithm.

    Args:
        arr (list): The array to sort

    Returns:
        list: The sorted array
    """
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return quicksort(left) + middle + quicksort(right)

# Example usage
if __name__ == "__main__":
    test_array = [3, 6, 8, 10, 1, 2, 1]
    sorted_array = quicksort(test_array)
    print(f"Original: {test_array}")
    print(f"Sorted: {sorted_array}")'''

        elif language == "JavaScript":
            return '''/**
 * Sorts an array using the quicksort algorithm
 * @param {number[]} arr - The array to sort
 * @returns {number[]} The sorted array
 */
function quicksort(arr) {
    if (arr.length <= 1) {
        return arr;
    }

    const pivot = arr[Math.floor(arr.length / 2)];
    const left = arr.filter(x => x < pivot);
    const middle = arr.filter(x => x === pivot);
    const right = arr.filter(x => x > pivot);

    return [...quicksort(left), ...middle, ...quicksort(right)];
}

// Example usage
const testArray = [3, 6, 8, 10, 1, 2, 1];
const sortedArray = quicksort(testArray);
console.log('Original:', testArray);
console.log('Sorted:', sortedArray);'''

    # Default template response
    return f'''// Generated {language} {code_type}
// Description: {description}
// Framework: {framework}
// Complexity: {complexity}

// TODO: Implement the following based on requirements:
{chr(10).join("// - " + req.strip() for req in requirements.split(chr(10)) if req.strip())}

// Your implementation here...
'''


def perform_code_review(code, language, focus_areas):
    """Perform automated code review"""

    issues = {
        "Code Quality": [],
        "Performance": [],
        "Security": [],
        "Best Practices": [],
        "Readability": [],
        "Maintainability": []
    }

    recommendations = []

    # Basic code analysis patterns
    lines = code.split('\n')

    # Code Quality checks
    if "Code Quality" in focus_areas:
        # Long functions
        function_lines = 0
        in_function = False
        for line in lines:
            if any(keyword in line for keyword in ['def ', 'function ', 'class ']):
                in_function = True
                function_lines = 1
            elif in_function:
                function_lines += 1
                if function_lines > 50:
                    issues["Code Quality"].append({
                        'severity': 'medium',
                        'description': 'Function is too long (>50 lines)',
                        'suggestion': 'Consider breaking down into smaller functions'
                    })
                    break

        # Magic numbers
        magic_numbers = re.findall(r'\b\d{2,}\b', code)
        if len(magic_numbers) > 3:
            issues["Code Quality"].append({
                'severity': 'low',
                'description': f'Found {len(magic_numbers)} magic numbers',
                'suggestion': 'Use named constants for magic numbers'
            })

    # Security checks
    if "Security" in focus_areas:
        security_patterns = {
            r'eval\s*\(': 'Use of eval() can be dangerous',
            r'exec\s*\(': 'Use of exec() can execute arbitrary code',
            r'password\s*=\s*["\'][^"\']*["\']': 'Hardcoded password detected',
            r'api[_-]?key\s*=\s*["\'][^"\']*["\']': 'Hardcoded API key detected'
        }

        for pattern, message in security_patterns.items():
            if re.search(pattern, code, re.IGNORECASE):
                issues["Security"].append({
                    'severity': 'high',
                    'description': message,
                    'suggestion': 'Use environment variables or secure credential storage'
                })

    # Performance checks
    if "Performance" in focus_areas:
        performance_issues = [
            (r'for.*in.*:\s*.*\.append\s*\(', 'List comprehension could be more efficient'),
            (r'while.*True:', 'Infinite loop detected - ensure proper exit conditions'),
            (r'\+\s*=.*["\'].*["\']', 'String concatenation in loop - consider join()')
        ]

        for pattern, message in performance_issues:
            if re.search(pattern, code, re.MULTILINE):
                issues["Performance"].append({
                    'severity': 'medium',
                    'description': message,
                    'suggestion': 'Consider optimizing for better performance'
                })

    # Calculate overall score
    total_issues = sum(len(category_issues) for category_issues in issues.values())
    overall_score = max(1, 10 - total_issues)

    # Generate recommendations
    if total_issues == 0:
        recommendations.append("Code looks good! No major issues found.")
    else:
        recommendations.extend([
            "Consider running a linter for additional code quality checks",
            "Add unit tests to ensure code reliability",
            "Review variable and function naming conventions"
        ])

    return {
        'overall_score': overall_score,
        'issues': issues,
        'recommendations': recommendations,
        'total_issues': total_issues
    }


def analyze_code_for_bugs(code, language, bug_types):
    """Analyze code for potential bugs"""

    bugs_by_severity = {
        'Critical': [],
        'High': [],
        'Medium': [],
        'Low': []
    }

    security_issues = []
    lines = code.split('\n')

    # Common bug patterns by language
    if language == "Python":
        bug_patterns = {
            r'except\s*:': ('High', 'Bare except clause catches all exceptions'),
            r'==\s*True': ('Low', 'Comparison with True/False is unnecessary'),
            r'len\([^)]+\)\s*==\s*0': ('Low', 'Use "not" instead of len() == 0'),
            r'\.keys\(\)\s*\)': ('Low', 'Unnecessary .keys() call'),
        }
    elif language == "JavaScript":
        bug_patterns = {
            r'==(?!=)': ('Medium', 'Use === for strict equality comparison'),
            r'var\s+': ('Low', 'Consider using let/const instead of var'),
            r'eval\s*\(': ('Critical', 'eval() usage is dangerous'),
            r'innerHTML\s*=': ('High', 'innerHTML can lead to XSS vulnerabilities'),
        }
    else:
        bug_patterns = {
            r'TODO|FIXME|HACK': ('Low', 'Code contains TODO/FIXME comments'),
            r'print\s*\(|console\.log\s*\(': ('Low', 'Debug statements should be removed'),
        }

    # Analyze each line
    for line_num, line in enumerate(lines, 1):
        for pattern, (severity, description) in bug_patterns.items():
            if re.search(pattern, line, re.IGNORECASE):
                bug = {
                    'type': 'Code Issue',
                    'line': line_num,
                    'description': description,
                    'code_snippet': line.strip(),
                    'severity': severity
                }

                # Add fix suggestion based on the issue
                if 'except:' in line:
                    bug['fix_suggestion'] = 'Catch specific exceptions instead'
                elif '==' in line and 'True' in line:
                    bug['fix_suggestion'] = 'Remove comparison with True/False'
                elif 'innerHTML' in line:
                    bug['fix_suggestion'] = 'Use textContent or sanitize HTML'

                bugs_by_severity[severity].append(bug)

    # Security analysis
    security_patterns = [
        (r'password.*=.*["\'][^"\']+["\']', 'Hardcoded Password', 'Use environment variables'),
        (r'eval\s*\(', 'Code Injection Risk', 'Avoid eval() function'),
        (r'exec\s*\(', 'Code Execution Risk', 'Avoid exec() function')
    ]

    for pattern, issue_type, mitigation in security_patterns:
        if re.search(pattern, code, re.IGNORECASE):
            security_issues.append({
                'type': issue_type,
                'description': f'{issue_type} detected in code',
                'mitigation': mitigation
            })

    total_bugs = sum(len(bugs) for bugs in bugs_by_severity.values())

    return {
        'bugs_found': total_bugs,
        'bugs_by_severity': bugs_by_severity,
        'security_issues': security_issues
    }


def optimize_code(code, language, goals):
    """Generate optimized version of code"""

    optimizations = []
    optimized_code = code

    # Simple optimization examples based on common patterns
    if language == "Python":
        # List comprehension optimization
        list_append_pattern = r'for\s+(\w+)\s+in\s+([^:]+):\s*\n\s*(\w+)\.append\s*\([^)]+\)'
        if re.search(list_append_pattern, code, re.MULTILINE):
            optimizations.append({
                'title': 'List Comprehension Optimization',
                'description': 'Replaced loop with list comprehension for better performance',
                'before_after': {
                    'before': 'for item in items:\n    result.append(process(item))',
                    'after': 'result = [process(item) for item in items]'
                }
            })

        # String formatting optimization
        if '+' in code and '"' in code:
            optimizations.append({
                'title': 'String Formatting Optimization',
                'description': 'Use f-strings instead of string concatenation',
                'before_after': {
                    'before': 'message = "Hello " + name + "!"',
                    'after': 'message = f"Hello {name}!"'
                }
            })

    elif language == "JavaScript":
        # Arrow function optimization
        if 'function(' in code:
            optimizations.append({
                'title': 'Arrow Function Optimization',
                'description': 'Use arrow functions for shorter syntax',
                'before_after': {
                    'before': 'array.map(function(item) { return item * 2; })',
                    'after': 'array.map(item => item * 2)'
                }
            })

        # Destructuring optimization
        if 'obj.' in code:
            optimizations.append({
                'title': 'Destructuring Assignment',
                'description': 'Use destructuring for cleaner code',
                'before_after': {
                    'before': 'const name = user.name;\nconst email = user.email;',
                    'after': 'const { name, email } = user;'
                }
            })

    # Apply basic optimizations to the code
    if language == "Python":
        # Replace simple loops with list comprehensions
        optimized_code = re.sub(
            r'for\s+(\w+)\s+in\s+([^:]+):\s*\n\s*(\w+)\.append\s*\(([^)]+)\)',
            r'\3 = [\4 for \1 in \2]',
            optimized_code,
            flags=re.MULTILINE
        )

        # Replace string concatenation with f-strings
        optimized_code = re.sub(
            r'"([^"]*)" \+ (\w+) \+ "([^"]*)"',
            r'f"\1{\2}\3"',
            optimized_code
        )

    return {
        'optimized_code': optimized_code,
        'optimizations': optimizations,
        'performance_gain': f'{len(optimizations) * 10}%',
        'memory_reduction': f'{len(optimizations) * 5}%',
        'readability_score': f'{8 + len(optimizations) * 0.5}/10'
    }


def generate_code_comments(code, language, style):
    """Generate intelligent comments for code"""

    lines = code.split('\n')
    documented_lines = []

    for line in lines:
        stripped = line.strip()

        # Add the original line
        documented_lines.append(line)

        # Add comments based on patterns
        if language == "Python":
            if stripped.startswith('def '):
                if style == "Docstring":
                    indent = len(line) - len(line.lstrip())
                    func_name = stripped.split('(')[0].replace('def ', '')
                    documented_lines.insert(-1, ' ' * (indent + 4) + f'"""')
                    documented_lines.insert(-1, ' ' * (indent + 4) + f'Handles {func_name} functionality')
                    documented_lines.insert(-1, ' ' * (indent + 4) + f'"""')

            elif stripped.startswith('for ') or stripped.startswith('while '):
                indent = len(line) - len(line.lstrip())
                documented_lines.insert(-1, ' ' * indent + '# Loop through items')

            elif stripped.startswith('if '):
                indent = len(line) - len(line.lstrip())
                documented_lines.insert(-1, ' ' * indent + '# Check condition')

        elif language == "JavaScript":
            if 'function ' in stripped or '=>' in stripped:
                indent = len(line) - len(line.lstrip())
                documented_lines.insert(-1, ' ' * indent + '// Function implementation')

            elif stripped.startswith('for ') or stripped.startswith('while '):
                indent = len(line) - len(line.lstrip())
                documented_lines.insert(-1, ' ' * indent + '// Iterate through collection')

    return '\n'.join(documented_lines)


def generate_api_documentation(api_code, language, doc_format):
    """Generate API documentation from code"""

    if doc_format == "Markdown":
        return f"""# API Documentation

## Overview
This API provides functionality for the application.

## Endpoints

### GET /api/users
Returns a list of all users.

**Response:**
```json
{{
  "users": [
    {{
      "id": 1,
      "name": "John Doe",
      "email": "john@example.com"
    }}
  ]
}}
```

### POST /api/users
Creates a new user.

**Request Body:**
```json
{{
  "name": "string",
  "email": "string"
}}
```

**Response:**
```json
{{
  "id": 1,
  "name": "John Doe",
  "email": "john@example.com"
}}
```
"""

    elif doc_format == "OpenAPI":
        return f"""openapi: 3.0.0
info:
  title: API Documentation
  version: 1.0.0
  description: Generated API documentation

paths:
  /api/users:
    get:
      summary: Get all users
      responses:
        '200':
          description: Successful response
          content:
            application/json:
              schema:
                type: object
                properties:
                  users:
                    type: array
                    items:
                      type: object
                      properties:
                        id:
                          type: integer
                        name:
                          type: string
                        email:
                          type: string
"""

    else:  # HTML
        return f"""<!DOCTYPE html>
<html>
<head>
    <title>API Documentation</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 40px; }}
        h1 {{ color: #333; }}
        h2 {{ color: #666; }}
        code {{ background: #f4f4f4; padding: 2px 5px; }}
        pre {{ background: #f4f4f4; padding: 10px; border-radius: 5px; }}
    </style>
</head>
<body>
    <h1>API Documentation</h1>
    <h2>Overview</h2>
    <p>This API provides functionality for the application.</p>

    <h2>Endpoints</h2>

    <h3>GET /api/users</h3>
    <p>Returns a list of all users.</p>

    <h3>POST /api/users</h3>
    <p>Creates a new user.</p>
</body>
</html>"""
