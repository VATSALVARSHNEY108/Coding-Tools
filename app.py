import streamlit as st
import importlib
from pathlib import Path

# Import all tool modules
from tools import (
    code_writing, code_conversion, code_analysis, security_testing,
    build_deployment, api_integration, frontend_tools, backend_database,
    version_control, ai_coding, documentation
)


def main():
    st.set_page_config(
        page_title="Developer Tools Platform",
        page_icon="🛠️",
        layout="wide",
        initial_sidebar_state="collapsed"
    )

    # Custom CSS for individual tool boxes
    st.markdown("""
    <style>
    .tool-box {
        background: linear-gradient(135deg, #262730 0%, #1a1d24 100%);
        padding: 1.5rem;
        border-radius: 15px;
        border: 1px solid #ff6b6b;
        margin: 0.8rem;
        box-shadow: 0 8px 32px rgba(255, 107, 107, 0.1);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        cursor: pointer;
        position: relative;
        overflow: hidden;
    }
    .tool-box:hover {
        transform: translateY(-8px);
        box-shadow: 0 20px 60px rgba(255, 107, 107, 0.3);
        border-color: #4ecdc4;
    }
    .tool-box::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 3px;
        background: linear-gradient(90deg, #ff6b6b, #4ecdc4);
    }
    .tool-icon {
        font-size: 2.5rem;
        margin-bottom: 1rem;
        display: block;
    }
    .tool-title {
        color: #ff6b6b;
        font-size: 1.1rem;
        font-weight: bold;
        margin-bottom: 0.5rem;
        line-height: 1.3;
    }
    .tool-description {
        color: #b0b3b8;
        font-size: 0.85rem;
        line-height: 1.4;
    }
    .grid-container {
        padding: 2rem 1rem;
    }
    .section-header {
        background: linear-gradient(135deg, #ff6b6b 0%, #4ecdc4 100%);
        padding: 1.5rem;
        border-radius: 15px;
        text-align: center;
        margin: 2rem 0 1rem 0;
        box-shadow: 0 10px 40px rgba(255, 107, 107, 0.2);
    }
    .main-title {
        background: linear-gradient(135deg, #ff6b6b, #4ecdc4);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        text-align: center;
        font-size: 3rem;
        font-weight: bold;
        margin-bottom: 0.5rem;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown('<h1 class="main-title">🛠️ Developer Tools Platform</h1>', unsafe_allow_html=True)
    st.markdown(
        "<div style='text-align: center; color: #b0b3b8; font-size: 1.2rem; margin-bottom: 2rem;'>Click any tool to start using it instantly</div>",
        unsafe_allow_html=True)

    # Define all individual tools with their details
    all_tools = {
        # Code Writing & Formatting
        "Code Formatter": {"icon": "🖋️", "desc": "Format and beautify your code with proper indentation",
                           "func": code_writing.code_formatter, "category": "Code Writing"},
        "Syntax Highlighter": {"icon": "🎨", "desc": "Add syntax highlighting to your code snippets",
                               "func": code_writing.syntax_highlighter, "category": "Code Writing"},
        "Code Minifier": {"icon": "📦", "desc": "Compress and minify your code to reduce file size",
                          "func": code_writing.code_minifier, "category": "Code Writing"},
        "Code Beautifier": {"icon": "✨", "desc": "Make your code more readable and well-structured",
                            "func": code_writing.code_beautifier, "category": "Code Writing"},
        "Indentation Fixer": {"icon": "📏", "desc": "Fix indentation issues in your code",
                              "func": code_writing.indentation_fixer, "category": "Code Writing"},
        "Comment Generator": {"icon": "💬", "desc": "Generate meaningful comments for your code",
                              "func": code_writing.comment_generator, "category": "Code Writing"},


        # Code Conversion & Generators
        "Base64 Tool": {"icon": "🔄", "desc": "Encode and decode Base64 data", "func": code_conversion.base64_tool,
                        "category": "Conversion"},
        "URL Encoder/Decoder": {"icon": "🌐", "desc": "Encode and decode URL strings",
                                "func": code_conversion.url_encoder_decoder, "category": "Conversion"},
        "JSON to CSV": {"icon": "📋", "desc": "Convert JSON data to CSV format", "func": code_conversion.json_to_csv,
                        "category": "Conversion"},
        "Hash Generator": {"icon": "🔐", "desc": "Generate MD5, SHA1, SHA256 hashes",
                           "func": code_conversion.hash_generator, "category": "Conversion"},
        "QR Code Generator": {"icon": "📱", "desc": "Create QR codes for text or URLs",
                              "func": code_conversion.qr_code_generator, "category": "Conversion"},
        "SQL Generator": {"icon": "🗄️", "desc": "Generate SQL queries and schemas",
                          "func": code_conversion.sql_generator, "category": "Conversion"},
        "Regex Generator": {"icon": "🔍", "desc": "Generate regular expressions",
                            "func": code_conversion.regex_generator, "category": "Conversion"},

        # Code Analysis Tools
        "Code Complexity": {"icon": "🔍", "desc": "Analyze code complexity and metrics",
                            "func": code_analysis.code_complexity, "category": "Analysis"},
        "Syntax Checker": {"icon": "✅", "desc": "Check code syntax for errors", "func": code_analysis.syntax_checker,
                           "category": "Analysis"},
        "Code Metrics": {"icon": "📊", "desc": "Calculate various code quality metrics",
                         "func": code_analysis.code_metrics, "category": "Analysis"},
        "Dependency Analyzer": {"icon": "🔗", "desc": "Analyze code dependencies and imports",
                                "func": code_analysis.dependency_analyzer, "category": "Analysis"},
        "Code Quality": {"icon": "⭐", "desc": "Assess overall code quality score", "func": code_analysis.code_quality,
                         "category": "Analysis"},
        "Performance Analyzer": {"icon": "⚡", "desc": "Analyze code performance bottlenecks",
                                 "func": code_analysis.performance_analyzer, "category": "Analysis"},

        # Security & Testing Tools
        "Password Generator": {"icon": "🔒", "desc": "Generate secure passwords with custom rules",
                               "func": security_testing.password_generator, "category": "Security"},
        "Security Scanner": {"icon": "🛡️", "desc": "Scan code for security vulnerabilities",
                             "func": security_testing.security_scanner, "category": "Security"},
        "SQL Injection Tester": {"icon": "💉", "desc": "Test for SQL injection vulnerabilities",
                                 "func": security_testing.sql_injection_tester, "category": "Security"},
        "XSS Checker": {"icon": "🚨", "desc": "Check for cross-site scripting vulnerabilities",
                        "func": security_testing.xss_checker, "category": "Security"},
        "Hash Validator": {"icon": "🔍", "desc": "Validate and verify hash checksums",
                           "func": security_testing.hash_validator, "category": "Security"},
        "JWT Decoder": {"icon": "🎫", "desc": "Decode and analyze JWT tokens", "func": security_testing.jwt_decoder,
                        "category": "Security"},
        "Encryption Tools": {"icon": "🔐", "desc": "Encrypt and decrypt text data",
                             "func": security_testing.encryption_tools, "category": "Security"},

        # Build & Deployment
        "Dockerfile Generator": {"icon": "🐳", "desc": "Generate Dockerfiles for your projects",
                                 "func": build_deployment.dockerfile_generator, "category": "Deployment"},
        "Docker Compose": {"icon": "📦", "desc": "Create docker-compose.yml files",
                           "func": build_deployment.docker_compose_generator, "category": "Deployment"},
        "CI/CD Pipeline": {"icon": "🚀", "desc": "Generate CI/CD pipeline configurations",
                           "func": build_deployment.cicd_pipeline_generator, "category": "Deployment"},
        "Package.json Creator": {"icon": "📄", "desc": "Create package.json files for Node.js",
                                 "func": build_deployment.package_json_creator, "category": "Deployment"},
        "Requirements Generator": {"icon": "📋", "desc": "Generate requirements.txt for Python",
                                   "func": build_deployment.requirements_generator, "category": "Deployment"},
        "Environment Config": {"icon": "⚙️", "desc": "Create environment configuration files",
                               "func": build_deployment.environment_config, "category": "Deployment"},

        # API & Integration
        "API Tester": {"icon": "🔌", "desc": "Test REST APIs with different methods", "func": api_integration.api_tester,
                       "category": "API"},
        "Webhook Simulator": {"icon": "📡", "desc": "Simulate webhook requests and responses",
                              "func": api_integration.webhook_simulator, "category": "API"},
        "OpenAPI Generator": {"icon": "📖", "desc": "Generate OpenAPI/Swagger specifications",
                              "func": api_integration.openapi_generator, "category": "API"},
        "GraphQL Builder": {"icon": "🔮", "desc": "Build GraphQL queries and mutations",
                            "func": api_integration.graphql_builder, "category": "API"},
        "Postman Collection": {"icon": "📮", "desc": "Generate Postman collection files",
                               "func": api_integration.postman_generator, "category": "API"},
        "API Docs Generator": {"icon": "📚", "desc": "Generate API documentation",
                               "func": api_integration.api_docs_generator, "category": "API"},

        # Frontend Tools
        "CSS Generator": {"icon": "🎨", "desc": "Generate CSS styles and animations",
                          "func": frontend_tools.css_generator, "category": "Frontend"},
        "HTML Validator": {"icon": "✅", "desc": "Validate HTML markup and structure",
                           "func": frontend_tools.html_validator, "category": "Frontend"},
        "Color Palette": {"icon": "🌈", "desc": "Generate beautiful color palettes",
                          "func": frontend_tools.color_palette_generator, "category": "Frontend"},
        "Responsive Tester": {"icon": "📱", "desc": "Test responsive design breakpoints",
                              "func": frontend_tools.responsive_tester, "category": "Frontend"},
        "SEO Meta Generator": {"icon": "🔍", "desc": "Generate SEO meta tags", "func": frontend_tools.seo_meta_generator,
                               "category": "Frontend"},
        "Icon Generator": {"icon": "🖼️", "desc": "Generate favicon and app icons",
                           "func": frontend_tools.icon_generator, "category": "Frontend"},

        # Backend & Database
        "SQL Query Builder": {"icon": "🗄️", "desc": "Build complex SQL queries visually",
                              "func": backend_database.sql_query_builder, "category": "Database"},
        "Schema Generator": {"icon": "📊", "desc": "Generate database schema designs",
                             "func": backend_database.database_schema_generator, "category": "Database"},
        "API Endpoint Generator": {"icon": "🔗", "desc": "Generate REST API endpoints",
                                   "func": backend_database.api_endpoint_generator, "category": "Database"},
        "Migration Generator": {"icon": "📈", "desc": "Create database migration scripts",
                                "func": backend_database.database_migration_generator, "category": "Database"},
        "ORM Model Generator": {"icon": "🏗️", "desc": "Generate ORM model definitions",
                                "func": backend_database.orm_model_generator, "category": "Database"},
        "Connection Builder": {"icon": "🔌", "desc": "Build database connection strings",
                               "func": backend_database.connection_string_builder, "category": "Database"},

        # Version Control
        "Git Command Generator": {"icon": "📊", "desc": "Generate Git commands for workflows",
                                  "func": version_control.git_command_generator, "category": "Git"},
        "Gitignore Generator": {"icon": "🚫", "desc": "Generate .gitignore files",
                                "func": version_control.gitignore_generator, "category": "Git"},
        "Commit Message": {"icon": "💬", "desc": "Generate meaningful commit messages",
                           "func": version_control.commit_message_generator, "category": "Git"},
        "Branch Strategy": {"icon": "🌳", "desc": "Plan Git branching strategies",
                            "func": version_control.branch_strategy_helper, "category": "Git"},
        "Git Hooks": {"icon": "🎣", "desc": "Generate Git hook scripts", "func": version_control.git_hooks_generator,
                      "category": "Git"},
        "Release Notes": {"icon": "📋", "desc": "Generate release notes",
                          "func": version_control.release_notes_generator, "category": "Git"},

        # AI-Powered Tools
        "Code Generator": {"icon": "🤖", "desc": "Generate code using AI assistance", "func": ai_coding.code_generator,
                           "category": "AI"},
        "Code Reviewer": {"icon": "👁️", "desc": "AI-powered code review and suggestions",
                          "func": ai_coding.code_reviewer, "category": "AI"},
        "Bug Finder": {"icon": "🐛", "desc": "Find potential bugs in your code", "func": ai_coding.bug_finder,
                       "category": "AI"},
        "Code Optimizer": {"icon": "⚡", "desc": "Optimize code for better performance",
                           "func": ai_coding.code_optimizer, "category": "AI"},
        "AI Documentation": {"icon": "📖", "desc": "Generate documentation with AI",
                             "func": ai_coding.ai_documentation_generator, "category": "AI"},
        "Test Generator": {"icon": "🧪", "desc": "Generate unit tests automatically", "func": ai_coding.test_generator,
                           "category": "AI"},

        # Documentation Tools
        "Markdown Editor": {"icon": "📝", "desc": "Edit and preview Markdown documents",
                            "func": documentation.markdown_editor, "category": "Docs"},
        "Technical Writer": {"icon": "✍️", "desc": "Generate technical documentation",
                             "func": documentation.technical_writer, "category": "Docs"},
        "Changelog Generator": {"icon": "📋", "desc": "Generate project changelogs",
                                "func": documentation.changelog_generator, "category": "Docs"},
        "License Generator": {"icon": "⚖️", "desc": "Generate software licenses",
                              "func": documentation.license_generator, "category": "Docs"},
        "Badge Generator": {"icon": "🏷️", "desc": "Generate GitHub badges", "func": documentation.badge_generator,
                            "category": "Docs"},
        "Style Guide": {"icon": "📐", "desc": "Generate documentation style guides",
                        "func": documentation.style_guide_generator, "category": "Docs"}
    }

    # Session state for selected tool
    if 'selected_tool' not in st.session_state:
        st.session_state.selected_tool = None

    # If a tool is selected, show it
    if st.session_state.selected_tool:
        tool_name = st.session_state.selected_tool
        tool_info = all_tools[tool_name]

        # Back button and tool header
        col1, col2 = st.columns([1, 6])
        with col1:
            if st.button("← Back to Tools", key="back_btn"):
                st.session_state.selected_tool = None
                st.rerun()

        with col2:
            st.markdown(f"""
            <div style="display: flex; align-items: center; margin-bottom: 2rem;">
                <span style="font-size: 2.5rem; margin-right: 1rem;">{tool_info['icon']}</span>
                <div>
                    <h2 style="margin: 0; color: #ff6b6b;">{tool_name}</h2>
                    <p style="margin: 0; color: #b0b3b8;">{tool_info['desc']}</p>
                </div>
            </div>
            """, unsafe_allow_html=True)

        # Execute the selected tool
        with st.container():
            tool_info['func']()

    else:
        # Show all tools in grid layout
        st.markdown('<div class="grid-container">', unsafe_allow_html=True)

        # Create responsive grid
        cols_per_row = 4
        tools_list = list(all_tools.items())

        for i in range(0, len(tools_list), cols_per_row):
            cols = st.columns(cols_per_row)
            for j, (tool_name, tool_info) in enumerate(tools_list[i:i + cols_per_row]):
                if j < len(cols):
                    with cols[j]:
                        # Create clickable tool box
                        if st.button(
                                f"{tool_info['icon']}\n\n**{tool_name}**\n\n{tool_info['desc']}",
                                key=f"tool_{i}_{j}",
                                help=f"Click to use {tool_name}"
                        ):
                            st.session_state.selected_tool = tool_name
                            st.rerun()

                        # Custom styling for each box
                        st.markdown(f"""
                        <style>
                        div[data-testid="column"]:nth-child({j + 1}) button {{
                            background: linear-gradient(135deg, #262730 0%, #1a1d24 100%) !important;
                            border: 1px solid #ff6b6b !important;
                            border-radius: 15px !important;
                            padding: 1.5rem !important;
                            height: 200px !important;
                            width: 100% !important;
                            color: #fafafa !important;
                            font-size: 0.9rem !important;
                            transition: all 0.3s ease !important;
                            margin-bottom: 1rem !important;
                        }}
                        div[data-testid="column"]:nth-child({j + 1}) button:hover {{
                            transform: translateY(-5px) !important;
                            box-shadow: 0 15px 40px rgba(255, 107, 107, 0.3) !important;
                            border-color: #4ecdc4 !important;
                        }}
                        </style>
                        """, unsafe_allow_html=True)

        st.markdown('</div>', unsafe_allow_html=True)

    # Footer
    st.markdown("---")
    st.markdown(
        "<div style='text-align: center; color: #666;'>"
        "Built with ❤️ using Streamlit | Developer Tools Platform v1.0"
        "</div>",
        unsafe_allow_html=True
    )


if __name__ == "__main__":
    main()
