import streamlit as st
import json
import re
from utils.helpers import download_button


def render_tools():
    st.header("📝 Documentation & Writing Tools")

    tool_tabs = st.tabs([
        "Markdown Editor", "Technical Writer", "Changelog Generator",
        "License Generator", "Badge Generator", "Style Guide Generator"
    ])

    with tool_tabs[0]:
        markdown_editor()

    with tool_tabs[1]:
        technical_writer()

    with tool_tabs[2]:
        changelog_generator()

    with tool_tabs[3]:
        license_generator()

    with tool_tabs[4]:
        badge_generator()

    with tool_tabs[5]:
        style_guide_generator()


def markdown_editor():
    st.subheader("Markdown Editor & Preview")

    col1, col2 = st.columns(2)

    with col1:
        st.write("**Markdown Input:**")

        # Quick insert buttons
        button_col1, button_col2, button_col3 = st.columns(3)

        with button_col1:
            if st.button("**Bold**"):
                st.session_state.md_insert = "**bold text**"
            if st.button("*Italic*"):
                st.session_state.md_insert = "*italic text*"

        with button_col2:
            if st.button("# Header"):
                st.session_state.md_insert = "# Header 1"
            if st.button("Link"):
                st.session_state.md_insert = "[link text](https://example.com)"

        with button_col3:
            if st.button("Code"):
                st.session_state.md_insert = "`inline code`"
            if st.button("List"):
                st.session_state.md_insert = "- List item"

        markdown_input = st.text_area(
            "Write your markdown here:",
            value=st.session_state.get('md_insert', '''# My Documentation

## Introduction

This is a **sample document** written in *Markdown*.

### Features

- Easy to write
- Easy to read
- Converts to HTML

### Code Example

```python
def hello_world():
    print("Hello, World!")
```

## Conclusion

This is a sample markdown document.'''),
            height=400
        )

    with col2:
        st.write("**Preview:**")
        if markdown_input:
            st.markdown(markdown_input)

        if markdown_input:
            download_button(markdown_input, "document.md")


def technical_writer():
    st.subheader("Technical Writing Assistant")

    document_type = st.selectbox(
        "Document Type:",
        ["README", "API Documentation", "Tutorial", "User Guide", "Architecture Document"]
    )

    project_name = st.text_input("Project Name:", placeholder="My Awesome Project")
    description = st.text_area("Brief Description:", placeholder="Describe your project or topic...")

    if st.button("Generate Template") and project_name and description:
        if document_type == "README":
            template = f"""# {project_name}

{description}

## Installation

```bash
# Add installation instructions here
npm install {project_name.lower().replace(' ', '-')}
```

## Usage

```python
# Add usage examples here
```

## Features

- Feature 1
- Feature 2
- Feature 3

## Contributing

1. Fork the repository
2. Create your feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.
"""
        elif document_type == "API Documentation":
            template = f"""# {project_name} API Documentation

{description}

## Base URL
```
https://api.example.com/v1
```

## Authentication
```http
Authorization: Bearer YOUR_API_KEY
```

## Endpoints

### GET /endpoint
Returns a list of items.

**Parameters:**
- `limit` (optional): Number of items to return
- `offset` (optional): Number of items to skip

**Response:**
```json
{{
    "data": [],
    "meta": {{
        "total": 0,
        "limit": 20,
        "offset": 0
    }}
}}
```

## Error Codes

| Code | Description |
|------|-------------|
| 400  | Bad Request |
| 401  | Unauthorized |
| 404  | Not Found |
| 500  | Server Error |
"""
        else:
            template = f"""# {project_name} - {document_type}

{description}

## Overview

Brief overview of the topic.

## Prerequisites

- Requirement 1
- Requirement 2

## Steps

1. Step one
2. Step two
3. Step three

## Troubleshooting

Common issues and solutions.

## Additional Resources

- [Link 1](https://example.com)
- [Link 2](https://example.com)
"""

        st.subheader("Generated Template:")
        st.code(template, language="markdown")
        download_button(template, f"{document_type.lower().replace(' ', '_')}.md")


def changelog_generator():
    st.subheader("Changelog Generator")

    version = st.text_input("Version Number:", placeholder="v1.0.0")
    release_date = st.date_input("Release Date:")

    col1, col2 = st.columns(2)

    with col1:
        added_features = st.text_area("Added Features (one per line):", height=100)
        changed_items = st.text_area("Changed Items (one per line):", height=100)

    with col2:
        fixed_bugs = st.text_area("Fixed Bugs (one per line):", height=100)
        removed_items = st.text_area("Removed Items (one per line):", height=100)

    if st.button("Generate Changelog") and version:
        changelog = f"""# Changelog

## [{version}] - {release_date}

"""
        if added_features:
            changelog += "### Added\n"
            for feature in added_features.strip().split('\n'):
                if feature.strip():
                    changelog += f"- {feature.strip()}\n"
            changelog += "\n"

        if changed_items:
            changelog += "### Changed\n"
            for item in changed_items.strip().split('\n'):
                if item.strip():
                    changelog += f"- {item.strip()}\n"
            changelog += "\n"

        if fixed_bugs:
            changelog += "### Fixed\n"
            for bug in fixed_bugs.strip().split('\n'):
                if bug.strip():
                    changelog += f"- {bug.strip()}\n"
            changelog += "\n"

        if removed_items:
            changelog += "### Removed\n"
            for item in removed_items.strip().split('\n'):
                if item.strip():
                    changelog += f"- {item.strip()}\n"

        st.subheader("Generated Changelog:")
        st.code(changelog, language="markdown")
        download_button(changelog, "CHANGELOG.md")


def license_generator():
    st.subheader("License Generator")

    license_type = st.selectbox(
        "License Type:",
        ["MIT", "Apache 2.0", "GPL v3", "BSD 3-Clause", "ISC"]
    )

    author_name = st.text_input("Author/Organization Name:")
    year = st.number_input("Year:", min_value=1900, max_value=2100, value=2024)

    if st.button("Generate License") and author_name:
        if license_type == "MIT":
            license_text = f"""MIT License

Copyright (c) {year} {author_name}

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE."""
        else:
            license_text = f"""{license_type} License

Copyright (c) {year} {author_name}

[Full {license_type} license text would be inserted here]
"""

        st.subheader("Generated License:")
        st.code(license_text)
        download_button(license_text, "LICENSE")


def badge_generator():
    st.subheader("Badge Generator")

    badge_type = st.selectbox(
        "Badge Type:",
        ["Build Status", "Version", "License", "Download Count", "Custom"]
    )

    if badge_type == "Custom":
        label = st.text_input("Badge Label:", placeholder="label")
        message = st.text_input("Badge Message:", placeholder="message")
        color = st.selectbox("Badge Color:",
                             ["brightgreen", "green", "yellowgreen", "yellow", "orange", "red", "lightgrey", "blue"])
    else:
        if badge_type == "Build Status":
            label, message, color = "build", "passing", "brightgreen"
        elif badge_type == "Version":
            label, message, color = "version", "v1.0.0", "blue"
        elif badge_type == "License":
            label, message, color = "license", "MIT", "green"
        else:
            label, message, color = "downloads", "1k", "brightgreen"

    if label and message:
        badge_url = f"https://img.shields.io/badge/{label}-{message}-{color}"
        markdown_badge = f"![{label}]({badge_url})"
        html_badge = f'<img src="{badge_url}" alt="{label}">'

        st.subheader("Badge Preview:")
        st.image(badge_url)

        st.subheader("Badge Code:")
        st.text("Markdown:")
        st.code(markdown_badge)
        st.text("HTML:")
        st.code(html_badge)

        download_button(markdown_badge, "badge.md")


def style_guide_generator():
    st.subheader("Documentation Style Guide Generator")

    project_name = st.text_input("Project Name:")
    organization = st.text_input("Organization/Team:")

    if st.button("Generate Style Guide") and project_name:
        style_guide = f"""# {project_name} Documentation Style Guide

*Maintained by: {organization}*

## Writing Principles

### 1. Clarity First
- Use simple, clear language
- Avoid jargon unless necessary
- Define technical terms when first used

### 2. Consistency
- Use consistent terminology throughout
- Follow the same structure for similar content
- Maintain consistent formatting

### 3. Accessibility
- Write for different skill levels
- Provide examples and use cases
- Include visual aids when helpful

## Language Guidelines

### Tone and Voice
- **Professional yet friendly**: Maintain professionalism while being approachable
- **Direct and concise**: Get to the point quickly
- **Helpful and supportive**: Focus on helping users succeed

### Grammar and Style
- Use active voice when possible
- Write in second person ("you") for instructions
- Use present tense for current features
- Use sentence case for headings

## Content Structure

### Page Organization
1. **Title**: Clear, descriptive page title
2. **Overview**: Brief description of the topic
3. **Prerequisites**: What users need to know first
4. **Step-by-step instructions**: Numbered lists for procedures
5. **Examples**: Code samples and use cases
6. **Troubleshooting**: Common issues and solutions
7. **Related links**: Additional resources

### Code Documentation
- Use syntax highlighting for all code blocks
- Include comments explaining complex logic
- Provide complete, runnable examples
- Show both input and expected output

## Formatting Standards

### Headings
- Use # for page titles
- Use ## for main sections
- Use ### for subsections
- Limit to 4 heading levels maximum

### Lists
- Use numbered lists for sequential steps
- Use bullet points for feature lists
- Keep list items parallel in structure

### Code and Technical Terms
- Use backticks for `inline code`
- Use code blocks for multi-line examples
- Bold important **UI elements**
- Italicize *emphasis* and new terms

### Links and References
- Use descriptive link text (not "click here")
- Link to relevant sections within documentation
- Include external links for additional context

## Review Process

### Before Publishing
- [ ] Content is accurate and up-to-date
- [ ] Grammar and spelling checked
- [ ] Links work correctly
- [ ] Code examples tested
- [ ] Screenshots are current
- [ ] Follows style guide standards

### Regular Maintenance
- Review quarterly for accuracy
- Update screenshots as UI changes
- Verify all links still work
- Update code examples for new versions

## Contact

For questions about this style guide or documentation standards, contact: {organization}
"""

        st.subheader("Generated Style Guide:")
        st.code(style_guide, language="markdown")
        download_button(style_guide, "style_guide.md")