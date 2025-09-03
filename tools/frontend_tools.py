import streamlit as st
import json
import re
from utils.helpers import download_button


def render_tools():
    st.header("🎨 Frontend Coding Tools")

    tool_tabs = st.tabs([
        "CSS Generator", "HTML Validator", "Color Palette Generator",
        "Responsive Design Tester", "SEO Meta Generator", "Icon Generator"
    ])

    with tool_tabs[0]:
        css_generator()

    with tool_tabs[1]:
        html_validator()

    with tool_tabs[2]:
        color_palette_generator()

    with tool_tabs[3]:
        responsive_tester()

    with tool_tabs[4]:
        seo_meta_generator()

    with tool_tabs[5]:
        icon_generator()


def css_generator():
    st.subheader("CSS Code Generator")

    generator_type = st.selectbox(
        "Generator Type:",
        ["Flexbox Layout", "Grid Layout", "Button Styles", "Card Component", "Loading Animation", "Gradient Background"]
    )

    if generator_type == "Flexbox Layout":
        flexbox_generator()
    elif generator_type == "Grid Layout":
        grid_generator()
    elif generator_type == "Button Styles":
        button_generator()
    elif generator_type == "Card Component":
        card_generator()
    elif generator_type == "Loading Animation":
        loading_animation_generator()
    elif generator_type == "Gradient Background":
        gradient_generator()


def flexbox_generator():
    st.subheader("Flexbox Layout Generator")

    col1, col2 = st.columns(2)

    with col1:
        flex_direction = st.selectbox("Flex Direction:", ["row", "row-reverse", "column", "column-reverse"])
        justify_content = st.selectbox("Justify Content:",
                                       ["flex-start", "flex-end", "center", "space-between", "space-around",
                                        "space-evenly"])
        align_items = st.selectbox("Align Items:", ["stretch", "flex-start", "flex-end", "center", "baseline"])

    with col2:
        flex_wrap = st.selectbox("Flex Wrap:", ["nowrap", "wrap", "wrap-reverse"])
        gap = st.number_input("Gap (px):", min_value=0, max_value=100, value=10)
        container_height = st.number_input("Container Height (px):", min_value=100, max_value=1000, value=400)

    if st.button("Generate Flexbox CSS"):
        css_code = f""".flex-container {{
    display: flex;
    flex-direction: {flex_direction};
    justify-content: {justify_content};
    align-items: {align_items};
    flex-wrap: {flex_wrap};
    gap: {gap}px;
    height: {container_height}px;
    padding: 20px;
    border: 1px solid #ddd;
    box-sizing: border-box;
}}

.flex-item {{
    background-color: #f0f0f0;
    padding: 20px;
    border: 1px solid #ccc;
    border-radius: 4px;
    text-align: center;
    min-width: 100px;
}}

/* Optional: Make items responsive */
@media (max-width: 768px) {{
    .flex-container {{
        flex-direction: column;
    }}
}}"""

        html_example = f"""<!-- HTML Example -->
<div class="flex-container">
    <div class="flex-item">Item 1</div>
    <div class="flex-item">Item 2</div>
    <div class="flex-item">Item 3</div>
    <div class="flex-item">Item 4</div>
</div>"""

        st.subheader("Generated CSS:")
        st.code(css_code, language="css")

        st.subheader("HTML Example:")
        st.code(html_example, language="html")

        download_button(css_code + "\n\n" + html_example, "flexbox_layout.css")


def grid_generator():
    st.subheader("CSS Grid Generator")

    col1, col2 = st.columns(2)

    with col1:
        grid_columns = st.number_input("Number of Columns:", min_value=1, max_value=12, value=3)
        grid_rows = st.number_input("Number of Rows:", min_value=1, max_value=10, value=3)
        column_gap = st.number_input("Column Gap (px):", min_value=0, max_value=50, value=20)

    with col2:
        row_gap = st.number_input("Row Gap (px):", min_value=0, max_value=50, value=20)
        auto_fit = st.checkbox("Auto-fit columns (responsive)")
        min_column_width = st.number_input("Min Column Width (px):", min_value=100, max_value=500,
                                           value=250) if auto_fit else 250

    if st.button("Generate Grid CSS"):
        if auto_fit:
            grid_template = f"repeat(auto-fit, minmax({min_column_width}px, 1fr))"
        else:
            grid_template = f"repeat({grid_columns}, 1fr)"

        css_code = f""".grid-container {{
    display: grid;
    grid-template-columns: {grid_template};
    grid-template-rows: repeat({grid_rows}, auto);
    gap: {row_gap}px {column_gap}px;
    padding: 20px;
}}

.grid-item {{
    background-color: #f0f0f0;
    padding: 20px;
    border: 1px solid #ccc;
    border-radius: 8px;
    text-align: center;
}}

/* Responsive adjustments */
@media (max-width: 768px) {{
    .grid-container {{
        grid-template-columns: 1fr;
        gap: {min(row_gap, column_gap)}px;
    }}
}}"""

        html_example = f"""<!-- HTML Example -->
<div class="grid-container">
    {"".join(f'<div class="grid-item">Grid Item {i + 1}</div>' for i in range(grid_columns * grid_rows))}
</div>"""

        st.subheader("Generated CSS:")
        st.code(css_code, language="css")

        st.subheader("HTML Example:")
        st.code(html_example, language="html")

        download_button(css_code + "\n\n" + html_example, "grid_layout.css")


def button_generator():
    st.subheader("Button Style Generator")

    col1, col2 = st.columns(2)

    with col1:
        button_style = st.selectbox("Button Style:", ["Primary", "Secondary", "Outline", "Ghost", "Gradient"])
        button_size = st.selectbox("Button Size:", ["Small", "Medium", "Large"])
        button_shape = st.selectbox("Button Shape:", ["Rectangle", "Rounded", "Pill"])

    with col2:
        primary_color = st.color_picker("Primary Color:", "#007bff")
        text_color = st.color_picker("Text Color:", "#ffffff")
        add_hover = st.checkbox("Add hover effects", value=True)
        add_animation = st.checkbox("Add click animation", value=True)

    if st.button("Generate Button CSS"):
        # Size mappings
        size_map = {
            "Small": {"padding": "8px 16px", "font-size": "14px"},
            "Medium": {"padding": "12px 24px", "font-size": "16px"},
            "Large": {"padding": "16px 32px", "font-size": "18px"}
        }

        # Shape mappings
        shape_map = {
            "Rectangle": "0",
            "Rounded": "8px",
            "Pill": "50px"
        }

        size_props = size_map[button_size]
        border_radius = shape_map[button_shape]

        # Base styles
        if button_style == "Primary":
            background = primary_color
            border = f"2px solid {primary_color}"
            color = text_color
        elif button_style == "Secondary":
            background = "#6c757d"
            border = "2px solid #6c757d"
            color = "#ffffff"
        elif button_style == "Outline":
            background = "transparent"
            border = f"2px solid {primary_color}"
            color = primary_color
        elif button_style == "Ghost":
            background = "transparent"
            border = "2px solid transparent"
            color = primary_color
        elif button_style == "Gradient":
            background = f"linear-gradient(135deg, {primary_color}, #6c757d)"
            border = "none"
            color = text_color

        css_code = f""".btn-custom {{
    display: inline-block;
    padding: {size_props["padding"]};
    font-size: {size_props["font-size"]};
    font-weight: 600;
    text-align: center;
    text-decoration: none;
    background: {background};
    color: {color};
    border: {border};
    border-radius: {border_radius};
    cursor: pointer;
    transition: all 0.3s ease;
    user-select: none;
}}"""

        if add_hover:
            if button_style == "Outline":
                hover_bg = primary_color
                hover_color = text_color
            else:
                hover_bg = "#0056b3" if primary_color == "#007bff" else primary_color
                hover_color = color

            css_code += f"""

.btn-custom:hover {{
    background: {hover_bg};
    color: {hover_color};
    transform: translateY(-2px);
    box-shadow: 0 4px 8px rgba(0,0,0,0.2);
}}"""

        if add_animation:
            css_code += """

.btn-custom:active {
    transform: translateY(0);
    box-shadow: 0 2px 4px rgba(0,0,0,0.2);
}"""

        css_code += """

.btn-custom:focus {
    outline: none;
    box-shadow: 0 0 0 3px rgba(0,123,255,0.25);
}"""

        html_example = """<!-- HTML Example -->
<button class="btn-custom">Click Me</button>
<a href="#" class="btn-custom">Link Button</a>"""

        st.subheader("Generated CSS:")
        st.code(css_code, language="css")

        st.subheader("HTML Example:")
        st.code(html_example, language="html")

        download_button(css_code + "\n\n" + html_example, "button_styles.css")


def card_generator():
    st.subheader("Card Component Generator")

    col1, col2 = st.columns(2)

    with col1:
        card_style = st.selectbox("Card Style:", ["Simple", "Elevated", "Outlined", "Glassmorphism"])
        card_layout = st.selectbox("Card Layout:", ["Basic", "With Image", "With Header/Footer"])

    with col2:
        shadow_intensity = st.selectbox("Shadow Intensity:", ["None", "Light", "Medium", "Heavy"])
        border_radius = st.number_input("Border Radius (px):", min_value=0, max_value=50, value=12)
        card_padding = st.number_input("Card Padding (px):", min_value=10, max_value=50, value=24)

    if st.button("Generate Card CSS"):
        # Shadow mappings
        shadow_map = {
            "None": "none",
            "Light": "0 2px 4px rgba(0,0,0,0.1)",
            "Medium": "0 4px 6px rgba(0,0,0,0.1)",
            "Heavy": "0 10px 25px rgba(0,0,0,0.2)"
        }

        box_shadow = shadow_map[shadow_intensity]

        if card_style == "Simple":
            background = "#ffffff"
            border = "none"
        elif card_style == "Elevated":
            background = "#ffffff"
            border = "none"
            box_shadow = "0 8px 16px rgba(0,0,0,0.15)"
        elif card_style == "Outlined":
            background = "#ffffff"
            border = "1px solid #e0e0e0"
        elif card_style == "Glassmorphism":
            background = "rgba(255, 255, 255, 0.25)"
            border = "1px solid rgba(255, 255, 255, 0.18)"
            box_shadow = "0 8px 32px rgba(31, 38, 135, 0.37)"

        css_code = f""".card {{
    background: {background};
    border: {border};
    border-radius: {border_radius}px;
    padding: {card_padding}px;
    box-shadow: {box_shadow};
    transition: all 0.3s ease;
    margin-bottom: 20px;
}}"""

        if card_style == "Glassmorphism":
            css_code += """
    backdrop-filter: blur(4px);
    -webkit-backdrop-filter: blur(4px);"""

        css_code += """

.card:hover {
    transform: translateY(-4px);
    box-shadow: 0 12px 20px rgba(0,0,0,0.15);
}

.card-header {
    margin-bottom: 16px;
    padding-bottom: 16px;
    border-bottom: 1px solid #e0e0e0;
}

.card-title {
    margin: 0 0 8px 0;
    font-size: 1.25rem;
    font-weight: 600;
    color: #333;
}

.card-subtitle {
    margin: 0;
    font-size: 0.875rem;
    color: #666;
}

.card-content {
    margin-bottom: 16px;
}

.card-footer {
    padding-top: 16px;
    border-top: 1px solid #e0e0e0;
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.card-image {
    width: 100%;
    height: 200px;
    object-fit: cover;
    border-radius: 8px;
    margin-bottom: 16px;
}"""

        html_examples = {
            "Basic": """<!-- Basic Card -->
<div class="card">
    <h3 class="card-title">Card Title</h3>
    <p class="card-content">This is the card content. You can put any information here.</p>
</div>""",

            "With Image": """<!-- Card with Image -->
<div class="card">
    <img src="image.jpg" alt="Card image" class="card-image">
    <h3 class="card-title">Card Title</h3>
    <p class="card-content">This is the card content with an image.</p>
</div>""",

            "With Header/Footer": """<!-- Card with Header and Footer -->
<div class="card">
    <div class="card-header">
        <h3 class="card-title">Card Title</h3>
        <p class="card-subtitle">Subtitle or date</p>
    </div>
    <div class="card-content">
        <p>This is the main content of the card.</p>
    </div>
    <div class="card-footer">
        <span>Footer info</span>
        <button>Action</button>
    </div>
</div>"""
        }

        html_example = html_examples[card_layout]

        st.subheader("Generated CSS:")
        st.code(css_code, language="css")

        st.subheader("HTML Example:")
        st.code(html_example, language="html")

        download_button(css_code + "\n\n" + html_example, "card_component.css")


def loading_animation_generator():
    st.subheader("Loading Animation Generator")

    animation_type = st.selectbox(
        "Animation Type:",
        ["Spinner", "Dots", "Pulse", "Bars", "Ring"]
    )

    col1, col2 = st.columns(2)

    with col1:
        animation_color = st.color_picker("Animation Color:", "#007bff")
        animation_size = st.selectbox("Size:", ["Small", "Medium", "Large"])

    with col2:
        animation_speed = st.selectbox("Speed:", ["Slow", "Normal", "Fast"])

    if st.button("Generate Animation CSS"):
        size_map = {"Small": "24px", "Medium": "48px", "Large": "72px"}
        speed_map = {"Slow": "2s", "Normal": "1s", "Fast": "0.5s"}

        size = size_map[animation_size]
        speed = speed_map[animation_speed]

        if animation_type == "Spinner":
            css_code = f""".spinner {{
    width: {size};
    height: {size};
    border: 3px solid #f3f3f3;
    border-top: 3px solid {animation_color};
    border-radius: 50%;
    animation: spin {speed} linear infinite;
}}

@keyframes spin {{
    0% {{ transform: rotate(0deg); }}
    100% {{ transform: rotate(360deg); }}
}}"""
            html_example = '<div class="spinner"></div>'

        elif animation_type == "Dots":
            css_code = f""".dots {{
    display: inline-block;
    position: relative;
    width: {size};
    height: {size};
}}

.dots div {{
    position: absolute;
    top: 50%;
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: {animation_color};
    animation-timing-function: cubic-bezier(0, 1, 1, 0);
}}

.dots div:nth-child(1) {{
    left: 8px;
    animation: dots1 {speed} infinite;
}}

.dots div:nth-child(2) {{
    left: 8px;
    animation: dots2 {speed} infinite;
}}

.dots div:nth-child(3) {{
    left: 32px;
    animation: dots2 {speed} infinite;
}}

.dots div:nth-child(4) {{
    left: 56px;
    animation: dots3 {speed} infinite;
}}

@keyframes dots1 {{
    0% {{ transform: scale(0); }}
    100% {{ transform: scale(1); }}
}}

@keyframes dots3 {{
    0% {{ transform: scale(1); }}
    100% {{ transform: scale(0); }}
}}

@keyframes dots2 {{
    0% {{ transform: translate(0, 0); }}
    100% {{ transform: translate(24px, 0); }}
}}"""
            html_example = '''<div class="dots">
    <div></div>
    <div></div>
    <div></div>
    <div></div>
</div>'''

        elif animation_type == "Pulse":
            css_code = f""".pulse {{
    display: inline-block;
    width: {size};
    height: {size};
    background-color: {animation_color};
    border-radius: 50%;
    animation: pulse {speed} ease-in-out infinite alternate;
}}

@keyframes pulse {{
    0% {{
        transform: scale(0.6);
        opacity: 1;
    }}
    100% {{
        transform: scale(1);
        opacity: 0.3;
    }}
}}"""
            html_example = '<div class="pulse"></div>'

        elif animation_type == "Bars":
            css_code = f""".bars {{
    display: inline-block;
    position: relative;
    width: {size};
    height: {size};
}}

.bars div {{
    display: inline-block;
    position: absolute;
    left: 8px;
    width: 4px;
    background: {animation_color};
    animation: bars {speed} cubic-bezier(0, 0.5, 0.5, 1) infinite;
}}

.bars div:nth-child(1) {{
    left: 8px;
    animation-delay: -0.24s;
}}

.bars div:nth-child(2) {{
    left: 16px;
    animation-delay: -0.12s;
}}

.bars div:nth-child(3) {{
    left: 24px;
    animation-delay: 0;
}}

@keyframes bars {{
    0% {{
        top: 8px;
        height: 32px;
    }}
    50%, 100% {{
        top: 24px;
        height: 16px;
    }}
}}"""
            html_example = '''<div class="bars">
    <div></div>
    <div></div>
    <div></div>
</div>'''

        elif animation_type == "Ring":
            css_code = f""".ring {{
    display: inline-block;
    position: relative;
    width: {size};
    height: {size};
}}

.ring div {{
    box-sizing: border-box;
    display: block;
    position: absolute;
    width: 100%;
    height: 100%;
    border: 4px solid {animation_color};
    border-radius: 50%;
    animation: ring {speed} cubic-bezier(0.5, 0, 0.5, 1) infinite;
    border-color: {animation_color} transparent transparent transparent;
}}

.ring div:nth-child(1) {{
    animation-delay: -0.45s;
}}

.ring div:nth-child(2) {{
    animation-delay: -0.3s;
}}

.ring div:nth-child(3) {{
    animation-delay: -0.15s;
}}

@keyframes ring {{
    0% {{
        transform: rotate(0deg);
    }}
    100% {{
        transform: rotate(360deg);
    }}
}}"""
            html_example = '''<div class="ring">
    <div></div>
    <div></div>
    <div></div>
    <div></div>
</div>'''

        st.subheader("Generated CSS:")
        st.code(css_code, language="css")

        st.subheader("HTML Example:")
        st.code(html_example, language="html")

        download_button(css_code + "\n\n" + html_example, f"{animation_type.lower()}_animation.css")


def gradient_generator():
    st.subheader("Gradient Background Generator")

    col1, col2 = st.columns(2)

    with col1:
        gradient_type = st.selectbox("Gradient Type:", ["Linear", "Radial", "Conic"])
        color1 = st.color_picker("Color 1:", "#ff7e5f")
        color2 = st.color_picker("Color 2:", "#feb47b")

    with col2:
        if gradient_type == "Linear":
            direction = st.selectbox("Direction:",
                                     ["to right", "to bottom", "to bottom right", "45deg", "90deg", "135deg"])
        elif gradient_type == "Radial":
            shape = st.selectbox("Shape:", ["circle", "ellipse"])
            position = st.selectbox("Position:", ["center", "top", "bottom", "left", "right"])

        add_third_color = st.checkbox("Add third color")
        if add_third_color:
            color3 = st.color_picker("Color 3:", "#4facfe")

    if st.button("Generate Gradient CSS"):
        if gradient_type == "Linear":
            if add_third_color:
                gradient = f"linear-gradient({direction}, {color1}, {color2}, {color3})"
            else:
                gradient = f"linear-gradient({direction}, {color1}, {color2})"

        elif gradient_type == "Radial":
            if add_third_color:
                gradient = f"radial-gradient({shape} at {position}, {color1}, {color2}, {color3})"
            else:
                gradient = f"radial-gradient({shape} at {position}, {color1}, {color2})"

        elif gradient_type == "Conic":
            if add_third_color:
                gradient = f"conic-gradient(from 0deg, {color1}, {color2}, {color3}, {color1})"
            else:
                gradient = f"conic-gradient(from 0deg, {color1}, {color2}, {color1})"

        css_code = f""".gradient-bg {{
    background: {gradient};
    min-height: 100vh;
    width: 100%;
}}

/* Alternative: For smaller elements */
.gradient-element {{
    background: {gradient};
    padding: 40px;
    border-radius: 12px;
    color: white;
    text-align: center;
}}

/* Animated gradient variation */
.gradient-animated {{
    background: {gradient};
    background-size: 200% 200%;
    animation: gradientShift 4s ease infinite;
}}

@keyframes gradientShift {{
    0% {{ background-position: 0% 50%; }}
    50% {{ background-position: 100% 50%; }}
    100% {{ background-position: 0% 50%; }}
}}"""

        html_example = f'''<!-- HTML Examples -->
<div class="gradient-bg">
    <h1>Full screen gradient background</h1>
</div>

<div class="gradient-element">
    <h2>Gradient Element</h2>
    <p>Content with gradient background</p>
</div>

<div class="gradient-animated">
    <h2>Animated Gradient</h2>
</div>'''

        st.subheader("Generated CSS:")
        st.code(css_code, language="css")

        st.subheader("HTML Example:")
        st.code(html_example, language="html")

        # Preview gradient
        st.subheader("Preview:")
        st.markdown(
            f"""
            <div style="background: {gradient}; height: 100px; border-radius: 8px; display: flex; 
                       align-items: center; justify-content: center; color: white; font-weight: bold;">
                Gradient Preview
            </div>
            """,
            unsafe_allow_html=True
        )

        download_button(css_code + "\n\n" + html_example, "gradient_background.css")


def html_validator():
    st.subheader("HTML Validator & Fixer")

    html_input = st.text_area("HTML Code to Validate:", height=300,
                              placeholder="<html>\n<body>\n<h1>Hello World</h1>\n</body>\n</html>")

    if st.button("Validate & Fix HTML"):
        if html_input.strip():
            validate_and_fix_html(html_input)
        else:
            st.warning("Please enter HTML code to validate")


def validate_and_fix_html(html_code):
    st.subheader("Validation Results:")

    errors = []
    warnings = []
    suggestions = []

    # Check for basic HTML structure
    if not re.search(r'<!DOCTYPE\s+html>', html_code, re.IGNORECASE):
        warnings.append("Missing DOCTYPE declaration")

    if not re.search(r'<html[^>]*>', html_code, re.IGNORECASE):
        errors.append("Missing <html> tag")

    if not re.search(r'<head[^>]*>.*</head>', html_code, re.IGNORECASE | re.DOTALL):
        warnings.append("Missing <head> section")

    if not re.search(r'<body[^>]*>.*</body>', html_code, re.IGNORECASE | re.DOTALL):
        warnings.append("Missing <body> section")

    if not re.search(r'<title[^>]*>.*</title>', html_code, re.IGNORECASE | re.DOTALL):
        warnings.append("Missing <title> tag")

    # Check for common tag issues
    self_closing_tags = ['img', 'br', 'hr', 'input', 'meta', 'link', 'area', 'base', 'col', 'embed', 'source', 'track',
                         'wbr']

    for tag in self_closing_tags:
        # Check for unclosed self-closing tags
        unclosed = re.findall(f'<{tag}[^>]*(?<!/)>', html_code, re.IGNORECASE)
        if unclosed:
            suggestions.append(f"Consider self-closing <{tag}> tags with />")

    # Check for unclosed tags
    opening_tags = re.findall(r'<(\w+)[^>]*>', html_code)
    closing_tags = re.findall(r'</(\w+)>', html_code)

    for tag in opening_tags:
        if tag.lower() not in [t.lower() for t in self_closing_tags]:
            if tag.lower() not in [t.lower() for t in closing_tags]:
                errors.append(f"Unclosed tag: <{tag}>")

    # Check for attributes without quotes
    unquoted_attrs = re.findall(r'(\w+)=([^"\'\s>]+)', html_code)
    if unquoted_attrs:
        warnings.append("Attribute values should be quoted")

    # Check for accessibility issues
    img_tags = re.findall(r'<img[^>]*>', html_code, re.IGNORECASE)
    for img in img_tags:
        if 'alt=' not in img.lower():
            warnings.append("Images should have alt attributes for accessibility")

    # Display results
    if errors:
        st.error("🚨 Errors Found:")
        for error in errors:
            st.error(f"• {error}")

    if warnings:
        st.warning("⚠️ Warnings:")
        for warning in warnings:
            st.warning(f"• {warning}")

    if suggestions:
        st.info("💡 Suggestions:")
        for suggestion in suggestions:
            st.info(f"• {suggestion}")

    if not errors and not warnings:
        st.success("✅ HTML structure looks good!")

    # Generate fixed HTML
    fixed_html = fix_html_issues(html_code)

    if fixed_html != html_code:
        st.subheader("Fixed HTML:")
        st.code(fixed_html, language="html")
        download_button(fixed_html, "fixed.html")


def fix_html_issues(html_code):
    fixed = html_code

    # Add DOCTYPE if missing
    if not re.search(r'<!DOCTYPE\s+html>', fixed, re.IGNORECASE):
        fixed = "<!DOCTYPE html>\n" + fixed

    # Fix self-closing tags
    self_closing_tags = ['img', 'br', 'hr', 'input', 'meta', 'link']
    for tag in self_closing_tags:
        fixed = re.sub(f'<{tag}([^>]*?)(?<!/)>', f'<{tag}\\1 />', fixed, flags=re.IGNORECASE)

    # Add quotes to unquoted attributes
    fixed = re.sub(r'(\w+)=([^"\'\s>]+)', r'\1="\2"', fixed)

    return fixed


def color_palette_generator():
    st.subheader("Color Palette Generator")

    palette_type = st.selectbox(
        "Palette Type:",
        ["Monochromatic", "Complementary", "Triadic", "Analogous", "Split Complementary", "Custom"]
    )

    if palette_type == "Custom":
        st.subheader("Custom Palette")
        num_colors = st.number_input("Number of colors:", min_value=2, max_value=10, value=5)

        colors = []
        cols = st.columns(min(5, num_colors))
        for i in range(num_colors):
            with cols[i % 5]:
                color = st.color_picker(f"Color {i + 1}:", f"#{hex(hash(f'color{i}') % 16777216)[2:].zfill(6)}",
                                        key=f"custom_color_{i}")
                colors.append(color)

        if st.button("Generate Custom Palette"):
            generate_color_palette_css(colors, "Custom")

    else:
        base_color = st.color_picker("Base Color:", "#3498db")

        if st.button("Generate Palette"):
            colors = generate_color_harmony(base_color, palette_type)
            generate_color_palette_css(colors, palette_type)


def generate_color_harmony(base_color, palette_type):
    # Convert hex to HSL for color harmony calculations
    def hex_to_hsl(hex_color):
        hex_color = hex_color.lstrip('#')
        r, g, b = tuple(int(hex_color[i:i + 2], 16) / 255.0 for i in (0, 2, 4))

        max_val = max(r, g, b)
        min_val = min(r, g, b)
        h, s, l = 0, 0, (max_val + min_val) / 2

        if max_val == min_val:
            h = s = 0  # achromatic
        else:
            d = max_val - min_val
            s = d / (2 - max_val - min_val) if l > 0.5 else d / (max_val + min_val)
            if max_val == r:
                h = (g - b) / d + (6 if g < b else 0)
            elif max_val == g:
                h = (b - r) / d + 2
            elif max_val == b:
                h = (r - g) / d + 4
            h /= 6

        return h * 360, s * 100, l * 100

    def hsl_to_hex(h, s, l):
        h, s, l = h / 360, s / 100, l / 100

        def hue_to_rgb(p, q, t):
            if t < 0: t += 1
            if t > 1: t -= 1
            if t < 1 / 6: return p + (q - p) * 6 * t
            if t < 1 / 2: return q
            if t < 2 / 3: return p + (q - p) * (2 / 3 - t) * 6
            return p

        if s == 0:
            r = g = b = l  # achromatic
        else:
            q = l * (1 + s) if l < 0.5 else l + s - l * s
            p = 2 * l - q
            r = hue_to_rgb(p, q, h + 1 / 3)
            g = hue_to_rgb(p, q, h)
            b = hue_to_rgb(p, q, h - 1 / 3)

        return f"#{int(r * 255):02x}{int(g * 255):02x}{int(b * 255):02x}"

    h, s, l = hex_to_hsl(base_color)
    colors = [base_color]

    if palette_type == "Monochromatic":
        # Vary lightness
        for i in range(1, 5):
            new_l = max(10, min(90, l + (i * 15) - 30))
            colors.append(hsl_to_hex(h, s, new_l))

    elif palette_type == "Complementary":
        colors.append(hsl_to_hex((h + 180) % 360, s, l))
        # Add variations
        colors.append(hsl_to_hex(h, s, max(10, l - 20)))
        colors.append(hsl_to_hex((h + 180) % 360, s, max(10, l - 20)))
        colors.append(hsl_to_hex(h, s, min(90, l + 20)))

    elif palette_type == "Triadic":
        colors.append(hsl_to_hex((h + 120) % 360, s, l))
        colors.append(hsl_to_hex((h + 240) % 360, s, l))
        # Add lighter versions
        colors.append(hsl_to_hex(h, s, min(90, l + 20)))
        colors.append(hsl_to_hex((h + 120) % 360, s, min(90, l + 20)))

    elif palette_type == "Analogous":
        colors.append(hsl_to_hex((h + 30) % 360, s, l))
        colors.append(hsl_to_hex((h + 60) % 360, s, l))
        colors.append(hsl_to_hex((h - 30) % 360, s, l))
        colors.append(hsl_to_hex((h - 60) % 360, s, l))

    elif palette_type == "Split Complementary":
        colors.append(hsl_to_hex((h + 150) % 360, s, l))
        colors.append(hsl_to_hex((h + 210) % 360, s, l))
        colors.append(hsl_to_hex(h, s, max(10, l - 20)))
        colors.append(hsl_to_hex(h, s, min(90, l + 20)))

    return colors[:5]  # Limit to 5 colors


def generate_color_palette_css(colors, palette_type):
    st.subheader(f"{palette_type} Color Palette")

    # Display color swatches
    col_count = min(5, len(colors))
    cols = st.columns(col_count)

    for i, color in enumerate(colors):
        with cols[i % col_count]:
            st.markdown(
                f"""
                <div style="background-color: {color}; height: 100px; border-radius: 8px; 
                           display: flex; align-items: center; justify-content: center; 
                           color: {'white' if sum(int(color[j:j + 2], 16) for j in (1, 3, 5)) < 384 else 'black'}; 
                           font-weight: bold; margin-bottom: 8px;">
                    {color.upper()}
                </div>
                """,
                unsafe_allow_html=True
            )

    # Generate CSS variables
    css_variables = ":root {\n"
    for i, color in enumerate(colors):
        css_variables += f"  --color-{i + 1}: {color};\n"
    css_variables += "}\n\n"

    # Generate utility classes
    css_utilities = ""
    for i, color in enumerate(colors):
        css_utilities += f""".bg-color-{i + 1} {{
    background-color: {color};
}}

.text-color-{i + 1} {{
    color: {color};
}}

.border-color-{i + 1} {{
    border-color: {color};
}}

"""

    # Generate sample component styles
    css_components = f"""/* Sample component using the palette */
.card-primary {{
    background-color: {colors[0]};
    color: white;
    padding: 20px;
    border-radius: 8px;
}}

.button-secondary {{
    background-color: {colors[1] if len(colors) > 1 else colors[0]};
    color: white;
    padding: 12px 24px;
    border: none;
    border-radius: 6px;
    cursor: pointer;
}}

.accent-border {{
    border-left: 4px solid {colors[2] if len(colors) > 2 else colors[0]};
    padding-left: 16px;
}}"""

    full_css = css_variables + css_utilities + css_components

    st.subheader("Generated CSS:")
    st.code(full_css, language="css")

    # HTML example
    html_example = f"""<!-- HTML Usage Examples -->
<div class="card-primary">
    <h2>Primary Card</h2>
    <p>Using the main color from your palette</p>
</div>

<button class="button-secondary">Secondary Button</button>

<div class="accent-border">
    <p>Content with accent border</p>
</div>

<!-- Using utility classes -->
<div class="bg-color-1 text-color-2">
    Background with color 1, text with color 2
</div>"""

    st.subheader("HTML Example:")
    st.code(html_example, language="html")

    download_button(full_css + "\n\n" + html_example, f"{palette_type.lower().replace(' ', '_')}_palette.css")


def responsive_tester():
    st.subheader("Responsive Design Tester")

    st.info("Test how your CSS responds to different screen sizes")

    # Device presets
    device_presets = {
        "Mobile Portrait": {"width": 375, "height": 667},
        "Mobile Landscape": {"width": 667, "height": 375},
        "Tablet Portrait": {"width": 768, "height": 1024},
        "Tablet Landscape": {"width": 1024, "height": 768},
        "Laptop": {"width": 1366, "height": 768},
        "Desktop": {"width": 1920, "height": 1080},
        "Custom": {"width": 800, "height": 600}
    }

    selected_device = st.selectbox("Select Device/Screen Size:", list(device_presets.keys()))

    if selected_device == "Custom":
        col1, col2 = st.columns(2)
        with col1:
            width = st.number_input("Width (px):", min_value=200, max_value=3000, value=800)
        with col2:
            height = st.number_input("Height (px):", min_value=200, max_value=2000, value=600)
    else:
        width = device_presets[selected_device]["width"]
        height = device_presets[selected_device]["height"]

    st.write(f"Testing viewport: {width}px × {height}px")

    # CSS input for testing
    css_input = st.text_area(
        "CSS to test:",
        value="""/* Sample responsive CSS */
.container {
    max-width: 1200px;
    margin: 0 auto;
    padding: 20px;
}

.grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: 20px;
}

.card {
    background: #f8f9fa;
    padding: 20px;
    border-radius: 8px;
    border: 1px solid #dee2e6;
}

/* Mobile styles */
@media (max-width: 768px) {
    .container {
        padding: 10px;
    }

    .grid {
        grid-template-columns: 1fr;
        gap: 10px;
    }

    .card {
        padding: 15px;
    }
}

/* Tablet styles */
@media (min-width: 769px) and (max-width: 1024px) {
    .grid {
        grid-template-columns: repeat(2, 1fr);
    }
}""",
        height=400
    )

    html_input = st.text_area(
        "HTML to test:",
        value="""<div class="container">
    <h1>Responsive Design Test</h1>
    <div class="grid">
        <div class="card">
            <h3>Card 1</h3>
            <p>This is a sample card to test responsive behavior.</p>
        </div>
        <div class="card">
            <h3>Card 2</h3>
            <p>Notice how the layout changes at different screen sizes.</p>
        </div>
        <div class="card">
            <h3>Card 3</h3>
            <p>The grid automatically adjusts columns based on available space.</p>
        </div>
    </div>
</div>""",
        height=200
    )

    if st.button("Generate Media Query Recommendations"):
        recommendations = generate_media_query_recommendations(width)

        st.subheader("Media Query Recommendations:")
        for rec in recommendations:
            st.info(f"📱 {rec}")

    # Generate breakpoints CSS
    st.subheader("Common Breakpoints CSS:")

    breakpoints_css = """/* Common responsive breakpoints */

/* Extra small devices (phones, 600px and down) */
@media only screen and (max-width: 600px) {
    .container {
        padding: 10px;
    }

    .hide-mobile {
        display: none;
    }

    .text-center-mobile {
        text-align: center;
    }
}

/* Small devices (portrait tablets and large phones, 600px and up) */
@media only screen and (min-width: 600px) {
    .container {
        padding: 15px;
    }
}

/* Medium devices (landscape tablets, 768px and up) */
@media only screen and (min-width: 768px) {
    .container {
        padding: 20px;
        max-width: 750px;
        margin: 0 auto;
    }

    .hide-tablet {
        display: none;
    }
}

/* Large devices (laptops/desktops, 992px and up) */
@media only screen and (min-width: 992px) {
    .container {
        max-width: 970px;
    }

    .hide-desktop {
        display: none;
    }
}

/* Extra large devices (large laptops and desktops, 1200px and up) */
@media only screen and (min-width: 1200px) {
    .container {
        max-width: 1170px;
    }
}

/* Utility classes for responsive design */
.responsive-img {
    max-width: 100%;
    height: auto;
}

.responsive-video {
    position: relative;
    padding-bottom: 56.25%; /* 16:9 aspect ratio */
    height: 0;
    overflow: hidden;
}

.responsive-video iframe {
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
}

/* Flexbox utilities */
.flex-wrap {
    flex-wrap: wrap;
}

.flex-nowrap {
    flex-wrap: nowrap;
}

/* Grid utilities */
.grid-responsive {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 1rem;
}"""

    st.code(breakpoints_css, language="css")
    download_button(breakpoints_css, "responsive_breakpoints.css")


def generate_media_query_recommendations(width):
    recommendations = []

    if width <= 600:
        recommendations.extend([
            "Consider single column layouts for mobile devices",
            "Increase touch target sizes (min 44px)",
            "Reduce font sizes for better mobile readability",
            "Hide non-essential elements to focus on core content",
            "Use full-width buttons for easier interaction"
        ])
    elif width <= 768:
        recommendations.extend([
            "Use 2-column layouts for better space utilization",
            "Consider collapsible navigation menus",
            "Optimize image sizes for tablet viewing",
            "Adjust spacing between elements"
        ])
    elif width <= 1024:
        recommendations.extend([
            "3-column layouts work well for this screen size",
            "Consider showing navigation menus by default",
            "Use larger images and content areas",
            "Implement hover effects for better interactivity"
        ])
    else:
        recommendations.extend([
            "Multi-column layouts (4+ columns) are suitable",
            "Full navigation with dropdown menus",
            "Large hero sections and images",
            "Consider fixed sidebars or headers"
        ])

    return recommendations


def seo_meta_generator():
    st.subheader("SEO Meta Tags Generator")

    st.info("Generate optimized meta tags for better search engine visibility")

    # Basic information
    col1, col2 = st.columns(2)

    with col1:
        page_title = st.text_input("Page Title:", placeholder="Your Awesome Website")
        meta_description = st.text_area("Meta Description:",
                                        placeholder="A brief description of your page (150-160 characters)")
        keywords = st.text_input("Keywords (comma-separated):", placeholder="web development, SEO, meta tags")

    with col2:
        site_url = st.text_input("Site URL:", placeholder="https://yourwebsite.com")
        author = st.text_input("Author:", placeholder="Your Name")
        canonical_url = st.text_input("Canonical URL (optional):", placeholder="https://yourwebsite.com/page")

    # Open Graph (Facebook/LinkedIn)
    st.subheader("Open Graph Tags (Social Media)")

    col1, col2 = st.columns(2)

    with col1:
        og_title = st.text_input("OG Title:", value=page_title, placeholder="Title for social media")
        og_description = st.text_area("OG Description:", value=meta_description,
                                      placeholder="Description for social media")
        og_type = st.selectbox("OG Type:", ["website", "article", "product", "profile"])

    with col2:
        og_image = st.text_input("OG Image URL:", placeholder="https://yourwebsite.com/image.jpg")
        og_site_name = st.text_input("Site Name:", placeholder="Your Website Name")
        locale = st.selectbox("Locale:", ["en_US", "en_GB", "es_ES", "fr_FR", "de_DE"])

    # Twitter Card
    st.subheader("Twitter Card")

    col1, col2 = st.columns(2)

    with col1:
        twitter_card = st.selectbox("Twitter Card Type:", ["summary", "summary_large_image", "app", "player"])
        twitter_site = st.text_input("Twitter Site Handle:", placeholder="@yourusername")

    with col2:
        twitter_title = st.text_input("Twitter Title:", value=page_title)
        twitter_description = st.text_area("Twitter Description:", value=meta_description)

    # Additional SEO options
    st.subheader("Additional SEO Options")

    col1, col2 = st.columns(2)

    with col1:
        robots = st.multiselect("Robots Instructions:",
                                ["index", "noindex", "follow", "nofollow", "noarchive", "nosnippet"],
                                default=["index", "follow"])
        viewport = st.text_input("Viewport:", value="width=device-width, initial-scale=1.0")

    with col2:
        language = st.selectbox("Language:", ["en", "es", "fr", "de", "it", "pt", "ja", "zh"])
        theme_color = st.color_picker("Theme Color (mobile):", "#000000")

    if st.button("Generate SEO Meta Tags"):
        meta_tags = generate_seo_meta_tags(
            page_title, meta_description, keywords, site_url, author, canonical_url,
            og_title, og_description, og_type, og_image, og_site_name, locale,
            twitter_card, twitter_site, twitter_title, twitter_description,
            robots, viewport, language, theme_color
        )

        st.subheader("Generated Meta Tags:")
        st.code(meta_tags, language="html")

        # SEO Analysis
        analyze_seo_meta(page_title, meta_description, keywords)

        download_button(meta_tags, "seo_meta_tags.html")


def generate_seo_meta_tags(page_title, meta_description, keywords, site_url, author, canonical_url,
                           og_title, og_description, og_type, og_image, og_site_name, locale,
                           twitter_card, twitter_site, twitter_title, twitter_description,
                           robots, viewport, language, theme_color):
    meta_tags = "<!-- SEO Meta Tags -->\n"

    # Basic meta tags
    if page_title:
        meta_tags += f"<title>{page_title}</title>\n"

    if meta_description:
        meta_tags += f'<meta name="description" content="{meta_description}">\n'

    if keywords:
        meta_tags += f'<meta name="keywords" content="{keywords}">\n'

    if author:
        meta_tags += f'<meta name="author" content="{author}">\n'

    # Viewport and mobile
    meta_tags += f'<meta name="viewport" content="{viewport}">\n'

    if language:
        meta_tags += f'<meta http-equiv="content-language" content="{language}">\n'
        meta_tags += f'<html lang="{language}">\n'

    # Robots
    if robots:
        robots_content = ", ".join(robots)
        meta_tags += f'<meta name="robots" content="{robots_content}">\n'

    # Canonical URL
    if canonical_url:
        meta_tags += f'<link rel="canonical" href="{canonical_url}">\n'

    # Theme color
    meta_tags += f'<meta name="theme-color" content="{theme_color}">\n'

    # Open Graph tags
    meta_tags += "\n<!-- Open Graph / Facebook -->\n"
    meta_tags += f'<meta property="og:type" content="{og_type}">\n'

    if site_url:
        meta_tags += f'<meta property="og:url" content="{site_url}">\n'

    if og_title:
        meta_tags += f'<meta property="og:title" content="{og_title}">\n'

    if og_description:
        meta_tags += f'<meta property="og:description" content="{og_description}">\n'

    if og_image:
        meta_tags += f'<meta property="og:image" content="{og_image}">\n'
        meta_tags += f'<meta property="og:image:alt" content="{og_title or page_title}">\n'

    if og_site_name:
        meta_tags += f'<meta property="og:site_name" content="{og_site_name}">\n'

    meta_tags += f'<meta property="og:locale" content="{locale}">\n'

    # Twitter Card tags
    meta_tags += "\n<!-- Twitter -->\n"
    meta_tags += f'<meta property="twitter:card" content="{twitter_card}">\n'

    if site_url:
        meta_tags += f'<meta property="twitter:url" content="{site_url}">\n'

    if twitter_title:
        meta_tags += f'<meta property="twitter:title" content="{twitter_title}">\n'

    if twitter_description:
        meta_tags += f'<meta property="twitter:description" content="{twitter_description}">\n'

    if og_image:
        meta_tags += f'<meta property="twitter:image" content="{og_image}">\n'

    if twitter_site:
        meta_tags += f'<meta property="twitter:site" content="{twitter_site}">\n'
        meta_tags += f'<meta property="twitter:creator" content="{twitter_site}">\n'

    # Additional SEO tags
    meta_tags += "\n<!-- Additional SEO -->\n"
    meta_tags += '<meta name="format-detection" content="telephone=no">\n'
    meta_tags += '<meta name="msapplication-TileColor" content="#ffffff">\n'
    meta_tags += '<link rel="icon" type="image/x-icon" href="/favicon.ico">\n'

    return meta_tags


def analyze_seo_meta(title, description, keywords):
    st.subheader("SEO Analysis:")

    issues = []
    recommendations = []

    # Title analysis
    if not title:
        issues.append("Missing page title")
    elif len(title) > 60:
        issues.append(f"Title too long ({len(title)} chars). Recommended: 50-60 characters")
    elif len(title) < 30:
        recommendations.append("Consider making title longer for better SEO (30-60 chars)")
    else:
        st.success(f"✅ Title length is good ({len(title)} characters)")

    # Description analysis
    if not description:
        issues.append("Missing meta description")
    elif len(description) > 160:
        issues.append(f"Description too long ({len(description)} chars). Recommended: 150-160 characters")
    elif len(description) < 120:
        recommendations.append("Consider making description longer (120-160 chars)")
    else:
        st.success(f"✅ Description length is good ({len(description)} characters)")

    # Keywords analysis
    if keywords:
        keyword_count = len(keywords.split(','))
        if keyword_count > 10:
            recommendations.append("Consider reducing number of keywords (focus on 5-10 main keywords)")
        elif keyword_count < 3:
            recommendations.append("Consider adding more relevant keywords")
    else:
        recommendations.append("Consider adding relevant keywords")

    # Display issues
    if issues:
        st.error("🚨 Issues to fix:")
        for issue in issues:
            st.error(f"• {issue}")

    if recommendations:
        st.info("💡 Recommendations:")
        for rec in recommendations:
            st.info(f"• {rec}")

    if not issues:
        st.success("🎉 No critical SEO issues found!")


def icon_generator():
    st.subheader("Icon & Favicon Generator")

    st.info("Generate SVG icons and favicon code")

    icon_type = st.selectbox(
        "Icon Type:",
        ["Arrow Icons", "Social Media Icons", "UI Icons", "Custom SVG", "Favicon Generator"]
    )

    if icon_type == "Arrow Icons":
        generate_arrow_icons()
    elif icon_type == "Social Media Icons":
        generate_social_icons()
    elif icon_type == "UI Icons":
        generate_ui_icons()
    elif icon_type == "Custom SVG":
        custom_svg_generator()
    elif icon_type == "Favicon Generator":
        favicon_generator()


def generate_arrow_icons():
    st.subheader("Arrow Icons")

    col1, col2 = st.columns(2)

    with col1:
        arrow_direction = st.selectbox("Direction:", ["Up", "Down", "Left", "Right", "Up-Right", "Down-Right"])
        icon_size = st.selectbox("Size:", ["16px", "24px", "32px", "48px"])
        icon_color = st.color_picker("Color:", "#000000")

    with col2:
        stroke_width = st.selectbox("Stroke Width:", ["1", "1.5", "2", "2.5", "3"])
        icon_style = st.selectbox("Style:", ["Outline", "Filled"])

    if st.button("Generate Arrow Icon"):
        svg_code = generate_arrow_svg(arrow_direction, icon_size, icon_color, stroke_width, icon_style)

        st.subheader("Generated SVG:")
        st.code(svg_code, language="html")

        # Preview
        st.subheader("Preview:")
        st.markdown(svg_code, unsafe_allow_html=True)

        download_button(svg_code, f"arrow_{arrow_direction.lower().replace('-', '_')}.svg")


def generate_arrow_svg(direction, size, color, stroke_width, style):
    size_num = int(size.replace('px', ''))

    if style == "Filled":
        if direction == "Up":
            path = f"M{size_num // 2} {size_num // 4} L{3 * size_num // 4} {3 * size_num // 4} L{size_num // 4} {3 * size_num // 4} Z"
        elif direction == "Down":
            path = f"M{size_num // 4} {size_num // 4} L{3 * size_num // 4} {size_num // 4} L{size_num // 2} {3 * size_num // 4} Z"
        elif direction == "Left":
            path = f"M{3 * size_num // 4} {size_num // 4} L{3 * size_num // 4} {3 * size_num // 4} L{size_num // 4} {size_num // 2} Z"
        elif direction == "Right":
            path = f"M{size_num // 4} {size_num // 4} L{size_num // 4} {3 * size_num // 4} L{3 * size_num // 4} {size_num // 2} Z"

        return f'''<svg width="{size}" height="{size}" viewBox="0 0 {size_num} {size_num}" fill="none" xmlns="http://www.w3.org/2000/svg">
    <path d="{path}" fill="{color}"/>
</svg>'''

    else:  # Outline
        if direction == "Up":
            path = f"M{size_num // 4} {3 * size_num // 4} L{size_num // 2} {size_num // 4} L{3 * size_num // 4} {3 * size_num // 4}"
        elif direction == "Down":
            path = f"M{size_num // 4} {size_num // 4} L{size_num // 2} {3 * size_num // 4} L{3 * size_num // 4} {size_num // 4}"
        elif direction == "Left":
            path = f"M{3 * size_num // 4} {size_num // 4} L{size_num // 4} {size_num // 2} L{3 * size_num // 4} {3 * size_num // 4}"
        elif direction == "Right":
            path = f"M{size_num // 4} {size_num // 4} L{3 * size_num // 4} {size_num // 2} L{size_num // 4} {3 * size_num // 4}"
        elif direction == "Up-Right":
            path = f"M{size_num // 4} {3 * size_num // 4} L{3 * size_num // 4} {size_num // 4} L{3 * size_num // 4} {3 * size_num // 4}"
        elif direction == "Down-Right":
            path = f"M{size_num // 4} {size_num // 4} L{3 * size_num // 4} {3 * size_num // 4} L{size_num // 4} {3 * size_num // 4}"

        return f'''<svg width="{size}" height="{size}" viewBox="0 0 {size_num} {size_num}" fill="none" xmlns="http://www.w3.org/2000/svg">
    <path d="{path}" stroke="{color}" stroke-width="{stroke_width}" stroke-linecap="round" stroke-linejoin="round"/>
</svg>'''


def generate_social_icons():
    st.subheader("Social Media Icons")

    platforms = ["GitHub", "LinkedIn", "Twitter", "Facebook", "Instagram", "YouTube", "Discord"]
    selected_platforms = st.multiselect("Select Platforms:", platforms, default=["GitHub", "LinkedIn", "Twitter"])

    col1, col2 = st.columns(2)
    with col1:
        icon_size = st.selectbox("Size:", ["24px", "32px", "48px", "64px"])
        icon_color = st.color_picker("Color:", "#1DA1F2")

    with col2:
        include_background = st.checkbox("Include background circle")
        bg_color = st.color_picker("Background Color:", "#ffffff") if include_background else None

    if st.button("Generate Social Icons"):
        for platform in selected_platforms:
            svg_code = generate_social_svg(platform, icon_size, icon_color, include_background, bg_color)

            st.subheader(f"{platform} Icon:")
            st.code(svg_code, language="html")
            st.markdown(svg_code, unsafe_allow_html=True)


def generate_social_svg(platform, size, color, include_bg, bg_color):
    size_num = int(size.replace('px', ''))

    # Simplified social media icon paths (basic representations)
    platform_paths = {
        "GitHub": "M12 2C6.477 2 2 6.484 2 12.017c0 4.425 2.865 8.18 6.839 9.504.5.092.682-.217.682-.483 0-.237-.008-.868-.013-1.703-2.782.605-3.369-1.343-3.369-1.343-.454-1.158-1.11-1.466-1.11-1.466-.908-.62.069-.608.069-.608 1.003.07 1.531 1.032 1.531 1.032.892 1.53 2.341 1.088 2.91.832.092-.647.35-1.088.636-1.338-2.22-.253-4.555-1.113-4.555-4.951 0-1.093.39-1.988 1.029-2.688-.103-.253-.446-1.272.098-2.65 0 0 .84-.27 2.75 1.026A9.564 9.564 0 0112 6.844c.85.004 1.705.115 2.504.337 1.909-1.296 2.747-1.027 2.747-1.027.546 1.379.202 2.398.1 2.651.64.7 1.028 1.595 1.028 2.688 0 3.848-2.339 4.695-4.566 4.943.359.309.678.92.678 1.855 0 1.338-.012 2.419-.012 2.747 0 .268.18.58.688.482A10.019 10.019 0 0022 12.017C22 6.484 17.522 2 12 2z",
        "LinkedIn": "M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z",
        "Twitter": "M23.953 4.57a10 10 0 01-2.825.775 4.958 4.958 0 002.163-2.723c-.951.555-2.005.959-3.127 1.184a4.92 4.92 0 00-8.384 4.482C7.69 8.095 4.067 6.13 1.64 3.162a4.822 4.822 0 00-.666 2.475c0 1.71.87 3.213 2.188 4.096a4.904 4.904 0 01-2.228-.616v.06a4.923 4.923 0 003.946 4.827 4.996 4.996 0 01-2.212.085 4.936 4.936 0 004.604 3.417 9.867 9.867 0 01-6.102 2.105c-.39 0-.779-.023-1.17-.067a13.995 13.995 0 007.557 2.209c9.053 0 13.998-7.496 13.998-13.985 0-.21 0-.42-.015-.63A9.935 9.935 0 0024 4.59z",
        "Facebook": "M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z"
    }

    path = platform_paths.get(platform, "M12 12m-10 0a10 10 0 1020 0a10 10 0 10-20 0")

    bg_circle = f'<circle cx="{size_num // 2}" cy="{size_num // 2}" r="{size_num // 2 - 2}" fill="{bg_color}" stroke="{color}" stroke-width="1"/>' if include_bg else ""

    return f'''<svg width="{size}" height="{size}" viewBox="0 0 {size_num} {size_num}" fill="none" xmlns="http://www.w3.org/2000/svg">
    {bg_circle}
    <path d="{path}" fill="{color}" transform="scale({size_num / 24}) translate({24 // 2 - 12}, {24 // 2 - 12})"/>
</svg>'''


def generate_ui_icons():
    st.subheader("UI Icons")

    ui_icons = ["Menu", "Close", "Search", "Settings", "Home", "User", "Bell", "Heart", "Star", "Download"]
    selected_icon = st.selectbox("Select Icon:", ui_icons)

    col1, col2 = st.columns(2)
    with col1:
        icon_size = st.selectbox("Size:", ["16px", "24px", "32px", "48px"])
        icon_color = st.color_picker("Color:", "#333333")

    with col2:
        stroke_width = st.selectbox("Stroke Width:", ["1", "1.5", "2", "2.5"])
        icon_style = st.selectbox("Style:", ["Outline", "Filled"])

    if st.button("Generate UI Icon"):
        svg_code = generate_ui_svg(selected_icon, icon_size, icon_color, stroke_width, icon_style)

        st.subheader(f"{selected_icon} Icon:")
        st.code(svg_code, language="html")
        st.markdown(svg_code, unsafe_allow_html=True)

        download_button(svg_code, f"{selected_icon.lower()}_icon.svg")


def generate_ui_svg(icon_name, size, color, stroke_width, style):
    size_num = int(size.replace('px', ''))

    # Simple UI icon paths
    if icon_name == "Menu" and style == "Outline":
        paths = [
            f"M{size_num // 6} {size_num // 4} L{5 * size_num // 6} {size_num // 4}",
            f"M{size_num // 6} {size_num // 2} L{5 * size_num // 6} {size_num // 2}",
            f"M{size_num // 6} {3 * size_num // 4} L{5 * size_num // 6} {3 * size_num // 4}"
        ]
        path_elements = '\n'.join(
            [f'    <path d="{path}" stroke="{color}" stroke-width="{stroke_width}" stroke-linecap="round"/>' for path in
             paths])

    elif icon_name == "Close" and style == "Outline":
        paths = [
            f"M{size_num // 4} {size_num // 4} L{3 * size_num // 4} {3 * size_num // 4}",
            f"M{3 * size_num // 4} {size_num // 4} L{size_num // 4} {3 * size_num // 4}"
        ]
        path_elements = '\n'.join(
            [f'    <path d="{path}" stroke="{color}" stroke-width="{stroke_width}" stroke-linecap="round"/>' for path in
             paths])

    elif icon_name == "Search" and style == "Outline":
        circle_r = size_num // 4
        circle_cx = size_num // 2 - circle_r // 2
        circle_cy = size_num // 2 - circle_r // 2
        line_start_x = circle_cx + circle_r * 0.7
        line_start_y = circle_cy + circle_r * 0.7
        line_end_x = size_num * 0.9
        line_end_y = size_num * 0.9

        path_elements = f'''    <circle cx="{circle_cx}" cy="{circle_cy}" r="{circle_r}" stroke="{color}" stroke-width="{stroke_width}" fill="none"/>
    <path d="M{line_start_x} {line_start_y} L{line_end_x} {line_end_y}" stroke="{color}" stroke-width="{stroke_width}" stroke-linecap="round"/>'''

    elif icon_name == "Heart" and style == "Outline":
        path = f"M{size_num // 2} {3 * size_num // 4} C{size_num // 2} {3 * size_num // 4} {size_num // 4} {size_num // 2} {size_num // 4} {size_num // 3} C{size_num // 4} {size_num // 4} {size_num // 3} {size_num // 6} {size_num // 2} {size_num // 3} C{2 * size_num // 3} {size_num // 6} {3 * size_num // 4} {size_num // 4} {3 * size_num // 4} {size_num // 3} C{3 * size_num // 4} {size_num // 2} {size_num // 2} {3 * size_num // 4} {size_num // 2} {3 * size_num // 4} Z"
        path_elements = f'    <path d="{path}" stroke="{color}" stroke-width="{stroke_width}" fill="none" stroke-linejoin="round"/>'

    else:
        # Default to a simple circle
        path_elements = f'    <circle cx="{size_num // 2}" cy="{size_num // 2}" r="{size_num // 3}" stroke="{color}" stroke-width="{stroke_width}" fill="none"/>'

    return f'''<svg width="{size}" height="{size}" viewBox="0 0 {size_num} {size_num}" fill="none" xmlns="http://www.w3.org/2000/svg">
{path_elements}
</svg>'''


def custom_svg_generator():
    st.subheader("Custom SVG Generator")

    col1, col2 = st.columns(2)

    with col1:
        svg_width = st.number_input("SVG Width:", min_value=16, max_value=500, value=100)
        svg_height = st.number_input("SVG Height:", min_value=16, max_value=500, value=100)
        fill_color = st.color_picker("Fill Color:", "#3498db")

    with col2:
        stroke_color = st.color_picker("Stroke Color:", "#2c3e50")
        stroke_width = st.number_input("Stroke Width:", min_value=0, max_value=10, value=2)

    # Shape selection
    shape = st.selectbox("Shape:", ["Rectangle", "Circle", "Ellipse", "Triangle", "Star", "Custom Path"])

    if shape == "Rectangle":
        width = st.slider("Width:", 10, svg_width - 10, svg_width // 2)
        height = st.slider("Height:", 10, svg_height - 10, svg_height // 2)
        x = (svg_width - width) // 2
        y = (svg_height - height) // 2
        shape_element = f'<rect x="{x}" y="{y}" width="{width}" height="{height}" fill="{fill_color}" stroke="{stroke_color}" stroke-width="{stroke_width}"/>'

    elif shape == "Circle":
        radius = st.slider("Radius:", 5, min(svg_width, svg_height) // 2, min(svg_width, svg_height) // 4)
        cx, cy = svg_width // 2, svg_height // 2
        shape_element = f'<circle cx="{cx}" cy="{cy}" r="{radius}" fill="{fill_color}" stroke="{stroke_color}" stroke-width="{stroke_width}"/>'

    elif shape == "Triangle":
        size = st.slider("Size:", 20, min(svg_width, svg_height), min(svg_width, svg_height) // 2)
        cx, cy = svg_width // 2, svg_height // 2
        x1, y1 = cx, cy - size // 2
        x2, y2 = cx - size // 2, cy + size // 2
        x3, y3 = cx + size // 2, cy + size // 2
        shape_element = f'<polygon points="{x1},{y1} {x2},{y2} {x3},{y3}" fill="{fill_color}" stroke="{stroke_color}" stroke-width="{stroke_width}"/>'

    elif shape == "Custom Path":
        custom_path = st.text_area("SVG Path (d attribute):", value="M 10 10 L 90 10 L 50 90 Z")
        shape_element = f'<path d="{custom_path}" fill="{fill_color}" stroke="{stroke_color}" stroke-width="{stroke_width}"/>'

    else:
        shape_element = f'<ellipse cx="{svg_width // 2}" cy="{svg_height // 2}" rx="{svg_width // 3}" ry="{svg_height // 4}" fill="{fill_color}" stroke="{stroke_color}" stroke-width="{stroke_width}"/>'

    if st.button("Generate Custom SVG"):
        svg_code = f'''<svg width="{svg_width}" height="{svg_height}" viewBox="0 0 {svg_width} {svg_height}" xmlns="http://www.w3.org/2000/svg">
    {shape_element}
</svg>'''

        st.subheader("Generated SVG:")
        st.code(svg_code, language="html")

        st.subheader("Preview:")
        st.markdown(svg_code, unsafe_allow_html=True)

        download_button(svg_code, "custom_icon.svg")


def favicon_generator():
    st.subheader("Favicon Generator")

    st.info("Generate favicon HTML tags for different browsers and devices")

    col1, col2 = st.columns(2)

    with col1:
        site_name = st.text_input("Site Name:", "My Website")
        theme_color = st.color_picker("Theme Color:", "#000000")
        bg_color = st.color_picker("Background Color:", "#ffffff")

    with col2:
        apple_icon = st.text_input("Apple Touch Icon URL:", "/apple-touch-icon.png")
        favicon_32 = st.text_input("Favicon 32x32 URL:", "/favicon-32x32.png")
        favicon_16 = st.text_input("Favicon 16x16 URL:", "/favicon-16x16.png")

    if st.button("Generate Favicon Tags"):
        favicon_html = f'''<!-- Favicon and App Icons -->
<link rel="icon" type="image/x-icon" href="/favicon.ico">
<link rel="icon" type="image/png" sizes="32x32" href="{favicon_32}">
<link rel="icon" type="image/png" sizes="16x16" href="{favicon_16}">

<!-- Apple Touch Icon -->
<link rel="apple-touch-icon" sizes="180x180" href="{apple_icon}">

<!-- Android Chrome Icons -->
<link rel="icon" type="image/png" sizes="192x192" href="/android-chrome-192x192.png">
<link rel="icon" type="image/png" sizes="512x512" href="/android-chrome-512x512.png">

<!-- Web App Manifest -->
<link rel="manifest" href="/site.webmanifest">

<!-- Browser/OS Theme Colors -->
<meta name="theme-color" content="{theme_color}">
<meta name="msapplication-TileColor" content="{theme_color}">
<meta name="msapplication-config" content="/browserconfig.xml">

<!-- Safari Pinned Tab -->
<link rel="mask-icon" href="/safari-pinned-tab.svg" color="{theme_color}">'''

        # Generate web manifest
        manifest = {
            "name": site_name,
            "short_name": site_name[:12],
            "icons": [
                {
                    "src": "/android-chrome-192x192.png",
                    "sizes": "192x192",
                    "type": "image/png"
                },
                {
                    "src": "/android-chrome-512x512.png",
                    "sizes": "512x512",
                    "type": "image/png"
                }
            ],
            "theme_color": theme_color,
            "background_color": bg_color,
            "display": "standalone",
            "start_url": "/"
        }

        st.subheader("Favicon HTML Tags:")
        st.code(favicon_html, language="html")

        st.subheader("Web App Manifest (site.webmanifest):")
        manifest_json = json.dumps(manifest, indent=2)
        st.code(manifest_json, language="json")

        st.subheader("Required Files:")
        required_files = [
            "favicon.ico (16x16, 32x32, 48x48)",
            "favicon-16x16.png",
            "favicon-32x32.png",
            "apple-touch-icon.png (180x180)",
            "android-chrome-192x192.png",
            "android-chrome-512x512.png",
            "site.webmanifest",
            "safari-pinned-tab.svg"
        ]

        for file in required_files:
            st.write(f"• {file}")

        download_button(favicon_html + "\n\n" + manifest_json, "favicon_package.txt")
